"""Проверка выбора методик и допуска к подготовке решений для отдела продаж."""

import json
import tomllib
import unittest

import test_releases


ROLES = {
    "strategy": "marketing_director", "research": "customer_researcher",
    "analytics": "marketing_analyst", "operations": "sales_operations_analyst",
    "channels": "channel_manager", "planning": "demand_planner",
    "growth": "marketing_effectiveness_analyst",
}
HR = "jebiga_staffing"


class MarketingTests(unittest.TestCase):
    def setUp(self):
        self.case = c = test_releases.TestReleases()
        self.addCleanup(c.doCleanups)
        c.setUp()
        self.manifest = c.components / "marketing/component.toml"
        self.groups = tomllib.loads(self.manifest.read_text())["optional_methods"]
        self.task = c.first
        self.folder = self.task / "team/methods/marketing"
        self.catalog = self.task / "team/methods/qualification/competencies.toml"

    def cli(self, *args, **kwargs):
        return self.case.run_cli(self.case.cli, *args, **kwargs)

    def define(self, name):
        for prefix in ("", "verify_"):
            self.cli("qualify", self.task.name, "define", self.folder / (prefix + name + ".toml"),
                     "--catalog", self.catalog)

    def match(self, name, *args):
        return json.loads(self.case.staff("match", name.upper(), "VERIFY_" + name.upper(), "--issuer", HR, *args))

    def reviewer(self):
        self.cli("employee", "register", "checker", "jebiga_marketing_reviewer", "--manual",
                 "--access", "calculation_review", "--basis", "Независимый пересчёт")

    def test_legacy_and_explicit_selection(self):
        self.case.staffed_project("base", "Изучить спрос", parts=("marketing",))
        self.assertEqual({p.name for p in self.folder.iterdir()}, {"market.toml", "demand.toml"})
        source = ("--from", self.case.components)
        listing = json.loads(self.cli("compose", "--list", *source))
        self.assertEqual(listing["parts"]["marketing"]["optional_methods"], sorted(self.groups))
        opts = ("compose", "focus", *source, "--goal", "Исследовать потери сделок",
                "--entry", "jebiga_project_manager", "--service", HR)
        for bad in ("marketing.unknown", "../stage_funnel", "marketing", "marketing..x"):
            self.cli(*opts, "--pick", bad, fail=True)
        pick = ("--pick", "marketing.stage_funnel")
        self.cli(*opts, *pick, *pick, fail=True)
        card = self.manifest.parent / "methods/marketing/stage_funnel.methodology"
        original = card.read_text()
        card.write_text(original.replace("calculation_required = true", "calculation_required = false"))
        self.assertIn("расчёта", self.cli(*opts, *pick, fail=True))
        card.write_text(original)
        self.cli(*opts, *pick, "--pick", "marketing.win_loss")
        self.cli("new", "--team", "focus")
        folder = self.task.parent / "JEBIGA-002/team/methods/marketing"
        self.assertEqual({p.name for p in folder.iterdir()},
                         {p.name for p in self.folder.iterdir()} |
                         {p.split("/")[-1] for key in ("stage_funnel", "win_loss") for p in self.groups[key]})
        original = self.manifest.read_text()
        for path in ("market.toml", "verify_win_loss.toml", "../outside.toml"):
            self.manifest.write_text(original.replace("marketing/verify_stage_funnel.toml", "marketing/" + path))
            self.cli("compose", "--list", *source, fail=True)

    def test_hr_selects_the_right_specialists_for_each_decision(self):
        c = self.case
        c.staffed_project("sales", "Выбрать действия для отдела продаж", parts=("marketing",),
                          picks=tuple("marketing." + key for key in self.groups))
        library = json.loads(self.cli("method", self.task.name, "list"))
        self.assertEqual(len(self.groups), 23)
        self.assertTrue({"market_study", "market_size", "red_ocean", "blue_ocean",
                         "purple_cow", "ab_test", "bbch"}.issubset(self.groups))
        for family, role in ROLES.items():
            c.employee(family, "jebiga_" + role)
        self.reviewer()
        for name in self.groups:
            with self.subTest(method=name):
                row = tomllib.loads((self.folder / (name + ".methodology")).read_text())
                self.assertEqual(row["domain"], "marketing")
                self.assertGreaterEqual(len({r["url"] for r in library[name]["sources"]}), 3)
                self.define(name)
                result = self.match(name)
                work, peer = name.upper(), "VERIFY_" + name.upper()
                self.assertEqual(result["action"], "candidate")
                self.assertEqual(result["selected"], {work: row["family"], peer: "checker"})
                for task, level in ((work, 2), (peer, 3)):
                    req = result["works"][task]["requirements"]
                    self.assertEqual(req["required"][row["practice"]["skill"]], level)
                access = tomllib.loads((self.folder / ("verify_" + name + ".toml")).read_text()).get("access", [])
                self.assertEqual("calculation_review" in access, row.get("calculation_required", False))
        self.cli("brief", self.task.name, "--work", "STAGE_FUNNEL", fail=True)

    def test_bbch_and_ab_test_have_separate_work_and_evidence(self):
        c = self.case
        c.staffed_project("repeat_orders", "Проверить повторный спрос после изменения предложения",
                          picks=("marketing.bbch", "marketing.ab_test"))
        method = ("method", self.task.name)
        library = json.loads(self.cli(*method, "list"))
        self.assertEqual(self.groups.keys() & library.keys(), {"bbch", "ab_test"})
        c.employee("author", "jebiga_marketing_effectiveness_analyst")
        self.reviewer()
        for name, steps in (
            ("bbch", ["scope", "faster", "more", "often", "challenge", "decision"]),
            ("ab_test", ["scope", "design", "quality", "estimate", "challenge", "decision"]),
        ):
            with self.subTest(method=name):
                self.define(name)
                report = json.loads(self.cli(*method, "template", name))
                self.assertEqual([row["id"] for row in report["steps"]], steps)
                self.assertTrue(json.loads(self.cli(*method, "show", name))["calculation_required"])
                match = self.match(name)
                self.assertEqual(match["action"], "candidate")
                required = match["works"][name.upper()]["requirements"]["required"]
                self.assertEqual({k for k in required if k.startswith("apply_")}, {"apply_" + name})
        self.cli(*method, "show", "bbch", "--step", "estimate", fail=True)
        self.cli(*method, "show", "ab_test", "--step", "often", fail=True)

    def test_funnel_needs_data_and_independent_calculation(self):
        name, work, peer = "stage_funnel", "STAGE_FUNNEL", "VERIFY_STAGE_FUNNEL"
        c = self.case
        c.staffed_project("lost", "Найти потери сделок", picks=("marketing.stage_funnel",))
        self.define(name)
        c.employee("author", "jebiga_marketing_analyst")
        self.assertEqual(self.match(name)["action"], "blocked")
        c.employee("reader", "jebiga_marketing_reviewer")
        self.assertEqual(self.match(name)["action"], "blocked")
        self.reviewer()
        c.staff("policy", "recruitment", "automatic", "--decision", "Учебная проверка")
        for action in ("candidate", "recruitment"):
            result = self.match(name)
            self.assertEqual(result["action"], action)
            self.match(name, "--apply", result["revision"])
        result = self.match(name)
        self.assertEqual(result["action"], "trial")
        q = ("qualify", self.task.name)
        for code, agent in ((work, "author"), (peer, "checker")):
            c.issue(code, agent, "Определить долю оплат за 30 дней от заявки.")
            proof = code + ".md"
            (self.task / proof).write_text("Учебная проверка. Сверены сроки наблюдения и оплаты.")
            for skill, level in result["works"][code]["requirements"]["required"].items():
                self.cli(*q, "record", code, agent, skill, str(level), "pass", "--reviewer", HR,
                         "--proof", proof, "--observed", "Исключил заявки с неполным сроком наблюдения")
            self.cli(*q, "admit", code, agent, "--reason", "Проверка пройдена")
        self.assertIn("Методика stage_funnel", self.cli("brief", self.task.name, "--work", work))
        folder = self.task / "method-results" / work
        folder.mkdir(parents=True)
        source = self.task / "events.md"
        source.write_text("Из 100 сделок у 20 срок ещё не истёк. Из остальных 10 завершились оплатой.")
        method = ("method", self.task.name)
        report = json.loads(self.cli(*method, "template", name))
        report.update(work=work, review_work=peer, inputs="Журнал", limits="30 дней", conclusion="Проверить отказы")
        for step in report["steps"]:
            step.update(result="Сверены сроки", file=source.name, quote="Из 100 сделок")
        path = folder / (name + ".json")
        path.write_text(json.dumps(report))
        check = (*method, "check", name, work, "--context", work)
        self.assertIn("нужен расчёт", self.cli(*check, "--for-review", fail=True))
        row = dict(name="paid", unit="процент", basis=source.name, formula="10*100/(100-20)", value="12.5")
        report["calculations"] = [row]
        path.write_text(json.dumps(report))
        preview = json.loads(self.cli(*check, "--for-review"))
        review = dict(revision=preview["revision"], reviewer="checker", decision="approve",
                      checks={key: "Сроки сверены" for key in preview["checks"]},
                      calculations=[dict(row, formula="10*100/100", value="10")])
        receipt = folder / (name + ".review.json")
        receipt.write_text(json.dumps(review))
        self.assertIn("пересчёт", self.cli(*check, fail=True))
        review["calculations"] = [dict(row, formula="100*10/80")]
        receipt.write_text(json.dumps(review))
        self.cli(*check)
        source.write_text(source.read_text().replace("у 20", "у 30"))
        self.assertIn("редакцию", self.cli(*check, fail=True))
