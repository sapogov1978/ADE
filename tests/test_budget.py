"""Проверка ADR-0004 через автономную установку без Git."""

import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from management_fixture import reviewed


ROOT = Path(__file__).resolve().parents[1]
EXAMPLES = ROOT / "examples/budget"
FLIGHT = EXAMPLES / "flight.toml"
CHEAP = EXAMPLES / "inspection.toml"
TASK = "JEBIGA-001"


class TestBudget(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.project = Path(tmp.name)
        self.cli = self.project / ".agents/skills/jebiga/scripts/jebiga.py"
        self.state = self.project / ".jebiga"
        self.env = dict(os.environ, PATH="", JEBIGA_HOME="")
        self.file = self.project / "cost.toml"
        self.command("--core", "--module", "management", ".", script=ROOT / "install.py")
        (self.state / "extensions/jebiga_pilot.agent").write_text(
            'name="jebiga_pilot"\ndescription="Испытатель"\ndeveloper_instructions="Составьте протокол"')
        self.start(TASK)

    def command(self, *args, script=None, fail=False, stdin=None):
        result = subprocess.run([sys.executable, script or self.cli, *args], input=stdin, cwd=self.project,
                                env=self.env, text=True, capture_output=True)
        self.assertNotIn("Traceback", result.stderr)
        self.assertEqual(result.returncode != 0, fail, result.stderr or result.stdout)
        return result.stderr if fail else result.stdout

    def b(self, *args, fail=False):
        command = ("budget", *args)
        out = self.command(*(command if fail else reviewed(self.project, self.cli, command, self.env)), fail=fail)
        return out if fail else json.loads(out)

    def q(self, *args, task=TASK, fail=False):
        out = self.command("qualify", task, *args, fail=fail)
        return out if fail else json.loads(out)

    def start(self, task):
        self.command("new")
        self.command("add", task, "jebiga_pilot")
        self.q("define", EXAMPLES / "flight-work.toml", "--catalog", EXAMPLES / "competencies.toml", task=task)
        (self.state / "tasks" / task / "check.md").write_text("Протокол воспроизведения")

    def candidate(self, name, plan=FLIGHT, task=TASK, checked=True):
        actor = self.q("candidate", "F1", name, "jebiga_pilot", "--basis", "Испытатель", "--cost", "0", task=task)
        if checked:
            self.q("record", "F1", name, "flight_test", "2", "pass", "--proof", "check.md",
                   "--observed", "Повторено", "--reviewer", "lead", task=task)
        if plan:
            self.b("estimate", task, "F1", name, plan)
        return actor

    def limits(self, value="100", capacity="1"):
        self.b("set", "--limit", "rusk=" + value, "--capacity", "slot=" + capacity, "--decision", "Согласовано")

    def test_independent_review_is_bound_to_numbers_input_and_ledger(self):
        raw = ("budget", "set", "--limit", "credit=900", "--decision", "Лимит на тираж")
        self.assertIn("--review", self.command(*raw, fail=True))
        args = reviewed(self.project, self.cli, raw, self.env)
        path = args[-1]
        check = json.loads(path.read_text())
        self.assertEqual(check["figures"]["limits"], {"credit": "900"})
        self.command("employee", "register", "reader", "jebiga_checker", "--manual", "--basis", "Читатель")
        for invalid in (dict(check, reviewer="writer"), dict(check, decision="reject"),
                        dict(check, reviewer="reader"), dict(check, evidence=" "),
                        dict(check, figures={"limits": {"credit": "840"}}), dict(check, reviewer="missing")):
            path.write_text(json.dumps(invalid))
            self.command(*args, fail=True)
        path.write_text(json.dumps(check))
        self.command(*[a if a != "credit=900" else "credit=940" for a in args], fail=True)
        self.assertEqual(self.b("history"), [])
        self.command("new")
        result = ("result", "JEBIGA-002", "--prepared-by", "writer")
        self.assertIn("равенстве", self.command(*result, stdin="200 + 40 + 660 = 840", fail=True))
        self.command(*result, stdin="200 + 40 + 660 = 900", fail=True)
        for bad in ("1/0 = 3", "2 х 5 = 12", "2 × 3 = 6. 2 + 3 = 6.", "0,1 + 0,2 = 0,31"):
            self.command(*result, "--for-review", stdin=bad, fail=True)
        exact = "Итого 0,1 + 0,2 = 0,3."
        receipt = json.loads(self.command(*result, "--for-review", stdin=exact))
        self.assertEqual(receipt["figures"], ["0,1", "0,2", "0,3"])
        receipt.update(decision="confirm", reviewer="checker", evidence="Десятые доли сверены с заявками")
        proof = self.project / "receipt.json"
        proof.write_text(json.dumps(receipt))
        self.command(*result, "--review", proof, stdin=exact + " Новое условие.", fail=True)
        self.command(*result, "--review", proof, stdin=exact)
        self.assertTrue((self.state / "tasks/JEBIGA-002/result-review.json").is_file())
        saved = json.loads(self.command(*args))
        self.assertEqual(saved["verification"]["reviewer"], "checker")
        self.command(*args, fail=True)
        self.assertEqual(len(self.b("history")), 1)

    def admit(self, name, task=TASK, fail=False):
        return self.q("admit", "F1", name, "--reason", "Выбран по протоколу", task=task, fail=fail)

    def test_qualification_and_approval_are_independent(self):
        self.limits()
        self.candidate("inspector", CHEAP, checked=False)
        self.candidate("pilot")
        self.candidate("unknown", None)
        report = self.q("compare", "F1")
        people = {p["agent"]: p for p in report["candidates"]}
        self.assertEqual(report["recommended"], [])
        self.assertFalse(people["inspector"]["eligible"])
        self.assertEqual(people["inspector"]["budget"]["state"], "fits")
        self.assertTrue(people["pilot"]["eligible"])
        self.assertEqual(people["pilot"]["budget"]["deficits"], {"rusk": "300"})
        self.assertEqual(people["unknown"]["budget"]["state"], "incomplete")
        self.admit("pilot", fail=True)
        self.admit("inspector", fail=True)
        request = self.b("request", "--limit", "rusk=400", "--reason", "Нужна полная программа")
        self.admit("pilot", fail=True)
        self.b("decide", str(request["id"]), "approve", "--decision", "Заказчик подтвердил")
        self.assertEqual(self.q("compare", "F1")["recommended"], ["pilot"])
        self.admit("pilot")
        self.admit("inspector", fail=True)
        self.b("decide", str(request["id"]), "approve", "--decision", "Повтор", fail=True)

    def test_reserve_spend_and_finish(self):
        self.limits("500")
        actor = self.candidate("pilot")
        self.admit("pilot")
        brief = ("brief", TASK, "jebiga_pilot", "--work", "F1")
        self.command(*brief, fail=True)
        reserve = str(self.b("reserve", TASK, "F1")["id"])
        self.b("reserve", TASK, "F1", fail=True)
        self.assertIn("Составьте протокол", self.command(*brief))
        self.assertEqual(self.q("compare", "F1")["recommended"], ["pilot"])
        self.assertEqual(self.q("status")[0]["reservation"], int(reserve))
        self.b("estimate", TASK, "F1", actor["agent"], CHEAP, fail=True)
        self.b("spend", reserve, "--actual", "rusk=350.75", "--evidence", "Ведомость")
        self.b("spend", reserve, "--actual", "slot=1", "--evidence", "Ошибка", fail=True)
        status = self.b("status")["resources"]
        self.assertEqual(status["rusk"]["reserved"], "49.25")
        self.assertEqual(status["rusk"]["available"], "100")
        self.assertEqual(status["slot"]["available"], "0")
        self.b("set", "--limit", "rusk=399", "--decision", "Уменьшить", fail=True)
        self.command("result", TASK, stdin="Итог", fail=True)
        self.q("finish", "F1", "--proof", "check.md", "--reason", "Принято")
        self.command("result", TASK, stdin="Итог", fail=True)
        self.b("close", reserve, "--reason", "Сверено")
        self.b("close", reserve, "--reason", "Повтор", fail=True)
        self.b("spend", reserve, "--actual", "rusk=1", "--evidence", "Поздно", fail=True)
        status = self.b("status")["resources"]
        self.assertEqual(status["rusk"]["available"], "149.25")
        self.assertEqual(status["slot"]["available"], "1")
        self.command("result", TASK, stdin="Итог")
        self.b("overhead", TASK, "again", CHEAP, fail=True)

    def test_contention_and_changed_estimate(self):
        self.limits("500")
        self.start("JEBIGA-002")
        for task in (TASK, "JEBIGA-002"):
            self.candidate("pilot", task=task)
            self.admit("pilot", task=task)
        commands = [reviewed(self.project, self.cli, ("budget", "reserve", task, "F1"), self.env)
                    for task in (TASK, "JEBIGA-002")]
        processes = [subprocess.Popen([sys.executable, self.cli, *command],
                                      cwd=self.project, env=self.env, stdout=subprocess.PIPE,
                      stderr=subprocess.PIPE, text=True) for command in commands]
        for proc in processes:
            self.assertNotIn("Traceback", proc.communicate(timeout=20)[1])
        self.assertEqual(sum(p.returncode == 0 for p in processes), 1)
        active, = self.b("status")["active"]
        loser = "JEBIGA-002" if active["task"] == TASK else TASK
        self.assertIn("over_budget", self.b("reserve", loser, "F1", fail=True))
        self.b("close", str(active["id"]), "--reason", "Остановлено до начала работ")
        self.command("brief", active["task"], "jebiga_pilot", "--work", "F1", fail=True)
        self.b("estimate", loser, "F1", "pilot", FLIGHT)
        self.assertIn("Смета", self.b("reserve", loser, "F1", fail=True))
        self.admit("pilot", task=loser)
        self.b("reserve", loser, "F1")

    def test_partial_spend_needs_a_new_estimate_and_valid_evidence(self):
        self.limits("900")
        self.candidate("pilot")
        self.admit("pilot")
        reserve = str(self.b("reserve", TASK, "F1")["id"])
        self.b("spend", reserve, "--actual", "rusk=50", "--evidence", "Первый час")
        self.b("close", reserve, "--reason", "Пересмотр оставшейся части")
        self.assertEqual(self.b("status")["spent_by_task"][TASK]["rusk"], "50")
        self.b("reserve", TASK, "F1", fail=True)
        self.assertEqual(self.q("compare", "F1")["recommended"], [])
        self.file.write_text(FLIGHT.read_text().replace("high = 8", "high = 7"))
        self.b("estimate", TASK, "F1", "pilot", self.file)
        self.admit("pilot")
        self.b("reserve", TASK, "F1")
        (self.state / "tasks" / TASK / "check.md").write_text("Протокол изменён")
        self.command("brief", TASK, "jebiga_pilot", "--work", "F1", fail=True)
        self.assertEqual(self.b("status")["resources"]["rusk"]["reserved"], "350")

    def test_exact_totals_bad_estimates_and_unpriced_units(self):
        self.file.write_text(FLIGHT.read_text().replace("rate = 50", 'rate = "0.000001"').replace(
            "low = 6", 'low = "0.000001"').replace("high = 8", 'high = "0.000002"'))
        result = self.b("forecast", self.file)
        self.assertFalse(self.b("status")["enabled"])
        self.assertEqual(result["plan"]["totals"]["rusk"], dict(low="0.000000000001", high="0.000000000002"))
        self.b("set", "--limit", "token=100", "--decision", "Только токены")
        check = self.b("forecast", FLIGHT)
        self.assertEqual(check["missing"], ["token"])
        self.assertEqual(check["unknown"], ["rusk", "slot"])
        before = self.b("history")
        for value in ('true', '-1', '0.1', '"NaN"', '"0.1234567"', '"-10"'):
            self.file.write_text(FLIGHT.read_text().replace("rate = 50", "rate = " + value))
            self.b("forecast", self.file, fail=True)
        self.b("set", "--limit", "token=1", "--capacity", "token=2", "--decision", "Дубль", fail=True)
        self.b("set", "--limit", "token=5", "--decision", " ", fail=True)
        self.b("set", "--capacity", "token=5", "--decision", "Смена типа", fail=True)
        self.assertEqual(before, self.b("history"))

    def test_overrun_and_trial(self):
        self.limits("100")
        person = self.candidate("pilot", checked=False)
        trial = ("qualify", TASK, "trial", "F1", "pilot")
        self.command(*trial, fail=True)
        reserve = str(self.b("overhead", TASK, f"trial.{person['id']}", CHEAP)["id"])
        self.assertIn("контрольного", self.command(*trial))
        spend = ("spend", reserve, "--actual", "rusk=120", "--evidence", "Счёт")
        self.b(*spend, fail=True)
        self.b(*spend, "--overrun")
        self.assertEqual(self.b("status")["resources"]["rusk"]["available"], "-20")
        self.command(*trial, fail=True)
        self.b("overhead", TASK, "study", CHEAP, fail=True)
        self.b("close", reserve, "--reason", "Затраты учтены")
        self.limits("150")
        self.assertEqual(self.b("status")["resources"]["rusk"]["available"], "30")
        self.b("overhead", TASK, "study", CHEAP)

    def test_rank_and_reject_stale_request(self):
        self.limits("500")
        self.candidate("a")
        self.file.write_text(FLIGHT.read_text().replace('rate = 50', 'rate = 45'))
        self.candidate("b", self.file)
        self.assertEqual(self.q("compare", "F1")["recommended"], ["b"])
        self.admit("a", fail=True)
        self.file.write_text(FLIGHT.read_text().replace("rate = 1", "rate = 0"))
        self.b("estimate", TASK, "F1", "a", self.file)
        self.assertEqual(self.q("compare", "F1")["recommended"], ["a", "b"])
        request = str(self.b("request", "--capacity", "slot=3", "--reason", "Сократить срок")["id"])
        self.limits("600")
        self.b("decide", request, "approve", "--decision", "Устарело", fail=True)
        self.b("decide", request, "reject", "--decision", "Пересмотр")
        self.assertFalse(self.b("status")["pending"])
        journal = self.state / "budget.json"
        journal.write_text(journal.read_text().replace("600", "900"))
        self.b("status", fail=True)
        self.command("brief", TASK, "jebiga_pilot", "--work", "F1", fail=True)
