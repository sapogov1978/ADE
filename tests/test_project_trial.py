"""Контроль эталона и воспроизводимости. Тесты не вызывают модели."""

import json
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

TOOLS = Path(__file__).resolve().parents[1] / "tools"
with patch.object(sys, "path", [str(TOOLS), *sys.path]):
    import project_score as score
    import project_trial as trial


class ProjectTrialTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.cases = json.loads((trial.DOC / "projects.json").read_text(encoding="utf-8"))
        cls.keys = json.loads((trial.DOC / "key.json").read_text(encoding="utf-8"))

    def test_truth_separates_revision_consent_and_impact(self):
        phases = list(score.expected(self.cases["gallery"], self.keys["gallery"]))
        self.assertEqual(phases[1]["control"], {"R4@1", "R9@1"})
        self.assertNotIn("R10@1", phases[0]["control"])  # Нет согласования.
        self.assertNotIn("R7@1", phases[1]["control"])   # Отзыв без замены документа.
        self.assertNotIn("R5@2", phases[2]["control"])   # Согласие осталось на редакции 1.
        self.assertIn("R5@2", phases[3]["control"])
        self.assertNotIn("R3@1", phases[0]["B"])         # B → G → H → R3.
        self.assertIn("R4@1", phases[0]["B"])
        self.assertEqual(score.diff({"R1@1"}, {"R1@2"}), {"extra": ["R1@1"], "missing": ["R1@2"]})

    def test_oracle_core_and_plain_python_are_independent(self):
        for name, case in self.cases.items():
            with self.subTest(name=name), tempfile.TemporaryDirectory() as tmp:
                key = self.keys[name]
                project = trial.Project(tmp)
                waves = zip(trial.timeline(case), score.expected(case, key), score.simple(case, key), strict=True)
                for wave, correct, python in waves:
                    graph = project.advance(case, wave, key)
                    self.assertEqual(project.warnings, [])
                    available = [k for k in graph if k.startswith("R")]
                    guarded = project.replay(available, case["roots"])
                    for event, expected in correct.items():
                        self.assertEqual(set(guarded[event]), python[event])
                        self.assertEqual(correct["control"] & set(guarded[event]), expected)
                    self.assertEqual(project.replay(available, {})["control"], guarded["control"])

    def test_missing_link_can_hide_error_from_both_guards(self):
        case = self.cases["gallery"]
        first = next(trial.timeline(case))
        wrong = dict(self.keys["gallery"], H="F")
        self.assertNotIn("R3@1", next(score.expected(case, self.keys["gallery"]))["B"])
        with tempfile.TemporaryDirectory() as tmp:
            project = trial.Project(tmp)
            project.advance(case, first, wrong)
            self.assertIn("R3@1", project.replay(["R3@1"], case["roots"])["B"])
        self.assertIn("R3@1", next(score.simple(case, wrong))["B"])

    def test_replay_checks_prompts_and_does_not_call_codex(self):
        case = self.cases["gallery"]
        with tempfile.TemporaryDirectory() as tmp, patch.object(trial, "observe") as observer:
            folder = Path(tmp)
            first = {"answer": {**self.keys["gallery"], "note": ""}, "prompt_sha256": "changed",
                     "client": "fixture", "case": "gallery", "variant": "codex", "wave": 0,
                     "step": 0, "model": trial.MODEL}
            (folder / "gallery-codex.jsonl").write_text(json.dumps(first), encoding="utf-8")
            with self.assertRaisesRegex(ValueError, "Условия изменились"):
                trial.session("gallery", case, "codex", folder)
            observer.assert_not_called()

    def test_demo_keeps_the_reference_and_each_verdict_separate(self):
        truth = {"R1@1", "R2@1"}
        codex = {"expected": sorted(truth), "applied": score.diff({"R1@1", "R3@1"}, truth),
                 "python": score.diff({"R1@1"}, truth)}
        jebiga = {"applied": score.diff(truth, truth)}
        table = score.demo_table(score.LABELS["gallery"], {f"R{i}": f"R{i}@1" for i in range(1, 4)},
                                 codex, jebiga)
        self.assertIn("| Оба — да | Билет |", table)
        self.assertIn("| Эталон — да<br>Codex — **нет**<br>JEBIGA — да | Указатель |", table)
        self.assertIn("| Эталон — нет<br>Codex — **да**<br>JEBIGA — нет | Сценарий тренинга |", table)
        self.assertNotIn("Python", table)

    def test_control_only_appears_in_technical_results(self):
        before, control = (trial.DOC / "results.md").read_text(encoding="utf-8").split("## Технический контроль")
        self.assertNotIn("Python", before)
        self.assertIn("Контрольная программа на Python", control)
        self.assertNotIn("Python", (trial.DOC / "demo.md").read_text(encoding="utf-8"))
        template = (TOOLS / "project_view.html").read_text(encoding="utf-8")
        self.assertNotIn("Python", template)
        self.assertNotIn(".python", template)
