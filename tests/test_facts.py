"""Проверка фактов отдельно от сценария интервью."""

from datetime import date
import json
from pathlib import Path
import re
import sys
import tempfile
import unittest
from unittest.mock import patch

from fact_fixture import admit, claim, fact, finding, review
import test_releases

sys.path.insert(0, str(test_releases.ROOT / "tools"))
import check_methods
from policy import facts


class TestFactLibrary(unittest.TestCase):
    def test_guide_and_inclusive_expiry(self):
        guide = test_releases.ROOT / test_releases.SKILL / "references/facts.md"
        request, author, critic = map(json.loads, re.findall(r"```json\n(.*?)```", guide.read_text(), re.S))
        library = check_methods.packages()
        with tempfile.TemporaryDirectory() as folder, patch.object(facts, "date", wraps=date) as clock:
            task = Path(folder) / "tasks/JEBIGA-001"
            (task / "evidence").mkdir(parents=True)
            (task / "question.md").write_text("Сверить запись журнала. Речь о наблюдении за проходом.")
            (task / "evidence/register.md").write_text("Группа прошла через вход Б.")
            clock.today.return_value = date(2026, 12, 24)
            entry = facts.open_claim(task, request, library)
            report, status = facts.submit(task, author, request, library[request["method"]])
            self.assertEqual(status, "pending")
            entry.update(report=report, revision="sample")
            critic["revision"] = entry["revision"]
            entry["status"] = facts.review(task, entry, critic)
            clock.today.return_value = date(2027, 1, 31)
            facts.guard(Path(folder), task.name, json.dumps(entry))
            clock.today.return_value = date(2027, 2, 1)
            with self.assertRaisesRegex(ValueError, "срок"):
                facts.guard(Path(folder), task.name, json.dumps(entry))

    def test_applicability_and_steps_of_every_method(self):
        methods = {k: v for k, v in check_methods.packages().items() if v.get("domain") == "facts"}
        self.assertGreaterEqual(len(methods), 10)
        with tempfile.TemporaryDirectory() as folder:
            task = Path(folder)
            for name, method in methods.items():
                with self.subTest(name=name):
                    conditions = {key: dict(status=status, source="case.md", quote=key)
                                  for field, status in (("when", "confirmed"), ("exclude", "absent"))
                                  for key in method[field]}
                    (task / "case.md").write_text("\n".join(conditions))
                    item = claim(method=name, conditions=conditions)
                    self.assertEqual(facts.open_claim(task, item, methods)["status"], "open")
                    for key in conditions:
                        with patch.dict(conditions[key], status="unknown"), self.assertRaises(ValueError):
                            facts.open_claim(task, item, methods)
                    report = dict(work="W", finding="Требуется документ", effect="Приостановить решение",
                                  limits="Один архив", confidence="low", grounds="Пустой архив", search="Поиск в архиве",
                                  sources=[], steps={s["id"]: "Результат " + s["id"] for s in method["practice"]["steps"]},
                                  verdict="inconclusive")
                    self.assertEqual(facts.submit(task, report, item, method)[1], "inconclusive")
                    report["steps"].popitem()
                    with self.assertRaises(ValueError):
                        facts.submit(task, report, item, method)


class TestFacts(unittest.TestCase):
    def setUp(self):
        self.case = c = test_releases.TestReleases()
        self.addCleanup(c.doCleanups)
        c.setUp()
        c.staffed_project("verification", "Проверить данные", parts=("fact_checking",))
        self.fact = (c.cli, "fact", c.first.name)
        self.memory = (c.cli, "memory", c.first.name)

    def put(self, name, *options, fail=False):
        return self.case.run_cli(*self.memory, "put", name, "--author", "manager", "--source", "R1",
                                 "--kind", "decision", *options, stdin="Наблюдать вход B", fail=fail)

    def test_sources_conflict_and_independent_review(self):
        c = self.case
        self.assertIn("counterevidence", c.run_cli(*self.fact, "methods"))
        self.put("fact.entry", fail=True)
        self.put("range")
        bad = claim()
        bad["conditions"]["preference"]["status"] = "unknown"
        fact(c, "open", bad, 0, fail=True)
        bad = claim()
        bad["conditions"]["testable_claim"]["quote"] = "Выдуманная фраза"
        fact(c, "open", bad, 0, fail=True)
        basis = ["JEBIGA-001:range@1"]
        fact(c, "open", claim(risk="high", basis_refs=basis), 0)
        fact(c, "open", claim(), 0, fail=True)
        report = finding(c)
        fact(c, "submit", report, 1, fail=True)
        admit(c, "R1", level=3)
        first, second = report["sources"]
        self.assertIn("single_source", fact(c, "submit", report, 1, fail=True))
        report.update(single_source="Единственный журнал входа")
        for bad in (dict(checked="2999-01-01"), dict(valid_until="2025-01-03"), dict(quote="Все прошли через A"),
                    dict(link="https://archive.invalid/report"), dict(snapshot="../evidence/register.md"),
                    dict(stance="supports")):
            with self.subTest(bad=bad):
                fact(c, "submit", dict(report, sources=[dict(second, **bad)]), 1, fail=True)
        fact(c, "submit", dict(report, sources=[second, dict(second, origin="Копия", link=second["snapshot"])]),
             1, fail=True)
        fact(c, "submit", dict(report, sources=[dict(first, stance="refutes")], steps={}), 1, fail=True)
        unknown = fact(c, "submit", dict(report, verdict="inconclusive", sources=[]), 1)
        self.assertEqual(unknown["status"], "inconclusive")
        contradiction = dict(first, stance="supports", quote="Все прошли через главный вход.",
                             snapshot="evidence/order.txt", link="evidence/order.txt", reason="Отчёт за ту же смену")
        (c.first / contradiction["snapshot"]).write_text(contradiction["quote"])
        conflict = fact(c, "submit", dict(report, verdict="conflict", sources=[contradiction, second]), 2)
        self.assertEqual(conflict["status"], "conflict")
        self.put("schedule", "--depends", conflict["ref"], fail=True)
        self.assertIn("conflict", c.run_cli(c.cli, "result", c.first.name, stdin="Готово", fail=True))
        pending = fact(c, "submit", report, 3)
        self.assertEqual(pending["status"], "pending")
        self.assertIn("Автор", fact(c, "review", dict(review(pending), work="CHECK_FACTS"), 4, fail=True))
        admit(c, "R1", review=True, request=2)
        wrong = dict(review(pending), stances=["context", "supports"], verdict="confirmed")
        fact(c, "review", wrong, 4, fail=True)
        rejected = fact(c, "review", dict(wrong, decision="reject"), 4)
        self.assertEqual(rejected["status"], "disputed")
        self.put("schedule", "--depends", rejected["ref"], fail=True)
        pending2 = fact(c, "submit", report, 5)
        fact(c, "review", review(pending), 6, fail=True)
        accepted = fact(c, "review", review(pending2), 6)
        self.assertEqual(accepted["status"], "resolved")
        self.assertEqual(accepted["report"]["verdict"], "refuted")
        ref = accepted["ref"]
        self.put("schedule", "--depends", ref)
        self.put("estimate", "--depends", "JEBIGA-001:schedule@1")
        check = (*self.memory, "check", "JEBIGA-001:estimate@1")
        c.run_cli(*check)
        with patch.dict(facts.workspace.GUARDS, clear=True):
            with self.assertRaisesRegex(ValueError, "модуль"):
                facts.workspace.basis(c.first).check([ref])
        graph = c.run_cli(c.cli, "graph", c.first.name, "--impact", ref.split("@")[0])
        self.assertIn("JEBIGA-001:estimate", graph)
        self.assertNotIn("Группа прошла", graph)
        path = c.first / second["snapshot"]
        original = path.read_bytes()
        path.write_text("Исправленный журнал")
        c.run_cli(*check, fail=True)
        self.assertFalse(json.loads(c.run_cli(*self.fact, "get", "entry"))["current"])
        path.write_bytes(original)
        c.run_cli(*check)
        question = c.first / "question.md"
        initial = question.read_bytes()
        question.write_text("Изменилось условие выбора методики")
        c.run_cli(*check, fail=True)
        question.write_bytes(initial)
        self.put("range", "--base", "1")
        c.run_cli(*check, fail=True)
        self.assertFalse(json.loads(c.run_cli(*self.fact, "list"))[0]["current"])
        self.assertEqual(len(json.loads(c.run_cli(*self.fact, "history", "entry"))), 7)
        self.put("fact.entry", "--base", "7", fail=True)
        fact(c, "open", claim(basis_refs=basis), 7, fail=True)

    def test_literal_and_false_interpretation(self):
        c = self.case
        admit(c, "R1")
        report = finding(c)
        text = "Очередь одна."
        src = dict(report["sources"][0], stance="supports", quote=text, reason="Запись на стенде")
        path = c.first / src["snapshot"]
        path.write_text(text)
        fact(c, "open", claim(statement=text, risk="low"), 0)
        report.update(sources=[src], verdict="confirmed", finding=text)
        literal = fact(c, "submit", report, 1)
        self.assertEqual(literal["status"], "pending")
        admit(c, "R1", review=True, request=2)
        confirmation = dict(review(literal), stances=["supports"], verdict="confirmed", reason="Сверено со стендом.")
        resolved = fact(c, "review", confirmation, 2)
        path.write_text("Работают две раздельные очереди, до оплаты и после неё.")
        c.run_cli(*self.memory, "check", resolved["ref"], fail=True)
        fact(c, "submit", report, 3, fail=True)
        src["quote"] = path.read_text()
        pending = fact(c, "submit", report, 3)
        self.assertEqual(pending["status"], "pending")
        c.run_cli(*self.memory, "check", pending["ref"], fail=True)
        correction = dict(review(pending), stances=["refutes"], reason="В цитате две очереди.")
        fact(c, "review", correction, 4, fail=True)
        disputed = fact(c, "review", dict(correction, decision="reject"), 4)
        self.assertEqual(disputed["status"], "disputed")
        self.put("plan", "--depends", disputed["ref"], fail=True)
