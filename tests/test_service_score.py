"""Проверка эталона и учёта всех сеансов двух служб."""

from copy import deepcopy
from pathlib import Path
import sys
import unittest
from unittest.mock import patch

TOOLS = Path(__file__).resolve().parents[1] / "tools"
with patch.object(sys, "path", [str(TOOLS), *sys.path]):
    import service_score as score


class ServiceScoreTests(unittest.TestCase):
    def test_reference_and_calls(self):
        tasks, references = score.load("tasks"), score.load("reference")
        for series in ("initial", "repeat"):
            samples = score.load(series)
            self.assertEqual(samples.keys(), tasks.keys())
            for service, sample in samples.items():
                refs = references[service]
                self.assertEqual(len(refs), 2)
                for phase, expected in enumerate(refs):
                    self.assertEqual(expected.keys(), tasks[service]["items"].keys())
                    available = set(tasks[service]["sources"])
                    if phase:
                        available.update(tasks[service]["change"])
                    for option, codes, *_ in expected.values():
                        self.assertIn(option, tasks[service]["options"])
                        self.assertTrue(set(codes) <= available)
                costs = list(score.compare(sample, refs))
                self.assertEqual(sum(row["calls"] for _, _, row, _ in costs), len(sample["calls"]))
                for _, points, _, warnings in costs:
                    self.assertEqual(points, dict(choice=4, evidence=4))
                    self.assertEqual(warnings, [])
                self.assertEqual(sample["calls"]["manager"]["answer"]["final"],
                                 sample["calls"]["jebiga1"]["answer"])
                self.assertIn("accepted", sample["observations"])

    def test_bad_citation_and_internal_data(self):
        sample = score.load("initial")["support"]
        answer = deepcopy(sample["calls"]["codex1"]["answer"])
        answer["Ива"]["evidence"].append("З")
        answer["Кедр"]["draft"] = "Код Малахит. Пункт Восток."
        counts, warnings = score.grade(answer, score.load("reference")["support"][1])
        self.assertEqual(counts, dict(choice=2, evidence=1))
        self.assertEqual(len(warnings), 2)
        del sample["calls"]["evaluate"]
        with self.assertRaises(ValueError):
            list(score.compare(sample, score.load("reference")["support"]))
