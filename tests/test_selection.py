"""Подбор из установленного каталога и назначение независимого проверяющего."""

import json
import unittest

import test_releases


SERVICE = "jebiga_staffing"
FINANCE = "jebiga_financial_analyst"


class TestSelection(unittest.TestCase):
    def setUp(self):
        self.case = c = test_releases.TestReleases()
        self.addCleanup(c.doCleanups)
        c.setUp()
        self.catalog = c.first / "team/methods/qualification/competencies.toml"

    def cli(self, *args, **kwargs):
        return self.case.run_cli(self.case.cli, *args, **kwargs)

    def profile(self, path):
        self.cli("qualify", "JEBIGA-001", "define", path, "--catalog", self.catalog)

    def finance(self):
        self.case.staffed_project("costs", "Сравнить способы печати", parts=("finance",))
        for name in ("cost", "review"):
            self.profile(self.case.first / "team/methods/finance" / (name + ".toml"))

    def match(self, *args, works=("COST", "CHECK"), fail=False, issuer=SERVICE):
        raw = self.case.staff("match", *works, "--issuer", issuer, *args, fail=fail)
        return raw if fail else json.loads(raw)

    def people(self):
        self.case.employee("author", FINANCE)
        self.cli("employee", "register", "checker", FINANCE, "--manual", "--access", "calculation_review",
                 "--basis", "Независимая сверка")

    def automatic(self):
        self.case.staff("policy", "recruitment", "automatic", "--decision", "Подбор на стенде")

    def test_single_ticket_is_pm_work_and_requires_a_trial(self):
        c = self.case
        c.staffed_project("tickets", "Разобрать карточку", parts=("recruiting",))
        c.employee("pm", "jebiga_project_manager")
        c.propose("recruitment", "jebiga_project_manager", "--employee", "pm")
        c.staff("approve", "1", "--decision", "Ведёт проект")
        profile = c.home / "ticket.toml"
        profile.write_text('task="PORTAL"\ndecision="R1"\nresult="Декомпозиция с источниками"\n'
                           '[required]\nfact_checking=1\ndelivery=1\nwork_tracking=2\n')
        self.profile(profile)
        report = self.match(works=("PORTAL",))
        self.assertEqual(report["selected"], {"PORTAL": "pm"})
        self.assertFalse(report["development"])
        self.match("--apply", report["revision"], works=("PORTAL",))
        self.assertEqual(self.match(works=("PORTAL",))["action"], "trial")
        self.cli("brief", "JEBIGA-001", "--work", "PORTAL", fail=True)

    def test_vacancy_single_candidate_and_stale_approval(self):
        self.finance()
        self.assertIn("кадровая служба", self.match(issuer="jebiga_project_manager", fail=True))
        self.assertIn("CHECK", self.match(works=("COST",), fail=True))
        empty = self.match()
        self.assertEqual(empty["action"], "blocked")
        self.assertIn(FINANCE, empty["works"]["COST"]["roles"])
        self.cli("employee", "register", "only", FINANCE, "--manual", "--access", "calculation_review",
                 "--basis", "Единственный сотрудник")
        self.assertIn("независимые", str(self.match()["reasons"]))
        self.case.employee("writer", FINANCE)
        preview = self.match()
        self.assertEqual(preview["selected"], {"COST": "writer", "CHECK": "only"})
        self.assertEqual(preview["works"]["COST"]["requirements"]["required"]["estimate_review"], 1)
        self.assertEqual(preview, self.match())
        self.match("--apply", preview["revision"])
        self.assertIn("изменились", self.match("--apply", preview["revision"], fail=True))
        offer = self.match()
        self.assertEqual(offer["action"], "recruitment")
        first, = self.match("--apply", offer["revision"])["requests"]
        self.assertEqual(first["status"], "pending")
        self.assertEqual(self.match()["action"], "pending")
        self.case.staff("approve", str(first["number"]), "--decision", "Первый сотрудник")
        second, = self.match("--apply", self.match()["revision"])["requests"]
        self.assertNotEqual(first["employee"], second["employee"])
        self.case.staff("approve", str(second["number"]), "--decision", "Второй сотрудник")
        self.assertEqual(self.match()["action"], "trial")
        self.cli("brief", "JEBIGA-001", "--work", "COST", fail=True)

    def test_finance_requires_evidence_and_named_independent_reviewer(self):
        self.finance()
        self.people()
        self.automatic()
        for action in ("candidate", "recruitment"):
            report = self.match()
            self.assertEqual(report["action"], action)
            self.match("--apply", report["revision"])
        self.assertEqual(self.match()["action"], "trial")
        q = ("qualify", "JEBIGA-001")
        for work, agent, level in (("COST", "author", "1"), ("CHECK", "checker", "3")):
            self.cli(*q, "admit", work, agent, "--reason", "Без подтверждения", fail=True)
            self.case.issue(work, agent)
            file = work + ".md"
            (self.case.first / file).write_text("Результаты проверки на двух наборах данных")
            for skill, minimum in (("cost_model", "2"), ("estimate_review", level)):
                self.cli(*q, "record", work, agent, skill, minimum, "pass", "--reviewer", SERVICE,
                         "--proof", file, "--observed", "Проверил обе границы")
            self.cli(*q, "admit", work, agent, "--reason", "Протокол принят")
        self.assertEqual(self.match()["action"], "admitted")
        self.cli(*q, "candidate", "COST", "checker", "--basis", "Ручное назначение")
        report = json.loads(self.cli(*q, "compare", "COST"))
        self.assertIn("review_work", next(p for p in report["candidates"] if p["agent"] == "checker")["gaps"])
        (self.case.first / "model.md").write_text("Сумма 130 единиц.")
        finish = (*q, "finish", "COST", "--proof", "model.md", "--reason", "Итог сверки")
        draft = json.loads(self.cli(*finish, "--for-review"))
        self.cli("employee", "register", "outsider", FINANCE, "--manual", "--access", "calculation_review",
                 "--basis", "Проверка другого проекта")
        review = self.case.home / "review.json"
        for reviewer in ("outsider", "checker"):
            review.write_text(json.dumps(dict(draft, reviewer=reviewer, decision="confirm", evidence="Пересчёт")))
            self.cli(*finish, "--review", review, fail=reviewer == "outsider")
        receipt = self.case.first / "receipt.json"
        complete = (*q, "finish", "CHECK", "--review-of", "COST", "--proof", receipt.name,
                    "--reason", "Передан протокол независимой проверки")
        receipt.write_text(json.dumps(dict(json.loads(review.read_text()), evidence="Другой результат")))
        self.assertIn("отличается", self.cli(*complete, fail=True))
        receipt.write_bytes(review.read_bytes())
        self.cli(*complete)
        self.assertTrue(all(s["status"] == "finished" for s in json.loads(self.cli(*q, "status"))))
        revised = self.case.home / "recheck.toml"
        template = self.case.first / "team/methods/finance/review.toml"
        revised.write_text(template.read_text().replace("сравнение затрат", "уточнённые оценки затрат"))
        self.profile(revised)
        status = {s["work"]: s for s in json.loads(self.cli(*q, "status"))}
        self.assertEqual(status["COST"]["status"], "blocked")
        self.assertIn("CHECK", status["COST"]["reason"])
        self.assertEqual(status["CHECK"]["status"], "blocked")

    def test_joint_budget_and_revised_candidate(self):
        self.finance()
        self.cli("budget", "set", "--limit", "credits=100", "--decision", "Учебный бюджет")
        self.case.employee("first", FINANCE)
        self.cli("employee", "register", "second", FINANCE, "--manual", "--access", "calculation_review",
                 "--basis", "Сверка")
        self.match("--apply", self.match()["revision"])
        self.assertEqual(self.match()["action"], "estimate")
        plan = self.case.home / "estimate.toml"
        for work, person in (("COST", "first"), ("CHECK", "second")):
            plan.write_text('basis="Тариф"\nconfidence="Предварительно"\nrisks="Повтор"\n'
                            '[[items]]\nname="Чтение"\nunit="credits"\nper="час"\n'
                            'rate="30"\nlow="1"\nhigh="2"\n')
            self.cli("budget", "estimate", "JEBIGA-001", work, person, plan)
        self.assertEqual(self.match()["action"], "blocked")
        self.assertIn("остаток", str(self.match()["reasons"]))
        self.cli("employee", "revise", "first", "--manual", "--basis", "Новое окно работы")
        self.assertEqual(self.match()["action"], "candidate")

    def test_local_role_change_of_goal_and_policy(self):
        c = self.case
        self.cli_install()
        folder = c.project / ".jebiga/extensions"
        (folder / "jebiga_guide.agent").write_text(
            'name="jebiga_guide"\ndescription="Ведущий экскурсии"\ndeveloper_instructions="Покажите макет."\n'
            '[capabilities]\ndiscovery=2\n')
        (folder / "inspection.expertise").write_text(
            'name="inspection"\ndescription="Сверка сведений"\ndevelops=["fact_checking"]\n'
            '[instructions]\njebiga_guide="Укажите источник и проверьте даты."')
        self.cli("compose", "show", "--from", c.components, "--part", "recruiting", "--service", SERVICE,
                 "--entry", "jebiga_project_manager", "--goal", "Представить космолёт")
        self.cli("new", "--team", "show")
        c.employee("guide", "jebiga_guide")
        file = c.home / "request.toml"
        for key, action in (("discovery", "candidate"), ("project_audit", "blocked")):
            file.write_text(f'task="SHOW"\ndecision="Представить космолёт"\nresult="Проверить {key}"\n'
                            f'[required]\n{key}=2\n')
            self.profile(file)
            self.assertEqual(self.match(works=("SHOW",))["action"], action)
            if action == "candidate":
                c.staff("policy", "recruitment", "fixed", "--decision", "Без расширения")
                self.assertEqual(self.match(works=("SHOW",))["action"], "blocked")
                c.staff("policy", "recruitment", "approval", "--decision", "Только после подтверждения")
        file.write_text('task="VERIFY"\ndecision="Проверить экспозицию"\nresult="Сверить даты"\n'
                        '[required]\nfact_checking=2\n')
        self.profile(file)
        report = self.match(works=("VERIFY",))
        self.assertEqual(report["action"], "blocked")
        self.assertEqual(report["works"]["VERIFY"]["excluded"]["guide"]["training"],
                         {"inspection": ["fact_checking"]})

    def test_market_study_needs_independent_measurement(self):
        c = self.case
        c.staffed_project("exhibit", "Проверить спрос на выставку", parts=("marketing",))
        for name in ("market", "demand"):
            self.profile(c.first / "team/methods/marketing" / (name + ".toml"))
        c.employee("researcher", "jebiga_marketing")
        c.employee("finance", FINANCE)
        works = ("MARKET", "DEMAND")
        self.assertEqual(self.match(works=works)["action"], "blocked")
        self.cli("employee", "register", "analyst", "jebiga_product_analyst", "--manual",
                 "--access", "calculation_review", "--basis", "Проверка исходных событий")
        report = self.match(works=works)
        self.assertEqual(report["selected"], {"MARKET": "researcher", "DEMAND": "analyst"})
        self.assertEqual(report["works"]["DEMAND"]["requirements"]["required"]["fact_checking"], 2)
        self.assertEqual(report["action"], "candidate")
        self.assertFalse((c.first / "staffing.json").exists())

    def cli_install(self):
        c = self.case
        c.run_cli(test_releases.ROOT / "install.py", "--core", "--module", c.module, ".")
        self.cli("install-roles", c.package)
