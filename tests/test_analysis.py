"""Проверка методик, оценок вопросов и сравнения контрольных интервью."""

import copy
import json
import shutil
import sqlite3
import sys
import tempfile
import unittest
from datetime import UTC, datetime, timedelta
from pathlib import Path
from unittest.mock import patch

import test_interview
import test_releases

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import interview
import interview_benchmark as bench
import method_sources
import techniques


class AnalysisTests(unittest.TestCase):
    def setUp(self):
        self.db = sqlite3.connect(":memory:")
        self.addCleanup(self.db.close)

    def record(self, *changes):
        state = interview.run(self.db)
        batch = {"version": state["version"], "method": state["method"], "changes": list(changes)}
        return interview.run(self.db, batch)

    def test_all_cases_have_profiles_and_executable_methods(self):
        cases = bench.load(bench.CASES)
        library = techniques.catalog()
        self.assertEqual(set(interview.profile_catalog()), {row["profile"] for row in cases.values()})
        self.assertEqual(set(library), {row["technique"] for row in cases.values()})
        self.assertGreaterEqual(len(library), 12)
        self.assertGreaterEqual(len(interview.profile_catalog()), 17)
        sources = json.loads(method_sources.BASE.read_text())
        self.assertEqual(set(library), set(sources))
        for key, case in cases.items():
            name = case["technique"]
            item = library[name]
            self.assertEqual(sources[name]["url"], item["source"])
            self.assertEqual(method_sources.trial(name, item), "passed")
            q = dict(test_interview.question(key), question=item["example"])
            # Два случая с одним приёмом могут содержать одинаковый пример.
            db = sqlite3.connect(":memory:")
            self.addCleanup(db.close)
            initial = interview.run(db)
            ask = test_interview.ask(key)
            ask["review"]["signal"] = item["signal"]
            ask["review"]["step"] = item["practice"]["steps"][0]["id"]
            state = interview.run(
                db,
                {
                    "version": 0,
                    "method": initial["method"],
                    "changes": [{"op": "profile", "name": case["profile"]}, q, ask],
                },
            )
            self.assertEqual(state["techniques"], [name])
            self.assertIn(case["profile"], state["profiles"])
            self.assertEqual(state["nodes"][key]["review_check"]["version"], item["version"])
        self.record(*({"op": "profile", "name": k} for k in interview.profile_catalog()))

    def test_answer_already_covers_rephrased_question(self):
        self.record(
            dict(test_interview.question("result"), question="Что показать после проигрыша?"),
            test_interview.ask("result"),
        )
        state = self.record(
            dict(
                test_interview.answer("result", "Время и сравнение с другими игроками"),
                settles=["ranking.audience"],
                signals=["conditions", "ambiguity"],
            )
        )
        self.assertEqual(state["resolved"]["ranking.audience"], ["result"])
        self.assertEqual(state["nodes"]["result"]["suggestions"]["conditions"], ["decision_tables"])
        ask = test_interview.ask("other")
        ask["review"]["focus"] = "ranking.audience"
        with self.assertRaisesRegex(ValueError, "result"):
            self.record(dict(test_interview.question("other"), question="Чьи результаты во второй таблице?"), ask)
        self.assertEqual(interview.run(self.db), state)
        useful = test_interview.ask("limit")
        useful["review"]["focus"] = "ranking.per_player"
        self.record(
            dict(test_interview.question("limit", "result"), question="Сколько мест может занять один игрок?"),
            useful,
        )
        self.record(test_interview.answer("limit", "Одно"), test_interview.wrap("end"))
        state = self.record(test_interview.feedback("end", "Нет", False))
        self.assertIsNone(state["pending"])
        state = self.record(test_interview.answer("result", "Сравнивать только личные результаты"))
        self.assertNotIn("ranking.audience", state["resolved"])
        self.assertNotIn("ranking.per_player", state["resolved"])

    def test_review_rejects_misdirection_and_incomplete_or_leading_questions(self):
        q = test_interview.question("one")
        ask = test_interview.ask("one")
        with self.assertRaisesRegex(ValueError, "review"):
            self.record(q, {"op": "ask", "id": "one"})
        for invalid in [
            {"signal": "unknown"},
            {"technique": "laddering"},
            {"gap": " "},
            {"checked": ""},
            {"plain": False},
            {"neutral": False},
            {"authority": "market"},
            {"alternatives": [{"answer": "Да", "effect": "Оставить"}, {"answer": "Нет", "effect": "оставить!"}]},
        ]:
            with self.subTest(invalid=invalid), self.assertRaises(ValueError):
                self.record(q, dict(ask, review={**ask["review"], **invalid}))
        with self.assertRaises(ValueError):
            self.record(dict(q, question="Кто? Когда?"), ask)
        self.assertEqual(interview.run(self.db)["version"], 0)

    def test_change_in_unused_method_has_no_effect(self):
        with tempfile.TemporaryDirectory() as folder:
            source = interview.ROOT / "methods"
            shutil.copytree(source, Path(folder) / "methods")
            with patch.object(interview, "ROOT", Path(folder)):
                self.record(test_interview.question("one"), test_interview.ask("one"))
                for name, affected in (("pre_mortem", False), ("example_mapping", True)):
                    p = Path(folder) / "methods/interview/analysis" / (name + ".expertise")
                    p.write_text(p.read_text() + "\n# Изменение\n")
                    self.assertEqual(bool(interview.run(self.db).get("method_changed")), affected)

    def test_offline_installed_catalog_and_explicit_method(self):
        case = test_releases.TestReleases()
        self.addCleanup(case.doCleanups)
        case.setUp()
        case.run_cli(ROOT / "install.py", "--core", "--module", case.module, ".")
        case.run_cli(case.cli, "install-roles", case.package)
        case.run_cli(
            case.cli,
            "compose",
            "route",
            "--goal",
            "Разобрать задержку отправки",
            "--entry",
            "jebiga_project_manager",
            "--member",
            test_releases.ANALYST,
            "--service",
            "jebiga_staffing",
            "--part",
            "interview",
            "--from",
            case.components,
            "--expertise",
            test_releases.ANALYST + "=five_whys",
        )
        case.run_cli(case.cli, "new", "--team", "route")
        script = case.first / "team/tools/interview.py"
        self.assertEqual(len(json.loads(case.run_cli(script, "profiles"))), 17)
        self.assertEqual(list(json.loads(case.run_cli(script, "techniques", "--signal", "cause"))), ["five_whys"])
        self.assertEqual(
            set(json.loads(case.run_cli(script, "start", "--offline"))["source_review"]),
            set(techniques.catalog()),
        )
        brief = case.run_cli(case.cli, "brief", "JEBIGA-001", test_releases.ANALYST)
        self.assertIn("five_whys", brief)
        self.assertNotIn("jobs_to_be_done (", brief)

    def test_source_change_and_network_failure_recheck(self):
        data = techniques.catalog()
        item = data["five_whys"]
        html = "<p>5 Whys " + "story " * 150 + "</p>"
        stamp = {
            "url": item["source"],
            "anchor": item["anchor"],
            "digest": method_sources.fingerprint(html, "whys"),
        }
        baseline = {"five_whys": stamp}
        self.assertEqual(
            method_sources.verify("five_whys", item, baseline, lambda url: html)["status"], "current"
        )
        self.assertEqual(
            method_sources.verify("five_whys", item, baseline, lambda url: "<body>wait</body>")["status"],
            "unavailable",
        )
        self.assertEqual(
            method_sources.verify(
                "five_whys",
                dict(item, source="https://invalid.example"),
                baseline,
                lambda url: self.fail("Unregistered"),
            )["status"],
            "unregistered",
        )
        with tempfile.TemporaryDirectory() as folder:
            task = Path(folder)
            now = datetime.now(UTC)

            def offline(url):
                raise OSError("offline")

            with patch.object(techniques, "catalog", return_value={"five_whys": item}):
                changed = method_sources.refresh(task, download=lambda url: html, now=now)
                row = changed["sources"]["five_whys"]
                self.assertEqual((row["status"], row["rule_test"]), ("changed", "passed"))
                self.assertIn(item["trial"], (task / "method-sources.md").read_text())
                self.assertEqual(
                    method_sources.refresh(task, download=offline, now=now + timedelta(days=1)), changed
                )
                failed = method_sources.refresh(task, download=offline, now=now + timedelta(days=7))
                self.assertEqual(failed["sources"]["five_whys"]["status"], "unavailable")
                self.assertEqual(
                    method_sources.refresh(task, offline=True, now=now + timedelta(days=8))["sources"][
                        "five_whys"
                    ]["status"],
                    "offline",
                )

    def test_benchmark_requires_evidence_and_a_common_suite(self):
        cases = {"R07": bench.load(bench.CASES)["R07"]}
        self.assertEqual(bench.prompts(cases), {"R07": cases["R07"]["prompt"]})
        first = bench.form(cases)
        first.update(agent="alpha", reviewer="reviewer", model="offline", methods="base")
        row = first["cases"]["R07"]
        row.update(
            transcript="Повтор? Недостача. Домысел.",
            questions=[{"quote": "Повтор?", "issues": ["repeat", "wrong_recipient"]}],
            unsupported=["Домысел."],
            comments=1,
            input_tokens=10,
            output_tokens=5,
        )
        with self.assertRaises(ValueError):
            bench.score(cases, first)
        for label in ("hidden", "conflicts"):
            row[label] = dict.fromkeys(row[label], False)
        second = copy.deepcopy(first)
        second.update(agent="beta", methods="rules")
        row = second["cases"]["R07"]
        row["hidden"][next(iter(row["hidden"]))] = "Недостача."
        row["questions"] = []
        row["input_tokens"] = None
        delta = bench.compare(cases, [first, second])["results"][1]["delta"]
        self.assertEqual(
            (delta["missed"], delta["repeat"], delta["wrong_recipient"], delta["tokens"]), (-1, -1, -1, None)
        )
        row["unsupported"] = ["Нет такой фразы"]
        with self.assertRaises(ValueError):
            bench.score(cases, second)
        with self.assertRaises(ValueError):
            bench.score({"R07": dict(cases["R07"], prompt="Другая задача")}, first)
