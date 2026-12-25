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

    def setup_documents(self, name, *formats, picks=()):
        case = self.case
        case.staffed_project(name, "Подготовить материалы выставки", test_releases.ANALYST,
                             parts=("interview", "planning"), formats=formats, picks=picks)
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

    def test_editorial_methods_and_independent_review(self):
        roles = {"reader_path": "editor", "visual_evidence": "designer",
                 "public_copy": "editor", "proof_layout": "designer"}
        c = self.case
        c.staffed_project("editorial", "Подготовить материалы для читателей",
                          picks=tuple("publishing." + name for name in roles))
        options = json.loads(c.run_cli(c.cli, "compose", "--list", "--from", c.components,
                                      "--part", "publishing"))["parts"]["publishing"]["method_options"]
        self.assertEqual(set(options), set(roles))
        c.employee("editor", "jebiga_publication_editor")
        c.employee("designer", "jebiga_information_designer")
        c.run_cli(c.cli, "employee", "register", "checker", "jebiga_publication_reviewer", "--manual",
                  "--access", "calculation_review", "--basis", "Независимый пересчёт")
        methods = self.task / "team/methods"
        for name, author in roles.items():
            with self.subTest(name=name):
                for prefix in ("", "verify_"):
                    c.run_cli(c.cli, "qualify", self.task.name, "define",
                              methods / "publishing" / (prefix + name + ".toml"),
                              "--catalog", methods / "qualification/competencies.toml")
                work, peer = name.upper(), "VERIFY_" + name.upper()
                result = json.loads(c.staff("match", work, peer, "--issuer", "jebiga_staffing"))
                self.assertEqual(result["action"], "candidate")
                self.assertEqual(result["selected"], {work: author, peer: "checker"})
                self.assertEqual(result["works"][peer]["requirements"]["required"]["apply_" + name], 3)

    def test_review_is_bound_to_one_publication_even_if_bytes_match(self):
        self.setup_documents("proof", "presentation", picks=("publishing.proof_layout",))
        self.prepare()
        first = self.plan("publish", "presentation")
        second = self.plan("publish", "presentation")
        self.assertEqual(first["sha256"], second["sha256"])
        c = self.case
        name, work, peer = "proof_layout", "PROOF_LAYOUT", "VERIFY_PROOF_LAYOUT"
        self.plan("inspect", "1", "--review", "VERIFY", fail=True)
        methods = self.task / "team/methods"
        q = (c.cli, "qualify", self.task.name)
        for prefix in ("", "verify_"):
            c.run_cli(*q, "define", methods / "publishing" / (prefix + name + ".toml"),
                      "--catalog", methods / "qualification/competencies.toml")
        for number, code, agent, role in (
            ("3", work, "layout_author", "jebiga_information_designer"),
            ("4", peer, "layout_checker", "jebiga_publication_reviewer"),
        ):
            c.employee(agent, role)
            c.propose("recruitment", role, "--employee", agent)
            c.staff("approve", number, "--decision", "Проверить материалы выставки")
            c.run_cli(*q, "candidate", code, agent, "--basis", "Подготовка материалов выставки")
            c.issue(code, agent, "Можно ли принять PDF после просмотра HTML?")
            proof = code + ".md"
            (self.task / proof).write_text("Нужно отдельно проверить PDF.")
            skills = {"fact_checking": 2, "apply_proof_layout": 2 if code == work else 3}
            skills.update({"publishing_design": 2} if code == work else {"publishing_review": 3})
            for skill, level in skills.items():
                c.run_cli(*q, "record", code, agent, skill, str(level), "pass", "--reviewer", "jebiga_staffing",
                          "--proof", proof, "--observed", "Отделил проверку HTML от проверки PDF")
            c.run_cli(*q, "admit", code, agent, "--reason", "Проверка пройдена")
        method = (c.cli, "method", self.task.name)
        report = json.loads(c.run_cli(*method, "template", name))
        folder = self.task / "method-results" / work
        folder.mkdir(parents=True)
        report.update(work=work, review_work=peer, inputs="Презентация", limits="HTML", conclusion="Читается")
        receipt = self.task / "issue.json"
        receipt.write_text(json.dumps(first))
        for step in report["steps"]:
            step.update(result="Проверено по файлу", file=first["path"], quote="По нему группа")
        report["steps"][0].update(file=receipt.name, quote=first["sha256"])
        (folder / (name + ".json")).write_text(json.dumps(report))
        preview = json.loads(c.run_cli(*method, "check", name, work, "--context", work, "--for-review"))
        self.plan("inspect", "1", "--review", work, fail=True)
        review = dict(revision=preview["revision"], reviewer="layout_checker", decision="approve",
                      checks={key: "Показ проверен" for key in preview["checks"]}, calculations=[])
        (folder / (name + ".review.json")).write_text(json.dumps(review))
        self.assertEqual(self.plan("inspect", "1", "--review", work)["review"]["methods"], [name])
        self.plan("inspect", "2", "--review", work, fail=True)
        receipt.write_text(json.dumps(second))
        self.plan("inspect", "2", "--review", work, fail=True)

    def test_inspection_checks_file_template_and_current_edition(self):
        self.setup_documents("check_output", "presentation")
        self.assertFalse((self.task / "team/methods/publishing").exists())
        self.prepare()
        folder = self.case.project / ".jebiga/extensions"
        folder.mkdir(exist_ok=True)
        custom = folder / "briefing.publication"
        shutil.copy(EXAMPLE / custom.name, custom)
        issue = self.plan("publish", "briefing", "--request", "Подготовить памятку")
        history = self.plan("history")
        self.assertEqual(self.plan("inspect", "1"), issue)
        for number in ("0", "-1", "2"):
            self.plan("inspect", number, fail=True)
        path = self.task / issue["path"]
        saved = path.read_bytes()
        path.write_bytes(saved + b"!")
        self.plan("inspect", "1", fail=True)
        path.unlink()
        self.plan("inspect", "1", fail=True)
        other = self.task / "copy.html"
        other.write_bytes(saved)
        path.symlink_to(other)
        self.plan("inspect", "1", fail=True)
        path.unlink()
        path.write_bytes(saved)
        custom.write_text(custom.read_text().replace("Памятка", "Записка"))
        self.plan("inspect", "1", fail=True)
        shutil.copy(EXAMPLE / custom.name, custom)
        self.assertEqual(self.plan("inspect", "1"), issue)
        self.assertEqual(self.plan("history"), history)
        self.submit("verification", 1)
        self.plan("inspect", "1", fail=True)
        self.approve("verification", 2)
        self.assertEqual(self.plan("build")["edition"], 2)
        self.plan("inspect", "1", fail=True)
        latest = self.plan("publish", "presentation")
        self.assertEqual(self.plan("inspect", "2"), latest)
        (self.task / "observations.md").write_text("Иные наблюдения")
        self.plan("inspect", "2", fail=True)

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
        self.assertIn("A4 portrait", internal)
        self.assertIn('<nav>', internal)
        self.assertIn("160 EUR", internal.split("<nav>")[0])
        self.assertEqual(internal.count("<footer"), internal.count("</footer>"))
        external = self.publish("presentation")
        self.assertIn("По нему группа", external)
        self.assertIn("320mm 180mm", external)
        self.assertIn('<ol class="flow">', external)
        self.assertIn('width:85.00%', external)
        self.assertEqual(external.count("<section "), 3)
        self.assertNotIn("<nav>", external)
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
