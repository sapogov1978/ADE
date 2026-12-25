"""Проверка условий открытых испытаний и подбора справочных данных без сети."""

import json
from pathlib import Path
import sys
from tempfile import TemporaryDirectory
from types import SimpleNamespace
import unittest
from unittest.mock import Mock, patch

SCRIPTS = Path(__file__).resolve().parents[1] / ".agents/skills/jebiga/scripts"
with patch.object(sys, "path", [str(SCRIPTS), *sys.path]):
    import business_benchmarks as sources
    import model_catalog
    import model_knowledge
    import resources
    import runtime


PROJECT = """<!-- LEADERBOARD:START -->
0 to 1 scale
|Model|Overall|Scheduling|Estimation|Prioritization|Risk|Communication|Task reps|Status|
|---|---|---|---|---|---|---|---|---|
|openai/sample|0.7|0.6|0.7|0.7|0.8|0.7|12|preliminary|
<!-- LEADERBOARD:END -->"""
CEO = """model,model_name,overall,n,Strategic Thinking,Operational Excellence,Leadership & Communication,Financial Acumen,Risk & Ethics,Innovation & Growth
openrouter/demo/a,Sample,110.5,7,112.3,0,,130,,105"""
PROCESS = """1-shot; grok-4.7 used as a judge
|Model|Score|OS|LRM|CCR|SQT|OCR|FMS|MCA|PPM|ORF|RPR|
|---|---|---|---|---|---|---|---|---|---|---|---|
|gpt-test-XHIGH|**40.0**|:x:|:white_check_mark:|5|5|5|5|5|5|5|:mage_woman: **5**|"""
DII = """DII v1.0 Muscle 500 tasks
|#|Model|Index|DB QA|DB Analysis & Ops|App Debug|Human-centric|Data Science|Query Opt.|Computer-Use|
|---|---|---|---|---|---|---|---|---|---|
|1|Sample (high)|**65**|60|70|50|80|50|85|60|"""


def table(rows):
    return "<table>" + "".join("<tr><td>" + "</td><td>".join(row) + "</td></tr>" for row in rows) + "</table>"


def marketing():
    text = "Last run <!-- -->Dec 5, 2026<br>All models use medium effort."
    fields = ["Copy", "Ads", "SEO", "Email", "Conversion", "Analytics", "Strategy"]
    rows = [["Setup", *(k + "5 tasks" for k in fields)], ["Claude Demo"]]
    for i, setup in enumerate(["Model only", "+ Marketing Skills", "+ Magister"], 1):
        text += (f'<a data-model="claude-demo-medium" aria-label="Claude Demo, {setup}: '
                 f'{20*i}%, {7*i} of 35 tasks fully right">Cost per task <b>{i}.3¢</b>'
                 f'Median time per task <b>{i}<!-- --> s</b></a>')
        rows.append([setup] + [f"{20*i}%"] * 7)
    return text + table(rows)


class Benchmarks(unittest.TestCase):
    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name) / ".jebiga"
        self.root.mkdir()
        self.args = SimpleNamespace(domain=None, benchmark=None, model=None, provider=None, full=False)

    def test_management_samples_and_missing_scores(self):
        project, = sources.parse("aipm", PROJECT, None)
        self.assertEqual((project["status"], project["repetitions"]), ("preliminary", 12))
        self.assertEqual(sources.routes("aipm", project), [("openrouter/openai/sample", "model_id")])
        report, = sources.parse("ceo", CEO, None)
        self.assertEqual(report["overall"], "110.5")
        self.assertEqual(report["scores"]["operations"], "0")
        self.assertIsNone(report["scores"]["leadership"])
        self.assertEqual(report["observations"], 7)
        for invalid in (PROJECT.replace("0.8", "1.1"), PROJECT.replace("preliminary", "stable"),
                        PROJECT.split("<!-- LEADERBOARD:END")[0]):
            with self.assertRaises(ValueError):
                sources.parse("aipm", invalid, None)
        with self.assertRaises(ValueError):
            sources.parse("ceo", CEO + "\n" + CEO.splitlines()[1], None)

    def test_preserve_judge_mode_and_identifiers(self):
        row, = sources.parse("process", PROCESS, None)
        self.assertEqual((row["judge"], row["scores"]["RPR"]), ("grok-4.7", "5"))
        self.assertEqual(sources.routes("process", row), [("openrouter/openai/gpt-test-XHIGH", "model_id")])
        dii, = sources.parse("dii", DII, None)
        self.assertEqual((dii["mode"], dii["scores"]["interaction"]), ("high", "80"))
        self.assertEqual(sources.routes("dii", dii), [])
        for name, bad in [("dii", DII.replace("500", "600")), ("dii", DII.replace("85", "110")),
                          ("process", PROCESS.replace("4.7", "4.8"))]:
            with self.assertRaises(ValueError):
                sources.parse(name, bad, None)

    def test_interview_keeps_both_conditions_and_spread(self):
        rows = [["LLMs", "#Turns", r"IRE ↑\uparrow", r"TKQR ↑\uparrow"], ["Non-CoT", "CoT"] * 3]
        for i in range(7):
            rows.append([f"Model {i}"] + [v + r" ±\pm 0.01" for v in ("9", "10", "0.3", "0.4", "0.5", "0.6")])
        text = '<figure id="S5.T4">' + table(rows) + "</figure>"
        results = sources.parse("reqelicit", text, None)
        self.assertEqual(len(results), 14)
        self.assertEqual([r["mode"] for r in results[:2]], ["Non-CoT", "CoT"])
        self.assertEqual(results[0]["metrics"]["ire"], {"mean": "0.3", "sd": "0.01"})
        self.assertEqual(results[1]["metrics"]["tkqr"]["mean"], "0.6")
        with self.assertRaises(ValueError):
            sources.parse("reqelicit", text.replace("0.6", "1.6"), None)

    def test_only_standalone_result_matches_profile_and_mode(self):
        records = sources.parse("magister", marketing(), None)
        self.assertEqual([r["setup"] for r in records], ["model_only", "skills", "agent"])
        self.assertEqual([r["passed"] for r in records], [7, 14, 21])
        self.assertEqual((records[2]["cost_per_task_cents"], records[2]["median_seconds"]), ("3.3", 3))
        info = model_knowledge.entry("magister", records, "2026-12-25")
        with patch.object(model_knowledge, "sources", return_value={"magister": dict(info, origin="bundle")}):
            config = dict(adapter="claude", model="claude-demo", reasoning="medium")
            row, = resources.references(self.root, config)
            self.assertEqual((row["domain"], row["passed"]), ("marketing", 7))
            self.assertFalse(resources.references(self.root, dict(config, reasoning="high")))
        for invalid in (marketing().replace(">20%<", ">40%<", 1), marketing().replace("¢", "€"),
                        marketing().replace("35 tasks", "40 tasks")):
            with self.assertRaises(ValueError):
                sources.parse("magister", invalid, None)

    def test_pm_agi_pins_revision_skips_self_review_and_discards_text(self):
        sizes = dict(action_based=20, critical_thinking=20, google_ads=227, meta_ads=227)
        result = dict(benchmark="PM-AGI Benchmark v2.0.0", model="gemini-demo", provider="Google",
                      evaluated_at="2026-05-03T12:00:00", total_questions=494, overall_score=0.5,
                      category_scores={k: dict(count=n, score=0.5) for k, n in sizes.items()}, results=["secret"])
        manifest = dict(id="Hawky-ai/pm-agi-leaderboard", sha="a"*40,
                        siblings=[dict(rfilename="results/demo.json"), dict(rfilename="results/x-self-eval.json")])
        fetch = Mock(return_value=json.dumps(result))
        row, = sources.parse("pm_agi", json.dumps(manifest), fetch)
        fetch.assert_called_once_with("huggingface.co", "/spaces/Hawky-ai/pm-agi-leaderboard/raw/" +
                                      "a"*40 + "/results/demo.json")
        self.assertEqual(row["scores"]["google_ads"], "0.5")
        self.assertNotIn("secret", json.dumps(row))
        fetch.reset_mock()
        manifest["siblings"][0]["rfilename"] = "results/../other.json"
        with self.assertRaises(ValueError):
            sources.parse("pm_agi", json.dumps(manifest), fetch)
        fetch.assert_not_called()

    def test_public_domains_offline_and_incompatible_filters(self):
        with patch.object(model_catalog, "read", side_effect=AssertionError):
            for name, tests in sources.DOMAINS.items():
                self.args.domain = name
                view = model_knowledge.public(self.root, self.args, {})
                self.assertTrue(view["reference_only"])
                self.assertEqual(set(view["public"]), set(tests))
                for source in view["public"].values():
                    self.assertEqual(source["domain"], name)
                    self.assertEqual(len(source["records"]), min(10, source["count"]))
                    self.assertEqual(source["count"], len(source["records"]) + source["omitted"])
        self.args.domain, self.args.benchmark = "marketing", "ceo"
        with self.assertRaises(ValueError):
            model_knowledge.public(self.root, self.args, {})

    def test_changed_format_keeps_last_successful_copy(self):
        cfg = dict(access={}, models=[], reasoning=[], hours=24, offline=False)
        self.args.domain, self.args.benchmark = "marketing", "magister"

        def read(host, path):
            if host == "marketingbenchmark.ai" and path == "/":
                return page
            raise OSError

        with patch.object(model_catalog, "read", side_effect=read):
            page = marketing()
            data = resources.refresh(self.root, self.root.parent, cfg, {})
            before = model_knowledge.public(self.root, self.args, data)["public"]["magister"]
            self.assertEqual(before["origin"], "refresh")
            self.assertEqual(data["profiles"], {})
            page = page.replace("medium effort", "high effort")
            data = resources.refresh(self.root, self.root.parent, cfg, data)
            after = model_knowledge.public(self.root, self.args, data)["public"]["magister"]
            self.assertEqual(after, dict(before, refresh_failed=True))
