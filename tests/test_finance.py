"""Кадровый подбор и проверка финансовых расчётов в чистой установке."""

import json
import tomllib
import unittest
from urllib.parse import urlsplit

import test_releases


ROLES = {
    "strategy": "financial_director", "analysis": "financial_analyst",
    "budget": "budget_analyst", "model": "financial_modeler",
    "investment": "investment_analyst", "risk": "financial_risk_analyst",
    "pricing": "pricing_analyst", "control": "financial_controller",
}
HR = "jebiga_staffing"


class FinanceTests(unittest.TestCase):
    def setUp(self):
        self.case = c = test_releases.TestReleases()
        self.addCleanup(c.doCleanups)
        c.setUp()
        c.staffed_project("economy", "Сравнить варианты проекта", parts=("finance",))
        self.task = c.first
        self.folder = self.task / "team/methods/finance"
        self.catalog = self.task / "team/methods/qualification/competencies.toml"

    def cli(self, *args, **kwargs):
        return self.case.run_cli(self.case.cli, *args, **kwargs)

    def define(self, name):
        for prefix in ("", "verify_"):
            path = self.folder / (prefix + name + ".toml")
            self.cli("qualify", self.task.name, "define", path, "--catalog", self.catalog)

    def match(self, name, *args):
        return json.loads(self.case.staff("match", name.upper(), "VERIFY_" + name.upper(),
                                         "--issuer", HR, *args))

    def controller(self):
        self.cli("employee", "register", "checker", "jebiga_financial_controller", "--manual",
                 "--access", "calculation_review", "--basis", "Отдельный расчёт по первичным данным")

    def test_hr_selects_by_skills_for_every_finance_method(self):
        library = json.loads(self.cli("method", self.task.name, "list"))
        packages = [tomllib.loads(p.read_text()) for p in sorted(self.folder.glob("*.methodology"))]
        self.assertEqual(len(packages), 16)
        self.assertEqual({row["family"] for row in packages}, ROLES.keys())
        self.assertFalse(set(json.loads(self.case.staff("methods"))).intersection(p["name"] for p in packages))
        for family, role in ROLES.items():
            if family != "control":
                self.case.employee(family, "jebiga_" + role)
        self.controller()
        for row in sorted(packages, key=lambda p: p["family"] == "control"):
            name = row["name"]
            with self.subTest(method=name):
                hosts = {urlsplit(s["url"]).hostname for s in library[name]["sources"]}
                self.assertGreaterEqual(len(hosts), 3)
                self.define(name)
                result = self.match(name)
                if row["family"] == "control" and result["action"] == "blocked":
                    # Один и тот же контролёр не может подписать собственную сверку.
                    self.assertIn("независимые", str(result["reasons"]))
                    self.case.employee("control", "jebiga_financial_controller")
                    result = self.match(name)
                self.assertEqual(result["action"], "candidate")
                work, peer = name.upper(), "VERIFY_" + name.upper()
                self.assertEqual(result["selected"], {work: row["family"], peer: "checker"})
                for task, level in ((work, 2), (peer, 3)):
                    required = result["works"][task]["requirements"]["required"]
                    self.assertEqual(required[row["practice"]["skill"]], level)
                self.assertEqual(result, self.match(name))
        self.cli("brief", self.task.name, "--work", "BREAK_EVEN", fail=True)

    def test_profile_methods_are_bound_to_snapshot_and_cannot_be_replaced_by_flag(self):
        q = ("qualify", self.task.name)
        source = self.folder / "cash_calendar.toml"
        define = (*q, "define", source, "--catalog", self.catalog)
        first = json.loads(self.cli(*define))
        self.assertIn("apply_cash_calendar", first["required"])
        self.assertEqual(first, json.loads(self.cli(*define, "--method", "cash_calendar")))
        extended = json.loads(self.cli(*define, "--method", "driver_model"))
        self.assertIn("apply_cash_calendar", extended["required"])
        self.assertIn("apply_driver_model", extended["required"])
        self.assertGreater(extended["revision"], first["revision"])
        missing = self.case.home / "missing.toml"
        missing.write_text(source.read_text().replace('"cash_calendar"', '"missing_package"'))
        self.assertIn("missing_package", self.cli(*q, "define", missing, "--catalog", self.catalog, fail=True))

    def test_independent_price_check_and_changed_input(self):
        name = "margin_pricing"
        work, peer = "MARGIN_PRICING", "VERIFY_MARGIN_PRICING"
        self.define(name)
        c = self.case
        c.employee("author", "jebiga_pricing_analyst")
        self.assertEqual(self.match(name)["action"], "blocked")
        self.controller()
        c.staff("policy", "recruitment", "automatic", "--decision", "Только учебная задача")
        for action in ("candidate", "recruitment"):
            result = self.match(name)
            self.assertEqual(result["action"], action)
            self.match(name, "--apply", result["revision"])
        result = self.match(name)
        self.assertEqual(result["action"], "trial")
        q = ("qualify", self.task.name)
        for code, agent in [(work, "author"), (peer, "checker")]:
            c.issue(code, agent, "Проверить цену после скидки и комиссию с цены сделки.")
            proof = code + ".md"
            (self.task / proof).write_text("Учебный протокол. Сверены база процента и шаг округления.")
            for skill, level in result["works"][code]["requirements"]["required"].items():
                self.cli(*q, "record", code, agent, skill, str(level), "pass", "--reviewer", HR,
                         "--proof", proof, "--observed", "Проверил удержания и граничную цену")
            self.cli(*q, "admit", code, agent, "--reason", "Получены доказательства")
        self.assertEqual(self.match(name)["action"], "admitted")
        brief = self.cli("brief", self.task.name, "--work", work)
        self.assertIn("Методика margin_pricing", brief)
        self.assertNotIn("Методика discounted_payback", brief)
        procedure = tomllib.loads((self.folder / (name + ".methodology")).read_text())
        self.assertIn(procedure["practice"]["fallback"], brief)
        self.assertNotIn(procedure["practice"]["pass"], brief)
        source = self.task / "source.md"
        source.write_text("Себестоимость 63. Маржа 20 процентов. Комиссия 10 процентов. Скидка 10 процентов.")
        folder = self.task / "method-results" / work
        folder.mkdir(parents=True)
        (self.task / "price.md").write_text("Минимальная цена 100 единиц.")
        finish = (*q, "finish", work, "--proof", "price.md", "--reason", "Расчёты согласованы")
        self.cli(*finish, "--for-review", fail=True)
        method = ("method", self.task.name)
        report = json.loads(self.cli(*method, "template", name))
        report.update(work=work, review_work=peer, inputs="Тариф", limits="Один канал", conclusion="Цена покрывает цель")
        for step in report["steps"]:
            step.update(result="Проверена цена", file=source.name, quote="Себестоимость 63")
        path = folder / (name + ".json")
        path.write_text(json.dumps(report))
        check = (*method, "check", name, work, "--context", work)
        self.assertIn("нужен расчёт", self.cli(*check, "--for-review", fail=True))
        row = dict(name="price", unit="у.е.", basis="source.md", formula="63/(1-0.20-0.10)/(1-0.10)", value="100")
        report["calculations"] = [row]
        path.write_text(json.dumps(report))
        preview = json.loads(self.cli(*check, "--for-review"))
        review = dict(revision=preview["revision"], reviewer="checker", decision="approve",
                      checks={key: "База ставки подтверждена" for key in preview["checks"]},
                      calculations=[dict(row, formula="99", value="99")])
        check_file = folder / (name + ".review.json")
        check_file.write_text(json.dumps(review))
        self.assertIn("пересчёт", self.cli(*finish, "--for-review", fail=True))
        review["calculations"] = [dict(row, formula="63*100/70*100/90")]
        check_file.write_text(json.dumps(review))
        self.cli(*check)
        draft = json.loads(self.cli(*finish, "--for-review"))
        receipt = self.task / "receipt.json"
        receipt.write_text(json.dumps(dict(draft, reviewer="checker", decision="confirm", evidence="Расчёт совпал")))
        self.cli(*finish, "--review", receipt)
        self.cli(*q, "finish", peer, "--proof", receipt.name, "--review-of", work, "--reason", "Проверено")
        self.assertEqual([r["status"] for r in json.loads(self.cli(*q, "status"))], ["finished"] * 2)
        source.write_text(source.read_text().replace("Скидка 10", "Скидка 15"))
        self.assertEqual([r["status"] for r in json.loads(self.cli(*q, "status"))], ["blocked"] * 2)
