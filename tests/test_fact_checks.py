import json
from pathlib import Path
import sqlite3
import sys
import tempfile
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "components/interview/tools"))
import fact_checks
import interview
from test_interview import answer, ask, domain, draft, feedback, question, wrap


def source(**fields):
    return dict(dict(title="Отчёт по выдаче", locator="с. 4", checked="2025-01-02",
                     link="https://example.org/report", evidence="Отдельная очередь после оплаты"), **fields)


def report(verdict, **fields):
    return dict(op="expert", id="D1", revision=1, fact_ref=f"JEBIGA-001:fact.{verdict}@1", **fields)


class TestFactChecks(unittest.TestCase):
    def setUp(self):
        self.db = sqlite3.connect(":memory:")
        self.addCleanup(self.db.close)
        self.state = interview.run(self.db)
        grant = patch.object(interview, "expert_admission", return_value=dict(
            role="jebiga_business_analyst", agent="ann", revision=1, admission=11))
        self.addCleanup(grant.stop)
        grant.start()
        lookup = patch.object(interview, "project_command", side_effect=self.lookup)
        lookup.start()
        self.addCleanup(lookup.stop)
        self.record(question("Q", areas=list(self.state["missing"])), answer("Q", "Очередь одна"))

    def lookup(self, task, action, op, verdict):
        self.assertEqual((action, op), ("fact", "get"))
        confirmed = verdict == "confirmed"
        resolved = verdict in ("confirmed", "refuted")
        src = source(evidence="Все посетители ждут в общей очереди.") if confirmed else source()
        return json.dumps(dict(ref=report(verdict)["fact_ref"], current=resolved,
                               status="resolved" if resolved else verdict,
                               author=dict(work="CHECK_FACTS", agent="ann", grant=11),
                               claim=dict(statement="Очередь одна", decision="D1.1", method="counterevidence", scope="Утро"),
                               report=dict(verdict=verdict, confidence="high", grounds="Журнал", limits="Одна смена",
                                           finding="Очередь одна." if confirmed else "Есть отдельная очередь.",
                                           effect="Можно измерять время для одной очереди." if confirmed else "Сравнить очереди.",
                                           sources=[dict(src, quote=src["evidence"], snapshot="evidence/report.md",
                                                         sha256="abc", reason="Наблюдение", valid_until="2099-12-31")])))

    def record(self, *changes, **data):
        if changes:
            data["changes"] = list(changes)
        data.update(version=self.state["version"], method=self.state["method"])
        self.state = interview.run(self.db, data)

    def plan(self):
        return dict(op="staffing", id="D1", route="existing", search="Состав проекта",
                    reason="Опыт проверки отчётов", agent="ann", skill="fact_checking",
                    estimate="Два часа", when="После сверки отчётов")

    def check(self):
        self.record(dict(domain("Q", sufficient=False), statement="Очередь одна"), self.plan())

    def test_interview_does_not_prove_external_facts(self):
        for bad in (dict(domain("Q"), kind="claim"), dict(domain("Q"), kind="assumption"),
                    dict(domain("Q"), kind=""), dict(domain("Q"), kind="fact")):
            with self.assertRaises(ValueError):
                self.record(bad)
        self.record(dict(domain("Q"), kind="assumption", limits="Не использовать для расчёта."))
        self.record(draft=draft())
        text = self.state["draft"]["text"]
        self.assertIn("Предположение", text)
        self.assertIn("Не использовать для расчёта.", text)
        self.assertNotIn("Подтверждено заказчиком", text)

    def test_research_requires_estimate_and_checkpoint(self):
        self.record(dict(domain("Q", sufficient=False), statement="Очередь одна"))
        for missing in ("estimate", "when"):
            plan = self.plan()
            del plan[missing]
            with self.assertRaisesRegex(ValueError, missing):
                self.record(plan)
        self.assertEqual(self.state["domain_blockers"], {"D1": "staffing"})

    def test_confirmation_needs_evidence_and_explanation(self):
        self.check()
        finding = report("confirmed")
        with self.assertRaisesRegex(ValueError, "fact_ref"):
            self.record(dict(finding, finding="Очередь одна.", verdict="confirmed", no_gaps="Проверено",
                             sources=[source(link="https://archive.invalid/report", evidence="Работают две очереди.")]))
        with self.assertRaisesRegex(ValueError, "no_gaps"):
            self.record(finding)
        self.record(dict(finding, no_gaps="Учтены все посетители за период наблюдения."))
        self.record(draft=draft(details="Измеряем одну очередь. [[D1]]"))
        text = self.state["draft"]["text"]
        self.assertIn("Подтверждено", text)
        self.assertIn("Можно измерять время для одной очереди.", text)
        self.assertIn("с. 4", text)
        self.assertIn("team/methods/interview/fact_checking.md", text)

    def test_source_validation_before_accepting_report(self):
        self.check()
        for item in ("Журнал", source(link="javascript:alert(1)"), source(link="https://user:pw@example.org"),
                     source(link="../other"), source(checked="9999-12-31"), source(checked="вчера"),
                     source(locator=" "), source(evidence=""), source(link="https://")):
            with self.subTest(item=item), self.assertRaises(ValueError):
                fact_checks.source(item, None)
        self.assertNotIn("research", interview.run(self.db))
        with self.assertRaises(ValueError):
            self.record(report("refuted"))
        self.assertFalse(self.state["ready_for_draft"])

    def test_conflict_reopens_dependent_decisions_and_requires_research(self):
        self.check()
        self.record(question("scope", "Q"), answer("scope", "Измерять одну очередь"), domain("scope", key="D2"),
                    question("other"), answer("other", "Утро"), domain("other", key="D3"))
        self.record(question("clarify", "Q"), report("conflict", questions=["clarify"], followup="clarify"))
        self.assertEqual(self.state["nodes"]["scope"]["status"], "open")
        self.assertEqual(self.state["nodes"]["other"]["status"], "closed")
        self.assertEqual(self.state["domain_blockers"], {"D1": "research", "D2": "stale"})
        for op in (answer("clarify", "Заказчик согласен"), dict(op="defer", id="clarify", reason="Потом", when="Завтра")):
            with self.assertRaises(ValueError):
                self.record(op)
        self.record(ask("clarify"))
        self.record(answer("clarify", "Сравнить обе очереди"), wrap("W"))
        self.record(feedback("W", "Нет", False), answer("scope", "Обе очереди"), domain("scope", "clarify", key="D2"))
        self.assertFalse(self.state["ready_for_draft"])
        self.record(report("inconclusive"))
        self.assertFalse(self.state["ready_for_draft"])
        self.record(question("final", "Q"), report("refuted", questions=["final"], followup="final"))
        self.assertFalse(self.state["ready_for_draft"])
        self.assertEqual(self.state["nodes"]["clarify"]["status"], "closed")
        self.assertEqual(self.state["nodes"]["scope"]["status"], "open")
        self.record(ask("final"))
        self.record(answer("final", "Да, сравнить обе очереди"), wrap("W2"))
        self.record(feedback("W2", "Нет", False), answer("scope", "Обе очереди"),
                    domain("scope", "clarify", "final", key="D2"))
        self.assertTrue(self.state["ready_for_draft"])
        with self.assertRaises(ValueError):
            self.record(draft=draft(details="Вывод [[unknown]]"))
        self.record(draft=draft(details="Сравнить очереди. [[D1]]"))
        text = self.state["draft"]["text"]
        self.assertIn("Сравнить очереди. [Отчёт по выдаче](<https://example.org/report>)", text)
        self.assertIn("После уточнения", text)
        self.assertIn("Сравнить обе очереди", text)
        self.assertIn("Да, сравнить обе очереди", text)
        self.assertIn("Предыдущая проверка", text)
        self.assertIn("Проверено 2025-01-02", text)

    def test_local_sources_are_versioned_and_cannot_escape_task(self):
        with tempfile.TemporaryDirectory() as folder:
            task = Path(folder)
            evidence = task / "evidence"
            evidence.mkdir()
            file = evidence / "report.txt"
            file.write_text("Данные первой проверки")
            link = source(link="evidence/report.txt")
            saved = fact_checks.source(link, task)
            graph = {"research": [{"sources": [saved]}]}
            self.assertFalse(fact_checks.changed_files(graph, task))
            file.write_text("Другие данные")
            self.assertEqual(fact_checks.changed_files(graph, task), [link["link"]])
            graph["research"].append({"sources": [fact_checks.source(link, task)]})
            with self.assertRaises(ValueError):
                fact_checks.attachments(graph)
            (evidence / "copy").symlink_to(file)
            for path in ("evidence/copy", "evidence/../report.txt", "evidence/none", "interview.sqlite"):
                with self.assertRaises(ValueError):
                    fact_checks.source(source(link=path), task)

    def test_localized_source_labels(self):
        self.record(domain("Q"))
        doc = draft(labels=dict(heading="Sources", intent="Décision", methods="Méthodes"))
        text = interview.problem_document(doc, 1, self.state, True)
        self.assertIn("## Sources", text)
        self.assertNotIn("Основания решений", text)
