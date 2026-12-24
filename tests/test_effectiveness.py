"""От выбора способа отбора до первой приёмки в установленной команде."""

import json
import unittest

import test_releases


HR = "jebiga_staffing"


class Effectiveness(unittest.TestCase):
    def setUp(self):
        self.case = c = test_releases.TestReleases()
        self.addCleanup(c.doCleanups)
        c.setUp()
        c.staffed_project("review", "Проверить каталог выставки", parts=("recruiting",))
        self.folder = c.first
        self.cli("employee", "register", "peer", "jebiga_product_analyst", "--manual",
                 "--access", "calculation_review", "--basis", "Независимая приёмка")
        self.prepare()

    def prepare(self):
        self.staff("policy", "recruitment", "automatic", "--decision", "Учебный подбор")
        self.staff("propose", "recruitment", "jebiga_qa", "--employee", "observer", "--stage", "Проверка",
                   "--reason", "Нужна сверка", "--goal", "Выявить расхождения")

    def cli(self, *args, **kwargs):
        return self.case.run_cli(self.case.cli, *args, **kwargs)

    def staff(self, *args, **kwargs):
        return self.cli("staff", self.folder.name, *args, **kwargs)

    def q(self, *args, **kwargs):
        return self.cli("qualify", self.folder.name, *args, **kwargs)

    def report(self, *extra):
        return json.loads(self.staff("effectiveness", "--issuer", HR, *extra))

    def define(self, work, level=1):
        path = self.folder / (work + ".toml")
        path.write_text(f'task="{work}"\ndecision="Проверить сведения"\nresult="Ошибки каталога"\n'
                        f'[required]\nfact_checking={level}\n')
        self.q("define", path, "--catalog", self.folder / "team/methods/qualification/competencies.toml")

    def setup_case(self, work):
        self.define(work)
        self.q("candidate", work, "observer", "--basis", "Отбор")
        facts = {}
        source = work + "-facts.md"
        for key, value, status in (("profile_ready", "Профиль готов.", "confirmed"),
                                   ("candidate_available", "Исполнитель доступен.", "confirmed"),
                                   ("case_exposed", "Пример оставался закрытым.", "absent")):
            facts[key] = dict(status=status, quote=value, source=source)
        (self.folder / source).write_text(" ".join(row["quote"] for row in facts.values()))
        plan = self.folder / (work + "-plan.json")
        plan.write_text(json.dumps({work: dict(facts=facts, choice=["work_sample"], reason="Проверка по образцу")}))
        case = work + "-case.md"
        (self.folder / case).write_text("Проверьте запись по образцу.")
        return ("issue", work, "observer", "--case", case, "--issuer", HR), plan

    def trial(self, work, cohort="print", passed=True):
        command, plan = self.setup_case(work)
        self.staff(*command, "--plan", plan, "--cohort", cohort)
        answer = work + "-trial.md"
        (self.folder / answer).write_text("Протокол испытания кандидата.")
        self.q("record", work, "observer", "fact_checking", "1", "pass" if passed else "fail",
               "--reviewer", HR, "--proof", answer, "--observed", "Сверка с эталоном")
        if passed:
            return str(json.loads(self.q("admit", work, "observer", "--reason", "Проверка завершена"))["id"])

    def outcome(self, work, grant, verdict, *, reviewer="peer", quote="Проверено.", fail=False):
        note = work + "-receipt.md"
        (self.folder / note).write_text("Проверено. " + verdict)
        result = work + "-output.md"
        (self.folder / result).write_text("Сведения о расхождениях в каталоге.")
        extra = () if verdict == "accepted" else ("--result", result, "--cause", "skill")
        return self.staff("outcome", work, verdict, "--admission", grant, "--reviewer", reviewer,
                          "--issuer", HR, "--proof", note, "--quote", quote, *extra, fail=fail)

    def test_close_without_budget_requires_finish_and_current_receipt(self):
        grant = self.trial("A")
        close = ("result", self.folder.name)
        self.assertIn("qualify finish", self.cli(*close, stdin="Итог", fail=True))
        (self.folder / "A-output.md").write_text("Сведения о расхождениях в каталоге.")
        self.q("finish", "A", "--proof", "A-output.md", "--reason", "Работа выполнена")
        self.assertIn("staff outcome", self.cli(*close, stdin="Итог", fail=True))
        self.assertFalse((self.folder / "result.md").exists())
        self.outcome("A", grant, "accepted")
        note = self.folder / "A-receipt.md"
        original = note.read_text()
        note.write_text("Подмена.")
        self.assertIn("staff outcome", self.cli(*close, stdin="Итог", fail=True))
        note.write_text(original)
        self.cli(*close, stdin="Итог")

    def test_permission_revision_keeps_test_and_requires_first_acceptance(self):
        first = self.trial("A")
        self.cli("memory", self.folder.name, "put", "scope", "--kind", "authorization",
                 "--source", "R", "--author", "owner", stdin="Разрешить проверку каталога.")
        path = self.folder / "A.toml"
        path.write_text('basis_refs=["JEBIGA-001:scope@1"]\n' + path.read_text())
        self.q("define", path, "--catalog", self.folder / "team/methods/qualification/competencies.toml")
        self.q("candidate", "A", "observer", "--basis", "Проверка")
        match = json.loads(self.staff("match", "A", "--issuer", HR))
        self.assertEqual((match["action"], match["trials"]), ("compare", []))
        grant = json.loads(self.q("admit", "A", "observer", "--reason", "Подтверждено"))
        self.assertNotEqual(first, str(grant["id"]))
        self.assertEqual(self.report()["observations"][0]["status"], "pending")
        (self.folder / "A-output.md").write_text("Сведения о расхождениях в каталоге.")
        self.q("finish", "A", "--proof", "A-output.md", "--reason", "Результат принят")
        self.assertIn("staff outcome", self.cli("result", self.folder.name, stdin="Итог", fail=True))
        self.outcome("A", str(grant["id"]), "accepted")
        self.assertEqual([r["status"] for r in self.report()["observations"]], ["accepted"])
        self.cli("memory", self.folder.name, "put", "scope", "--kind", "authorization", "--base", "1",
                 "--source", "R", "--author", "owner", stdin="Продлить разрешение на проверку каталога.")
        path.write_text(path.read_text().replace("scope@1", "scope@2"))
        self.q("define", path, "--catalog", self.folder / "team/methods/qualification/competencies.toml")
        self.q("candidate", "A", "observer", "--basis", "Новое поручение")
        renewed = json.loads(self.q("admit", "A", "observer", "--reason", "Новый допуск"))
        self.assertEqual(grant["evidence"], renewed["evidence"])
        self.assertIn("qualify finish", self.cli("result", self.folder.name, stdin="Итог", fail=True))
        (self.folder / "second.md").write_text("Повторная вычитка каталога.")
        self.q("finish", "A", "--proof", "second.md", "--reason", "Повторная вычитка принята")
        observation, = self.report()["observations"]
        self.assertEqual((observation["status"], observation["admission"]), ("accepted", grant["id"]))
        self.cli("result", self.folder.name, stdin="Итог")

    def test_explicit_withdrawal_is_not_acceptance(self):
        grant = self.trial("A")
        self.outcome("A", grant, "failed")
        self.q("finish", "A", "--proof", "A-output.md", "--reason", "Без исправлений", fail=True)
        self.cli("memory", self.folder.name, "put", "scope.A", "--kind", "withdrawal",
                 "--source", "R", "--author", "owner", stdin="Снять проверку каталога.")
        self.cli("result", self.folder.name, stdin="Итог", fail=True)
        cmd = ("withdraw", "A", "--reason", "Каталог отменён", "--basis-ref")
        self.q(*cmd, "JEBIGA-001:scope.A@2", fail=True)
        self.q(*cmd, "JEBIGA-001:scope.A@1")
        self.assertEqual(json.loads(self.q("status"))[0]["status"], "withdrawn")
        self.cli("brief", self.folder.name, "--work", "A", fail=True)
        self.cli("result", self.folder.name, stdin="Работа снята по решению заказчика.")

    def test_rework_requires_separate_corrected_and_reviewed_copy(self):
        self.outcome("A", self.trial("A"), "rework")
        cmd = ("finish", "A", "--reason", "Исправлено", "--proof")
        self.q(*cmd, "A-output.md", "--for-review", fail=True)
        (self.folder / "new.md").write_text("Исправлен порядок записей.")
        self.q(*cmd, "new.md", fail=True)
        request = json.loads(self.q(*cmd, "new.md", "--for-review"))
        request.update(decision="confirm", reviewer="peer", evidence="Сверены исправленные записи.")
        path = self.folder / "verified.json"
        path.write_text(json.dumps(request))
        self.q(*cmd, "new.md", "--review", path)
        self.assertEqual(next(iter(self.report()["groups"].values()))["first_pass"], "0/1")
        self.cli("result", self.folder.name, stdin="Итог")

    def test_observed_outcomes_and_missing_data(self):
        first = self.trial("A")
        self.outcome("A", first, "accepted", fail=True)
        self.q("finish", "A", "--proof", "A-output.md", "--reason", "Результат принят")
        self.outcome("A", first, "accepted")
        # Для независимых наблюдений нужны отдельные задачи с теми же условиями.
        original = self.folder
        for n, work in enumerate("BCDE", 2):
            self.cli("new", "--team", "review")
            self.folder = original.parent / f"JEBIGA-{n:03}"
            self.prepare()
            grant = self.trial(work, "exhibit" if work == "E" else "print", passed=work != "D")
            if work == "B":
                self.outcome(work, grant, "failed")
                second = self.folder
            if work == "E":
                self.outcome(work, grant, "rework")
        self.folder = original
        results = self.report("--project")
        self.assertEqual(len(results["groups"]), 2)
        summary = {r["cohort"]: r for r in results["groups"].values()}
        self.assertEqual(summary["print"]["first_pass"], "1/2")
        self.assertEqual(summary["print"]["counts"], dict(accepted=1, failed=1, pending=1, trial_failed=1))
        self.assertEqual(summary["exhibit"]["first_pass"], "0/1")
        self.assertEqual(summary["print"]["causes"], {"skill": 1})
        self.assertIsNone(summary["print"]["trial_costs"])
        self.assertEqual(results, self.report("--project"))
        (second / "B-receipt.md").write_text("Протокол изменился.")
        self.assertEqual(self.report("--project")["observations"][1]["status"], "stale")
        self.define("A", 2)
        self.assertEqual(self.report("--project")["observations"][0]["status"], "stale")

    def test_plan_authority_and_protocol(self):
        cmd, plan = self.setup_case("OLD")
        self.staff(*cmd, "--plan", plan, fail=True)
        data = json.loads(plan.read_text())
        data["OLD"]["facts"]["case_exposed"]["status"] = "unknown"
        plan.write_text(json.dumps(data))
        self.staff(*cmd, "--plan", plan, "--cohort", "print", fail=True)
        self.staff(*cmd)
        self.assertEqual(self.report()["untracked"], 1)
        self.staff("effectiveness", "--issuer", "jebiga_project_manager", fail=True)
        grant = self.trial("B")
        self.outcome("B", grant, "failed", reviewer="observer", fail=True)
        self.outcome("B", grant, "failed", quote="Чужая цитата", fail=True)
        self.outcome("B", "999", "failed", fail=True)
        self.outcome("B", grant, "failed")
        self.outcome("B", grant, "failed", fail=True)
        (self.folder / "B-facts.md").write_text("Другая версия.")
        self.assertEqual(self.report()["observations"][0]["status"], "stale")

    def test_project_and_review_binding(self):
        self.outcome("A", self.trial("A"), "rework")
        self.cli("new", "--team", "review")
        self.folder = self.folder.parent / "JEBIGA-002"
        self.prepare()
        self.outcome("A", self.trial("A"), "failed")
        self.assertEqual(len(self.report()["observations"]), 1)
        report = self.report("--project")
        self.assertEqual(len(report["observations"]), 2)
        self.assertEqual(next(iter(report["groups"].values()))["first_pass"], "0/2")
        args = ("--project", "--prepared-by", "observer")
        request = self.report(*args, "--for-review")
        request.update(decision="confirm", reviewer="peer", evidence="Проверены оба протокола.")
        path = self.folder / "check.json"
        path.write_text(json.dumps(request))
        self.assertEqual(self.report(*args, "--review", path)["verification"]["reviewer"], "peer")
        (self.folder / "A-output.md").write_text("Иной результат.")
        self.staff("effectiveness", "--issuer", HR, *args, "--review", path, fail=True)

    def test_feedback_respects_cohort_criteria_and_options(self):
        self.outcome("A", self.trial("A"), "failed")
        _, path = self.setup_case("B")
        def assess(group):
            return json.loads(self.staff("assess", path, "--issuer", HR, "--cohort", group))["B"]

        result = assess("print")
        self.assertEqual(result["feedback"][0]["causes"], {"skill": 1})
        self.assertIn("скрытом", str(result["feedback"][0]["actions"]))
        self.assertEqual(result["choice"], ["work_sample"])
        self.assertFalse(assess("other")["feedback"])
        self.define("B", 2)
        self.assertFalse(assess("print")["feedback"])

    def test_reviewer_change_requires_reassessment(self):
        self.outcome("A", self.trial("A"), "rework")
        self.cli("employee", "revise", "peer", "--manual", "--basis", "Изменились полномочия")
        report = self.report()
        self.assertEqual(report["observations"][0]["status"], "stale")
        self.assertIsNone(next(iter(report["groups"].values()))["first_pass"])

    def test_closed_trial_cost_and_repeated_issues(self):
        cmd, plan = self.setup_case("A")
        issue = json.loads(self.staff(*cmd, "--plan", plan, "--cohort", "catalog"))
        self.cli("budget", "set", "--limit", "rusk=10", "--capacity", "slot=2", "--decision", "Проба")
        label = "trial." + str(issue["binding"]["candidate"])
        quote = test_releases.ROOT / "examples/budget/inspection.toml"
        reserve = str(json.loads(self.cli("budget", "overhead", self.folder.name, label, quote))["id"])
        for cost in ("0.03", "1.2"):
            self.cli("budget", "spend", reserve, "--actual", "rusk=" + cost, "--evidence", "Списание за пробу")
        self.assertIsNone(self.report()["observations"][0]["costs"])
        self.cli("budget", "close", reserve, "--reason", "Проверено")
        report = self.report()
        group = next(iter(report["groups"].values()))
        self.assertEqual(group["trial_costs"], {"rusk": "1.23"})
        self.assertEqual(group["trials_with_cost"], 1)
        self.assertIsNone(group["first_pass"])
        self.staff(*cmd, "--plan", plan, "--cohort", "catalog")
        self.assertTrue(all(row["costs"] is None for row in self.report()["observations"]))
