"""Очередь проб, разделение источников и проверка открытых ответов кадровой службой."""

import sys
import unittest
from unittest.mock import patch

import test_model_selection as models

with patch.object(sys, "path", [str(models.S), *sys.path]):
    from policy import comparison, shortlist


SIGNAL = dict(skill="planning", source="aipm", metric="scores.risk", reason="Нужна оценка рисков.")
TOKENS = dict(input=100, cached=0, write=0, output=30, reasoning=10)


def prepare(**options):
    suite = {"kind": "suite", "work": "A", "suite": dict(cases=[{}, {}], repeats=2, signal=SIGNAL, **options)}
    job = dict(min_score=80, risk="normal", min_models=2, min_providers=2)
    plan = dict(currency="USD", jobs={"A": job}, priority="quality")
    profiles, excluded = {}, {}
    for name, provider, mode, score, cost in [
            ("a", "one", "low", "0.3", "0.1"), ("b", "one", "high", "0.95", "0.2"),
            ("c", "two", "high", "0.5", "0.3"), ("d", "one", "low", "0.8", "0.25")]:
        evidence = dict(source="aipm", basis="model_id", scores={"risk": score}, mode=mode)
        profiles[name] = dict(public_evidence=[evidence], reasoning=mode)
        info = dict(config=name, role="examiner", provider=provider, runtime=name, reasoning=mode,
                    model="first" if name in ("a", "b") else name,
                    next="benchmark", fingerprint="series-" + name, probe_estimate=cost)
        excluded[name] = dict(comparison=info)
    return dict(candidates={}, excluded=excluded), profiles, [suite], plan


def observed(name, mode="high", passed=3, errors=0, **updates):
    sample = dict(config=name, profile=name, role="examiner", reasoning=mode, purpose="benchmark",
                  series="series-" + name, passed=passed, critical_errors=errors,
                  count=3, mean_ms=97, peak_ms=105, expired=0, last="2026-12-24")
    return [dict(sample, **updates)]


class TestShortlist(unittest.TestCase):
    def test_signal_bound_to_skill_and_real_metric(self):
        for update in (dict(metric="repetitions"), dict(source="unknown"), dict(skill="another")):
            with self.assertRaises(ValueError):
                shortlist.validate({"signal": dict(SIGNAL, **update)}, {"planning": 1})
        for invalid in (dict(TOKENS, reasoning=True), dict(TOKENS, cached=-1), {"input": 2}):
            with self.assertRaises(ValueError):
                shortlist.validate({"probe_tokens": invalid}, {})
        shortlist.validate({"probe_tokens": TOKENS, "signal": SIGNAL}, {"planning": 1})
        for source, metrics in shortlist.METRICS.items():
            self.assertNotIn("cases", metrics, source)

    def test_cold_start_order_and_diversity(self):
        report, profiles, events, plan = prepare(probe_tokens=TOKENS)
        shortlist.build("A", report, profiles, {}, events, plan, False)
        view = report["screening"]
        self.assertEqual(view["recommended"], ["b", "c"])
        self.assertEqual(view["calls"], 8)
        self.assertEqual(view["estimate"], "0.5")
        self.assertEqual(view["queue"][0]["public"]["value"], "0.95")
        self.assertEqual(view["queue"][1]["rank"], 3)
        self.assertEqual(view["queue"][0]["reasoning"], "high")
        self.assertEqual(report["candidates"], {})
        plan["priority"] = "cost"
        shortlist.build("A", report, profiles, {}, events, plan, False)
        self.assertEqual(report["screening"]["recommended"], ["a", "c"])
        plan["jobs"]["A"].update(min_providers=1)
        shortlist.build("A", report, profiles, {}, events, plan, False)
        self.assertEqual(report["screening"]["recommended"], ["a", "d"])

    def test_no_guess_for_unrelated_ambiguous_or_stale_results(self):
        report, profiles, events, plan = prepare()
        profiles["b"]["public_evidence"][0]["mode"] = "low"
        profiles["a"]["public_evidence"] *= 2
        profiles["d"]["public_evidence"][0]["setup"] = "agent"
        profiles["c"]["failed_sources"] = ["aipm"]
        shortlist.build("A", report, profiles, {}, events, plan, False)
        queue = report["screening"]["queue"]
        self.assertTrue(all("public_gap" in r and "public" not in r and "estimate" not in r for r in queue))
        self.assertNotIn("estimate", report["screening"])

    def test_history_requires_the_same_protocol_and_role(self):
        report, profiles, events, plan = prepare(probe_tokens=TOKENS)
        groups = {"d": observed("d", "low"), "a": observed("a", "low", 2, 1),
                  "b": observed("b", role="unrelated"), "c": observed("c", expired=2)}
        for priority in ("quality", "cost", "time"):
            plan["priority"] = priority
            shortlist.build("A", report, profiles, groups, events, plan, False)
            view = report["screening"]
            self.assertEqual(view["queue"][-1]["agent"], "a")
            if priority != "cost":
                self.assertEqual(view["recommended"][0], "d")
            self.assertEqual({r["agent"] for r in view["queue"] if "history" in r}, {"d", "a"})
        profiles["d"]["incomplete_history"] = True
        shortlist.build("A", report, profiles, groups, events, plan, False)
        self.assertTrue(all("history" not in r for r in report["screening"]["queue"] if r["agent"] == "d"))

    def test_missing_provider_and_recommendation_to_stop(self):
        report, profiles, events, plan = prepare()
        del report["excluded"]["c"]
        shortlist.build("A", report, profiles, {}, events, plan, False)
        self.assertEqual(report["screening"]["uncovered_providers"], 1)
        shortlist.build("A", report, profiles, {}, events, plan, True)
        self.assertEqual(report["screening"]["calls"], 0)
        self.assertFalse(report["screening"]["recommended"])

    def test_published_interview_scores_bound_to_series_and_condition(self):
        from model_knowledge import sources
        from tempfile import TemporaryDirectory
        from pathlib import Path
        with TemporaryDirectory() as folder:
            source = sources(Path(folder))["reqelicit"]
        key = "5" * 64
        signal = dict(skill="interview", source="reqelicit", metric="metrics.ire.mean", reason="Выявить пропуски")
        data = dict(signal=signal, matches=dict(digest=source["digest"], condition="Non-CoT",
                    profiles={key: dict(model=source["rows"][0]["model"], reason="Условия интервью проверены")}))
        shortlist.validate(data, {"interview": 2})
        info = dict(config=key, reasoning="low")
        rows = shortlist.linked(data, source, info)
        value, details = shortlist.public(dict(public_evidence=rows, reasoning="low"), signal)
        self.assertIsNotNone(value)
        self.assertEqual(details["condition"], "Non-CoT")
        self.assertEqual(details["basis"], "reviewed_label")
        self.assertFalse(shortlist.linked(data, dict(source, digest="other"), info))
        self.assertFalse(shortlist.linked(data, source, dict(info, config="other")))
        data["matches"]["profiles"][key]["value"] = 1
        with self.assertRaises(ValueError):
            shortlist.validate(data, {"interview": 2})

    def test_time_priority_follows_quality_gates(self):
        def rank(ms):
            return comparison.objective([dict(comparison=dict(peak_ms=ms, expected="1", score=10000))],
                                        {"priority": "time"})
        self.assertLess(rank(6), rank(12))


class InstalledManagement(unittest.TestCase):
    def setUp(self):
        case = self.case = models.TestSelection()
        self.addCleanup(case.doCleanups)
        case.setUp()

    def test_cost_and_effort_before_any_calls(self):
        c = self.case
        c.config("fast", "provider_a", "low")
        c.samples.update(probe_tokens=TOKENS)
        c.setup_comparison()
        c.tariff("fast", "0.5")
        preview = c.staff("benchmark", "PREPARE")
        self.assertEqual([r["runtime"] for r in preview["pending"]], ["fast", "beta"])
        self.assertEqual(preview["screening"]["estimate"], "0.00042")
        self.assertEqual(len(c.staff("benchmark", "PREPARE", "--full")["pending"]), 3)
        self.assertEqual(c.staff("economy")["count"], 0)
        self.assertFalse(c.match()["selected"])
        candidate = preview["pending"][0]
        c.staff("benchmark", "PREPARE", candidate["agent"], "--apply", candidate["revision"])
        c.samples["probe_tokens"] = dict(TOKENS, input=200)
        c.staff("suite", "PREPARE", c.file(c.samples))
        self.assertEqual(c.staff("benchmark", "PREPARE")["configurations"], 2)
        self.assertEqual(c.staff("economy")["count"], 2)

    def test_open_cases_wait_for_grade_and_reject_wrong_proof(self):
        c = self.case
        for row in c.samples["cases"]:
            del row["expected"]
            row["rubric"] = {"decision": "Ответ содержит решение о повторе."}
        c.setup_comparison()
        candidate = c.staff("benchmark", "PREPARE")["pending"][0]
        key = candidate["agent"]
        run = ("benchmark", "PREPARE", key, "--apply", candidate["revision"])
        self.assertEqual(c.staff(*run)["kind"], "awaiting_grade")
        c.staff(*run, fail=True)
        self.assertFalse(c.match()["selected"])
        self.assertEqual(c.staff("benchmark", "PREPARE")["pending"], [])
        cmd = ("grade", "PREPARE", key)
        c.staff(*cmd, issuer=models.PM, fail=True)
        preview = c.staff(*cmd)
        grades = {k: {"decision": {"pass": True, "reason": "Решение указано", "quote": "repeat"}}
                  for k in preview["responses"]}
        data = dict(revision=preview["revision"], reviews=grades)
        first = next(iter(grades))
        c.staff(*cmd, "--file", c.file(dict(data, revision="stale")), fail=True)
        c.staff(*cmd, "--file", c.file(dict(data, reviews={})), fail=True)
        grades[first]["decision"]["quote"] = "absent"
        c.staff(*cmd, "--file", c.file(data), fail=True)
        grades[first]["decision"] = {"pass": False, "reason": "Не указан момент проверки."}
        result = c.staff(*cmd, "--file", c.file(data))
        self.assertEqual(result["kind"], "comparison")
        c.staff(*cmd, "--file", c.file(data), fail=True)
        trial = c.match()["works"]["PREPARE"]["excluded"][key]["comparison"]
        self.assertEqual(trial["critical_errors"], ["one"])
        self.assertEqual(c.staff("economy")["count"], 2)


class MarketStudy(unittest.TestCase):
    def test_filter_profiles_by_work_and_effort_before_launch(self):
        import json
        import test_resources as t
        import test_selection
        import test_business_benchmarks as boards

        trial = t.RegistryTests()
        self.addCleanup(trial.doCleanups)
        trial.setUp()
        project = test_selection.TestSelection()
        self.addCleanup(project.doCleanups)
        project.setUp()
        c = project.case
        c.staffed_project("exhibit", "Проверить спрос на выставку", parts=("marketing",))
        for name in ("market", "demand"):
            project.profile(c.first / "team/methods/marketing" / (name + ".toml"))
        trial.root = c.first.parents[1]

        def read(host, path, headers=None):
            if path in ("/api/v1/models/user", "/api/v1/models"):
                return json.dumps(dict(data=[dict(t.ITEM, id="anthropic/claude-demo",
                                                  reasoning={"supported_efforts": ["medium", "high"]})]))
            if host == "marketingbenchmark.ai" and path == "/":
                self.assertFalse(headers)
                return boards.marketing()
            raise OSError

        trial.read.side_effect = read
        trial.prepare(reasoning=["medium", "high"])
        plan = c.home / "plan.json"
        jobs = {k: dict(calls=1, risk="normal", min_models=1, after=[], min_score=90,
                        acceptance="Обосновать границы вывода о спросе") for k in ("MARKET", "DEMAND")}
        plan.write_text(json.dumps(dict(goal="Проверить прогноз посещаемости", priority="quality",
                                        ceiling="1", currency="USD", jobs=jobs)))
        c.staff("plan", plan, "--issuer", models.PM)
        c.staff("suite", "MARKET", models.EXAMPLE / "market-open.json", "--issuer", models.HR)
        result = project.match("--full", works=("MARKET", "DEMAND"))
        section = result["works"]["MARKET"]["screening"]
        first, other = section["queue"]
        self.assertEqual((first["reasoning"], first["public"]["value"]), ("medium", "1"))
        self.assertEqual(section["recommended"], [first["agent"]])
        self.assertNotIn("public", other)
        self.assertFalse(result["selected"])
        self.assertFalse((c.first / "runs").exists())
