"""Проверка открытых данных, повторного учёта и границ организации без вызовов моделей."""

import json
import os
from pathlib import Path
import re
import sys
import tempfile
from types import SimpleNamespace
import unittest
from unittest.mock import patch

SCRIPTS = Path(__file__).resolve().parents[1] / ".agents/skills/jebiga/scripts"
with patch.object(sys, "path", [str(SCRIPTS), *sys.path]):
    import model_catalog
    import model_knowledge
    import resources
    import runtime
    from policy import experience, metering

SUMMARY = """<!-- LEADERBOARD_START -->
|Model|Hallucination Rate|Factual Consistency Rate|Answer Rate|Average Summary Length (Words)|
|---|---|---|---|---|
|google/demo|5.2 %|94.8 %|93 %|75|
<!-- LEADERBOARD_END -->"""
TABLE = """**Table: `{}`**
|model|avg_score|model|avg_score|model|avg_score|
|---|---|---|---|---|---|
|demo|0.8000|demo-b|1.0000| | |"""
FINANCE = "\n\n".join(TABLE.format(name) for name in
                      ("domain_rank_public_benchs", "exams_like_rank", "trading_rank"))


class KnowledgeTests(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.base = Path(folder.name)
        self.root = self.base / "one" / ".jebiga"
        self.root.mkdir(parents=True)
        self.api = SimpleNamespace(STATE=self.root, TASK=re.compile(r"JEBIGA-[0-9]{3,}"))
        self.args = SimpleNamespace(model=None, provider=None, benchmark=None, role=None, full=True)
        clean = patch.dict(os.environ, {"JEBIGA_ORG_PROJECTS": ""})
        clean.start()
        self.addCleanup(clean.stop)

    def test_separate_units_and_schema_failures(self):
        rows = model_catalog.finance(FINANCE)
        self.assertEqual(len(rows), 6)
        self.assertEqual(rows[0]["avg_score"], "0.8000")
        self.assertEqual(len(set(r["test"] for r in rows)), 3)
        self.assertEqual(model_catalog.summaries(SUMMARY)[0]["answered_pct"], "93")
        with self.assertRaises(ValueError):
            model_catalog.summaries(SUMMARY.replace("93 %", "130 %"))
        with self.assertRaises(ValueError):
            model_catalog.finance(FINANCE.replace("avg_score", "avg_rank"))

    def test_initial_and_partial_update(self):
        cfg = dict(access={}, models=[], reasoning=[], hours=24, offline=False)
        with patch.object(model_catalog, "read", side_effect=AssertionError):
            first = model_knowledge.public(self.root, self.args, {})
            self.assertEqual(set(first["public"]), set(model_catalog.SOURCES))
            self.assertTrue(all(r["origin"] == "bundle" for r in first["public"].values()))
            self.assertFalse(list(self.root.iterdir()))

        def read(host, path, headers=None):
            self.assertFalse(headers)
            if "vectara" in path:
                return SUMMARY
            if "FinamAILab" in path:
                return FINANCE
            raise OSError

        with patch.object(model_catalog, "read", side_effect=read):
            data = resources.refresh(self.root, self.base, cfg, {})
        self.assertEqual(data["profiles"], {})
        self.assertEqual(len(data["benchmarks"]), 7)
        self.assertIsNone(resources.tariff(self.root, dict(adapter="openrouter", model="google/demo")))
        self.args.benchmark = "vectara"
        before = model_knowledge.public(self.root, self.args, data)["public"]["vectara"]
        self.assertEqual(before["origin"], "refresh")
        cfg_match = dict(adapter="gemini", model="demo")
        self.assertEqual(resources.references(self.root, cfg_match)[0]["basis"], "model_id")
        self.assertFalse(resources.references(self.root, dict(cfg_match, model="demo-b")))
        self.assertFalse(resources.references(self.root, dict(cfg_match, project_adapter="gemini")))
        with patch.object(model_catalog, "read", side_effect=OSError):
            failed = resources.refresh(self.root, self.base, cfg, data)
        after = model_knowledge.public(self.root, self.args, failed)["public"]["vectara"]
        self.assertEqual(dict(before, refresh_failed=True), after)
        self.assertNotIn("profiles", json.loads((self.root / model_knowledge.FILE).read_text()))

    def receipt(self, root, run, *, task="JEBIGA-001", mode="high", purpose="work", status="completed"):
        folder = root / "tasks" / task
        (folder / "runs").mkdir(parents=True, exist_ok=True)
        record = dict(task=task, id=run*32, role="jebiga_editor", runtime=dict(name="example", adapter="test",
                      model="local", reasoning=mode, version="1.0.0", credential="env:DO_NOT_PUBLISH"),
                      binding=dict(purpose=purpose, agent="private-name"), elapsed_ms=10, started=runtime.now(),
                      status=status, result="unpublished answer")
        if status == "completed":
            record["usage"] = dict(input_tokens=10, output_tokens=2)
        runtime.save(runtime.receipt_path(folder, record["id"]), record)
        return folder, record

    def test_distinct_groups_and_no_disclosure(self):
        self.receipt(self.root, "a")
        self.receipt(self.root, "b", task="JEBIGA-002")
        self.receipt(self.root, "c", mode="low", status="failed")
        self.receipt(self.root, "d", purpose="trial")
        self.receipt(self.root, "e", status="running")
        data = experience.report(self.api, None, None, self.args)
        self.assertEqual(data, experience.report(self.api, None, None, self.args))
        self.assertEqual(data["group_count"], 3)
        rows = {(r["purpose"], r["reasoning"]): r for r in data["groups"]}
        self.assertEqual(rows["work", "high"]["known_tokens"], 24)
        self.assertEqual(rows["work", "low"]["missing_usage"], 1)
        self.assertEqual(rows["work", "low"]["failed"], 1)
        for value in ("unpublished answer", "private-name", "DO_NOT_PUBLISH", "accepted", "passed"):
            self.assertNotIn(value, json.dumps(data))
        self.args.role = "jebiga_another"
        self.assertEqual(experience.report(self.api, None, None, self.args)["groups"], [])

    def test_projects_require_explicit_membership_and_ignore_duplicate_receipts(self):
        other = self.base / "other" / ".jebiga"
        _, record = self.receipt(self.root, "a")
        folder, _ = self.receipt(other, "b")
        runtime.save(runtime.receipt_path(folder, record["id"]), record)
        os.environ["JEBIGA_ORG_PROJECTS"] = str(other.parent)
        local = experience.collect(self.api, None, None)
        self.assertEqual(local["scope"], "project")
        self.assertEqual(local["groups"][0]["count"], 1)
        os.environ["JEBIGA_ORG_PROJECTS"] += os.pathsep + str(self.root.parent)
        joint = experience.collect(self.api, None, None)
        self.assertEqual(joint["scope"], "organization")
        self.assertEqual(joint["groups"][0]["count"], 2)
        self.assertEqual(joint["duplicate_runs"], 1)
        self.assertNotIn(str(other), json.dumps(joint))

    def test_corrupt_series_never_turns_into_success(self):
        folder, record = self.receipt(self.root, "a", purpose="benchmark")
        self.receipt(self.root, "b", task="JEBIGA-002")
        record["binding"].update(fingerprint="case-set", case="case", attempt=1)
        path = runtime.receipt_path(folder, record["id"])
        runtime.save(path, record)
        metering.record(folder, "comparison", "hr", fingerprint="case-set", expires="2000-01-01",
                        runs=[dict(id=record["id"], digest=metering.digest(record), case="case",
                                   attempt=1, passed=False, critical=True)])
        row = experience.collect(self.api, None, None)["groups"][0]
        self.assertEqual((row["passed"], row["critical_errors"], row["expired"]), (0, 1, 1))
        runtime.save(path, dict(record, result="changed"))
        report = experience.collect(self.api, None, None)
        self.assertFalse(report["complete"])
        self.assertEqual(report["skipped_tasks"], 1)
        self.assertEqual([r["purpose"] for r in report["groups"]], ["work"])
