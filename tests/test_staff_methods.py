"""Выбор кадровых методик из установленного компонента без вызовов моделей."""

import json
import unittest

import test_releases


class StaffMethods(unittest.TestCase):
    def setUp(self):
        self.case = c = test_releases.TestReleases()
        self.addCleanup(c.doCleanups)
        c.setUp()

    def assess(self, data, *, fail=False, issuer="jebiga_staffing"):
        path = self.case.first / "observations.json"
        path.write_text(json.dumps(data, ensure_ascii=False))
        raw = self.case.staff("assess", path, "--issuer", issuer, fail=fail)
        return raw if fail else json.loads(raw)

    def test_distinct_catalogs_and_frozen_procedure(self):
        c = self.case
        c.staffed_project("crew", "Подготовить выставочный макет", parts=("recruiting", "management_methods"))
        hr = json.loads(c.staff("methods"))
        self.assertEqual(set(hr), {"job_analysis", "workforce_planning", "work_sample", "agent_evaluation",
                                   "performance_review", "learning_transfer", "succession", "skills_first",
                                   "internal_mobility", "temporary_assignment", "blind_selection", "assessment_center",
                                   "model_comparison", "team_trial", "common_dependency", "targeted_practice",
                                   "incident_review", "handover_drill", "predictive_review", "selection_cost"})
        for family in {item["family"] for item in hr.values()}:
            self.assertGreaterEqual(sum(item["family"] == family for item in hr.values()), 2)
        pm = json.loads(c.run_cli(c.cli, "manage", c.first.name, "methods"))
        self.assertIn("lean", pm)
        self.assertTrue(hr.keys().isdisjoint(pm))
        service = c.staff("service")
        for name in hr:
            self.assertIn(name, service)
            row = hr[name]
            self.assertIn(row["source"], {item["url"] for item in row["sources"]})
            self.assertTrue(all(item["focus"] for item in row["sources"]))
        folder = c.components / "recruiting/methods/staffing"
        (folder / "work_sample.methodology").write_text("broken")
        self.assertEqual(json.loads(c.staff("methods")), hr)
        sample = json.loads(c.run_cli(c.cli, "method", c.first.name, "show", "work_sample"))
        self.assertEqual(sample["practice"]["skill"], "apply_work_sample")
        self.assertEqual(sample["domain"], "staffing")
        self.assertEqual(hr["work_sample"]["sources"][1:], sample["practice"]["references"])

    def test_every_method_requires_all_conditions_and_explicit_exclusions(self):
        c = self.case
        c.staffed_project("museum", "Собрать выставочный макет", parts=("recruiting",))
        methods = json.loads(c.staff("methods"))
        before = c.staff("status")
        cases, expected, quotes = {}, {}, []
        for name, method in methods.items():
            facts = {}
            for key in method["when"] + method["exclude"]:
                required = key in method["when"]
                quote = ("Условие выполнено " if required else "Препятствие исключено ") + key
                quotes.append(quote)
                facts[key] = dict(status="confirmed" if required else "absent", source="case.md", quote=quote)
            cases[name] = {"facts": facts}
            expected[name] = (name, True)
            for i, key in enumerate(facts):
                variant = f"{name}_{i}"
                changed = dict(facts)
                if key in method["when"]:
                    changed[key] = dict(facts[key], status="conflict")
                else:
                    del changed[key]
                cases[variant] = {"facts": changed}
                expected[variant] = (name, False)
        (c.first / "case.md").write_text("\n".join(quotes))
        result = self.assess(cases)
        for variant, (name, available) in expected.items():
            self.assertEqual(name in result[variant]["options"], available, variant)
        self.assertEqual(before, c.staff("status"))

    def test_evidence_exclusions_and_no_automatic_assignment(self):
        c = self.case
        c.staffed_project("backup", "Обеспечить выпуск каталога", parts=("recruiting",))
        evidence = c.first / "observations.md"
        before = c.staff("status")

        def fact(quote, status="confirmed"):
            with evidence.open("a") as stream:
                print(quote, file=stream)
            return dict(status=status, source=evidence.name, quote=quote)

        facts = {"critical_work": fact("Потеря редактора остановит выпуск."),
                 "roster_checked": fact("Текущий состав проверен.")}
        data = {"CATALOG": {"facts": facts}}
        blocked = self.assess(data)["CATALOG"]
        self.assertFalse(blocked["options"])
        self.assertEqual(blocked["gaps"]["succession"]["states"]["handover_forbidden"], "missing")
        facts["handover_forbidden"] = fact("Передача запрещена.")
        self.assertFalse(self.assess(data)["CATALOG"]["options"])
        facts["handover_forbidden"] = fact("Передача разрешена.", "absent")
        self.assertEqual(self.assess(data)["CATALOG"]["shortlist"], {"continuity": ["succession"]})
        self.assertIn("кадровая служба", self.assess(data, issuer="jebiga_project_manager", fail=True))
        data["CATALOG"]["choice"] = ["learning_transfer"]
        self.assertIn("Условия применения", self.assess(data, fail=True))
        del data["CATALOG"]["choice"]
        evidence.write_text("Проверки ещё идут.")
        self.assertIn("цитаты", self.assess(data, fail=True))
        self.assertEqual(before, c.staff("status"))

    def test_service_without_staff_methods(self):
        c = self.case
        c.staffed_project("small", "Сверить перевод", parts=("qualification",))
        self.assertEqual(json.loads(c.staff("methods")), {})
        self.assertIn("Нет кадровых методик", self.assess({}, fail=True))

    def test_specialized_choice_and_explicit_alternative(self):
        c = self.case
        c.staffed_project("sourcing", "Найти временную замену", parts=("recruiting",))
        (c.first / "scope.md").write_text("Профиль готов. Состав проверен. Потребность временная. "
                                           "Требования действуют. Передача разрешена.")
        facts = {key: dict(status=status, source="scope.md", quote=quote)
                 for key, status, quote in [
                     ("profile_ready", "confirmed", "Профиль готов."),
                     ("roster_checked", "confirmed", "Состав проверен."),
                     ("temporary_need", "confirmed", "Потребность временная."),
                     ("profile_outdated", "absent", "Требования действуют."),
                     ("sharing_forbidden", "absent", "Передача разрешена.")]}
        data = {"PRINT": dict(facts=facts)}
        result = self.assess(data)["PRINT"]
        self.assertEqual(set(result["options"]), {"workforce_planning", "temporary_assignment"})
        self.assertEqual(result["shortlist"]["sourcing"], ["temporary_assignment"])
        data["PRINT"]["choice"] = ["temporary_assignment", "workforce_planning"]
        self.assertIn("Несовместимые", self.assess(data, fail=True))
        facts["sharing_forbidden"]["status"] = "unknown"
        data["PRINT"].pop("choice")
        self.assertEqual(self.assess(data)["PRINT"]["shortlist"]["sourcing"], ["workforce_planning"])

    def test_returned_work_is_not_evidence_of_a_skill_gap(self):
        c = self.case
        c.staffed_project("print", "Проверить перевод каталога", parts=("recruiting",))
        source = c.first / "report.md"

        def fact(quote, status="confirmed"):
            with source.open("a") as stream:
                print(quote, file=stream)
            return dict(status=status, source=source.name, quote=quote)

        facts = {"acceptance_recorded": fact("Составлен протокол приёмки."),
                 "quality_issue": fact("Редактор пропустил единицу измерения."),
                 "criteria_disputed": fact("Участники применяют одну редакцию.", "absent"),
                 "learning_target_defined": fact("Цель обучения — выявить пропущенные единицы."),
                 "training_forbidden": fact("Разрешена учебная проба.", "absent")}
        trial = {"profile_ready": fact("Профиль подготовлен."),
                 "candidate_available": fact("Кандидат готов."),
                 "case_exposed": fact("Ответ входил в учебное задание.")}
        data = {"EDIT": {"facts": facts}, "TEST": {"facts": trial}}
        assessment = self.assess(data)
        self.assertEqual(set(assessment["EDIT"]["options"]), {"performance_review"})
        self.assertNotIn("work_sample", assessment["TEST"]["options"])
        facts["skill_gap_confirmed"] = fact("Подтверждён пробел в проверке единиц.")
        trial["case_exposed"] = fact("Новый пример оставался закрытым.", "absent")
        assessment = self.assess(data)
        self.assertIn("learning_transfer", assessment["EDIT"]["options"])
        self.assertIn("work_sample", assessment["TEST"]["options"])
        self.assertNotIn("agent_evaluation", assessment["TEST"]["options"])
