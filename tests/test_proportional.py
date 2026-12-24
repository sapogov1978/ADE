"""Выбор исполнителя и стоимость проверок через установленный модуль."""

import json
import unittest

import test_releases


class ProportionalTests(unittest.TestCase):
    def setUp(self):
        case = self.case = test_releases.TestReleases()
        self.addCleanup(case.doCleanups)
        case.setUp()
        case.run_cli(test_releases.ROOT / "install.py", "--core", "--module", case.module, ".")
        self.task = case.first
        self.source = case.home / "request.json"
        self.spec = dict(risk="low", complexity="simple", reversible=True, uncertainty="clear",
                         obligations=[], reason="Сверить названия с исходным перечнем")

    def manage(self, action, data=None, *args, project=False, fail=False):
        if data is not None:
            self.source.write_text(json.dumps(data, ensure_ascii=False))
            args = (self.source, *args)
        result = self.case.run_cli(self.case.cli, "manage", "project" if project else self.task.name,
                                   action, *args, fail=fail)
        if not fail:
            return json.loads(result)

    def test_routing_before_team(self):
        def route(**changes):
            return self.manage("route", dict(self.spec, **changes), project=True)["mode"]
        self.assertEqual(route(), "single")
        self.assertEqual(route(uncertainty="gap"), "hold")
        self.assertEqual(route(uncertainty="conflict", risk="high"), "hold")
        for name in ("math", "finance", "audit", "facts", "external", "peer"):
            self.assertEqual(route(obligations=[name]), "independent")
        for change in (dict(risk="high"), dict(risk="medium"), dict(complexity="complex"),
                       dict(reversible=False), dict(check=dict(kind="text", expected="Расход 20 евро"))):
            self.assertEqual(route(**change), "independent")
        for change in (dict(risk=""), dict(obligations=["optional"]), dict(reversible="no"),
                       dict(check=dict(kind="list", expected=["a", "a"])), dict(check=dict(kind="run", expected="x"))):
            self.manage("route", dict(self.spec, **change), project=True, fail=True)

    def test_simple_check_and_contributions(self):
        c = self.case
        c.run_cli(c.cli, "install-roles", c.package)
        c.run_cli(c.cli, "new", "--no-team")
        agent = "jebiga_project_manager"
        c.run_cli(c.cli, "add", self.task.name, agent)
        proof = self.task / "tags.json"
        spec = dict(self.spec, check=dict(kind="list", expected=["left", "right"]))
        for values in (["right"], ["right", "left", "left"], ["left", "extra"], [None, "right"]):
            proof.write_text(json.dumps(values))
            self.manage("route", spec, "--proof", proof.name, fail=True)
        proof.write_text(json.dumps(["right", "left"]))
        self.assertEqual(self.manage("route", spec, "--proof", proof.name)["mode"], "automatic")
        self.manage("route", spec, "--proof", "../tags.json", fail=True)
        self.manage("route", spec, "--proof", proof.name, project=True, fail=True)
        self.manage("route", dict(spec, uncertainty="gap"), "--proof", proof.name, fail=True)
        proof.write_text("200 + 40 + 660 = 840")
        numeric = dict(self.spec, check=dict(kind="text", expected=proof.read_text()))
        self.manage("route", numeric, "--proof", proof.name, fail=True)
        proof.write_text("200 + 40 + 660 = 900")
        numeric["check"]["expected"] = proof.read_text()
        self.assertEqual(self.manage("route", numeric, "--proof", proof.name)["mode"], "independent")
        proof.write_text(json.dumps(["right", "left"]))
        event = dict(call="A", work="JOB", agent=agent, outcome="delivered", reason="Список меток",
                     proof=proof.name, tokens=70, milliseconds=None)
        for change in (dict(agent="jebiga_staffing"), dict(tokens=True), dict(outcome="success")):
            self.manage("record", dict(event, **change), "--base", "0", fail=True)
        self.manage("record", event, "--base", "0")
        self.manage("record", event, "--base", "1", fail=True)
        other = dict(event, call="B", outcome="unchanged", tokens=None, milliseconds=30)
        self.manage("record", other, "--base", "0", fail=True)
        self.manage("record", other, "--base", "1")
        stats = self.manage("impact")["agents"][agent]
        self.assertEqual(stats["outcomes"], {"delivered": 1, "unchanged": 1})
        self.assertEqual(stats["missing"], {"tokens": 1, "milliseconds": 1})
        proof.unlink()
        stats = self.manage("impact")["agents"][agent]
        self.assertEqual((stats["calls"], stats["tokens"], stats["milliseconds"]), (2, 70, 30))
        self.assertEqual(stats["outcomes"], {})
        self.assertEqual(stats["stale"], ["A", "B"])
        path = self.task / "contributions.json"
        path.write_text(path.read_text().replace("delivered", "corrected"))
        self.manage("impact", fail=True)
