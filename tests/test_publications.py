"""Сборка документов из установленного пакета без доступа к модели и сети."""

import json
import shutil
import unittest

import test_releases

EXAMPLE = test_releases.ROOT / "examples/plan"


class TestPublications(unittest.TestCase):
    def setUp(self):
        self.case = case = test_releases.TestReleases()
        self.addCleanup(case.doCleanups)
        case.setUp()
        self.task = case.first

    def setup_documents(self, name, *formats):
        case = self.case
        case.staffed_project(name, "Подготовить материалы выставки", test_releases.ANALYST,
                             parts=("interview", "planning"), formats=formats)
        case.admit_analyst()
        case.prepare_problem()
        shutil.copy(EXAMPLE / "observations.md", self.task)
        self.plan("outline", EXAMPLE / "outline.json", "--base", "0", fail=True)
        case.record_interview(approval="Согласовано", draft_version=1)
        self.plan("outline", EXAMPLE / "outline.json", "--base", "0")
        self.assertEqual(set(self.plan("formats")), set(formats))

        case.propose("recruitment", "jebiga_qa", "--employee", "observer")
        case.staff("approve", "2", "--decision", "Назначить наблюдателя")
        q = (case.cli, "qualify", self.task.name)
        catalog = self.task / "team/methods/qualification/competencies.toml"
        case.run_cli(*q, "define", EXAMPLE / "verification.toml", "--catalog", catalog)
        case.run_cli(*q, "candidate", "VERIFY", "observer", "--basis", "Контрольное наблюдение")
        case.issue("VERIFY", "observer")
        for skill in ("estimate_review", "fact_checking"):
            case.run_cli(
                *q,
                "record",
                "VERIFY",
                "observer",
                skill,
                "1",
                "pass",
                "--reviewer",
                "jebiga_staffing",
                "--observed",
                "Сверил единицы и источник",
                "--proof",
                "check.md",
            )
        case.run_cli(*q, "admit", "VERIFY", "observer", "--reason", "Расчёт воспроизведён")

    def plan(self, *args, fail=False):
        result = self.case.run_cli(self.case.cli, "plan", self.task.name, *args, fail=fail)
        if not fail:
            return json.loads(result)

    def submit(self, key, base=0, **kwargs):
        return self.plan("submit", key, EXAMPLE / (key + ".json"), "--base", str(base), **kwargs)

    def approve(self, key, version=1, share=True):
        self.plan(
            "review",
            key,
            str(version),
            "approve",
            "--statement",
            "Согласовано",
            *(["--share"] if share else []),
        )

    def prepare(self, private=None):
        for key in ("research", "design", "verification"):
            self.submit(key)
            self.approve(key, share=key != private)
        return self.plan("build")

    def publish(self, name, *args):
        return (self.task / self.plan("publish", name, *args)["path"]).read_text()

    def test_memory_links_invalidate_only_dependent_chapters(self):
        self.setup_documents("memory_links", "business_plan")
        put = (self.case.cli, "memory", "project", "put", "criterion", "--kind", "decision",
               "--author", "owner", "--source", "R1")
        self.case.run_cli(*put, stdin="Время ожидания")
        self.submit("research")
        self.approve("research")
        design = self.task / "design.json"
        design.write_text(json.dumps(dict(json.loads((EXAMPLE / "design.json").read_text()),
                                          basis_refs=["project:criterion@1"])))
        self.plan("submit", "design", design, "--base", "0")
        self.approve("design")
        self.submit("verification")
        self.approve("verification")
        self.plan("build")
        self.case.run_cli(*put, "--base", "1", stdin="Длина очереди")
        chapters = self.plan("status")["chapters"]
        self.assertEqual(chapters["research"]["status"], "approved")
        self.assertEqual(chapters["design"]["status"], "stale")
        self.assertEqual(chapters["verification"]["status"], "stale")
        self.plan("preview", "design", fail=True)
        self.plan("build", fail=True)
        self.plan("publish", "business_plan", fail=True)
        outline = self.task / "outline.json"
        outline.write_text(json.dumps(dict(json.loads((EXAMPLE / "outline.json").read_text()),
                                           basis_refs=["project:criterion@2"])))
        self.plan("outline", outline, "--base", "1")
        self.assertEqual(self.plan("status")["chapters"]["research"]["status"], "stale")
        self.case.run_cli(*put, "--base", "2", stdin="Скорость входа")
        self.assertFalse(self.plan("status")["basis_current"])
        self.submit("research", 1, fail=True)

    def test_consent_sources_and_editions(self):
        self.setup_documents("consent_sources_and_editions", "business_plan", "presentation")
        self.submit("design", fail=True)
        self.submit("research")
        self.submit("research", fail=True)
        preview = self.plan("preview", "research")
        self.assertIn("Учебный журнал", (self.task / preview["path"]).read_text())
        self.plan("review", "research", "1", "revise", "--statement", "Проверить расчёт")
        self.plan("review", "research", "1", "approve", "--statement", "Поздно", fail=True)
        self.plan("build", fail=True)
        self.submit("research", 1)
        self.approve("research", 2)
        for key in ("design", "verification"):
            self.submit(key)
            self.approve(key)
        self.assertEqual(self.plan("build")["totals"], {"EUR": "160"})
        self.assertEqual(self.plan("build")["edition"], 1)
        self.plan("handoff", fail=True)
        doc = json.loads((self.task / "business-plan.json").read_text())
        self.assertEqual(doc["chapters"][0]["author"], "analyst_a")
        self.assertEqual(doc["chapters"][2]["author"], "observer")
        self.assertEqual(doc["outline"]["problem"]["path"], "problem-v1.md")
        self.assertEqual(doc["tasks"][1]["depends"], ["ROUTE"])
        self.submit("research", 2)
        self.approve("research", 3)
        status = self.plan("status")["chapters"]
        self.assertEqual(status["design"]["status"], "stale")
        self.assertEqual(status["verification"]["status"], "stale")
        self.plan("publish", "business_plan", fail=True)
        self.plan("build", fail=True)
        for key in ("design", "verification"):
            self.submit(key, 1)
            self.approve(key, 2)
        self.assertEqual(self.plan("build")["edition"], 2)
        self.assertEqual(json.loads((self.task / "editions/plan-v1.json").read_text()), doc)
        (self.task / "observations.md").write_text("Новые данные")
        self.plan("build", fail=True)
        self.plan("publish", "presentation", fail=True)

    def test_request_and_disclosure(self):
        self.setup_documents("request_and_disclosure", "business_plan", "presentation", "financial_model", "investment_memo")
        self.prepare(private="research")
        internal = self.publish("business_plan")
        self.assertIn("Группа ждёт у входа.", internal)
        self.assertIn("observations.md", internal)
        external = self.publish("presentation")
        self.assertIn("По нему группа", external)
        for hidden in (
            "Сколько времени занимает вход",
            "Группа ждёт",
            "observations.md",
            "EUR",
            "analyst_a",
            "Учебный журнал",
            "Как сократить очередь",
        ):
            self.assertNotIn(hidden, external)
        self.plan("publish", "financial_model", fail=True)
        self.plan("publish", "investment_memo", "--request", "Нужен меморандум", fail=True)
        self.plan("publish", "financial_model", "--request", "Проверить", "--format", "csv", fail=True)
        model = self.publish("financial_model", "--request", "Показать денежный поток")
        for output in (model, internal):
            self.assertNotIn("<table", output)
            self.assertIn("88,9 %", output)
            self.assertIn('class="negative"', output)
            self.assertIn('class="positive"', output)
            self.assertIn("Второй месяц", output)
            self.assertIn("20 EUR", output)
            self.assertIn("Спрос пока не проверяли", output)
            self.assertIn("75 % сметы", output)
        self.assertNotIn("Накопленный остаток", external)
        self.assertNotIn("Спрос пока не проверяли", external)
        folder = self.case.project / ".jebiga/extensions"
        folder.mkdir(exist_ok=True)
        custom = folder / "briefing.publication"
        shutil.copy(EXAMPLE / custom.name, custom)
        self.assertIn("briefing", self.plan("formats"))
        self.assertIn("Памятка", self.publish("briefing", "--request", "Нужна памятка"))
        self.assertEqual(len(self.plan("history")["publications"]), 4)
        spec = json.loads((EXAMPLE / "outline.json").read_text())
        spec["public_title"] = "Новый заголовок"
        changed = self.task / "new-title.json"
        changed.write_text(json.dumps(spec))
        self.plan("outline", changed, "--base", "1")
        chapters = self.plan("status")["chapters"]
        self.assertEqual(chapters["research"]["status"], "approved")
        self.assertEqual(chapters["design"]["status"], "stale")
        self.plan("publish", "presentation", fail=True)
        custom.write_text(custom.read_text().replace("chapter:design", "budget"))
        self.plan("formats", fail=True)

    def test_supplementary_documents(self):
        self.setup_documents("supplementary_documents", "technical_slides", "offer", "investment_memo")
        self.prepare()
        self.assertIn(
            "Техническая презентация", self.publish("technical_slides", "--request", "Нужны слайды")
        )
        spec = json.loads((EXAMPLE / "outline.json").read_text())
        parts = {
            "market": "Рынок",
            "investment": "Потребность в средствах",
            "risks": "Риски",
            "offer": "Предложение",
        }
        for key, title in parts.items():
            spec["chapters"].append(dict(id=key, title=title, work="DISCOVERY", depends=["research"]))
        path = self.task / "added.json"
        path.write_text(json.dumps(spec))
        self.plan("outline", path, "--base", "1")
        for key, title in parts.items():
            path.write_text(
                json.dumps(
                    dict(
                        body="Текст · " + title,
                        sources=[dict(title="Журнал", ref="observations.md", locator="1")],
                    )
                )
            )
            self.plan("submit", key, path, "--base", "0")
            self.approve(key, share=False)
        self.assertEqual(self.plan("build")["edition"], 2)
        memo = self.publish("investment_memo", "--request", "Нужен меморандум")
        self.assertIn("Текст · Риски", memo)
        self.assertNotIn("Текст · Предложение", memo)
        offer = self.publish("offer", "--request", "Для обсуждения условий")
        self.assertIn("Текст · Предложение", offer)
        self.assertNotIn("Текст · Риски", offer)

    def test_limits_and_cycles(self):
        self.setup_documents("limits_and_cycles", "business_plan")
        spec = json.loads((EXAMPLE / "outline.json").read_text())
        spec["chapters"][0]["depends"] = ["verification"]
        path = self.task / "revised.json"
        path.write_text(json.dumps(spec))
        self.plan("outline", path, "--base", "1", fail=True)
        self.prepare()
        self.plan("preview", "verification")
        spec["chapters"][0]["depends"] = []
        spec["limits"]["EUR"] = "159.99"
        path.write_text(json.dumps(spec))
        self.plan("outline", path, "--base", "1")
        self.plan("build", fail=True)
        self.plan("publish", "business_plan", fail=True)
        spec["limits"]["EUR"] = "180"
        spec["chapters"][0]["work"] = "UNKNOWN"
        path.write_text(json.dumps(spec))
        self.plan("outline", path, "--base", "2")
        self.submit("research", 1, fail=True)
