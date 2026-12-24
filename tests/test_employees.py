"""Профиль сотрудника, назначения, испытания и рабочие запуски без сети."""

import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


ROOT = Path(__file__).resolve().parents[1]
EXAMPLES = ROOT / "examples/budget"
TASK = "JEBIGA-001"
ROLE = "jebiga_pilot"


class EmployeeTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.cli = self.root / ".agents/skills/jebiga/scripts/jebiga.py"
        self.task = self.root / ".jebiga/tasks" / TASK
        self.command("--core", "--module", "management", ".", cli=ROOT / "install.py")
        folder = self.root / ".jebiga/extensions"
        for role in (ROLE, "jebiga_lead", "jebiga_staff"):
            (folder / (role + ".agent")).write_text(
                f'name="{role}"\ndescription="Описание"\ndeveloper_instructions="Работает {role}"')
        (folder / "flight.team").write_text(
            'name="flight"\nversion="1.0.0"\ndescription="Стенд"\nentry="jebiga_lead"\nworkflow="flight"\n'
            'qualification_required=true\n[staffing]\nservice="jebiga_staff"\nmax_members=3\n'
            'recruitment="automatic"\ntraining="automatic"')
        (folder / "flight.workflow").write_text(
            'name="flight"\ndescription="Испытания"\nrequires=["jebiga_lead"]\ninstructions="Подготовьте протокол."')
        (folder / "rotation.expertise").write_text(
            'name="rotation"\ndescription="Разворот"\ndevelops=["flight_test"]\n[instructions]\n'
            'jebiga_pilot="Проверьте угол разворота."')
        self.command("new", "--team", "flight")
        (self.task / "proof.md").write_text("Протокол испытания.")
        adapter = self.root / "simulator.py"
        adapter.write_text("""
import json, sys
r = json.load(sys.stdin)
reply = dict(api=1, model=r["model"])
if r["action"] == "describe":
    reply.update(adapter="sim", version="1.0.0", engine="offline", available=True, delivery="local", tools=["stand"])
else:
    reply.update(id=r["id"], result=r["instructions"] + " " + r["context"], usage={})
print(json.dumps(reply))
""")
        for name in ("first", "second"):
            self.command("runtime", "add", name, "--adapter", adapter, "--model", name + "-v1")

    def command(self, *args, cli=None, fail=False, stdin=""):
        if not fail and args[0] == "budget":
            from management_fixture import reviewed
            args = reviewed(self.root, self.cli, args, dict(PATH="", HOME=str(self.root)))
        result = subprocess.run([sys.executable, cli or self.cli, *args], cwd=self.root, text=True, input=stdin,
                                env=dict(PATH="", HOME=str(self.root)), capture_output=True, timeout=20)
        self.assertNotIn("Traceback", result.stderr)
        self.assertEqual(fail, bool(result.returncode), result.stderr or result.stdout)
        return result.stderr if fail else result.stdout

    def register(self, name="ann", profile="first", **kw):
        channel = ("--runtime", profile) if profile else ("--manual",)
        return self.command("employee", "register", name, ROLE, *channel, "--basis", "Учебные испытания",
                            "--access", "lab", "--cost", "50 в час", **kw)

    def propose(self, name="ann", action="recruitment", *extra, task=TASK, **kw):
        return self.command("staff", task, "propose", action, ROLE, *extra, "--employee", name,
                            "--stage", "Проверка", "--goal", "Испытания", "--reason", "Программа полёта", **kw)

    def q(self, *args, task=TASK, fail=False):
        result = self.command("qualify", task, *args, fail=fail)
        return result if fail else json.loads(result)

    def define(self, work="F1", task=TASK):
        file = self.root / (work + ".toml")
        file.write_text(f'task="{work}"\ndecision="R1"\nresult="Полёт"\naccess=["lab"]\n[required]\nflight_test=2')
        self.q("define", file, "--catalog", EXAMPLES / "competencies.toml", task=task)

    def nominate(self, name="ann", work="F1", **kw):
        return self.q("candidate", work, name, "--basis", "Испытания", **kw)

    def execute(self, *args, work="F1", fail=False):
        result = self.command("run", TASK, "--work", work, *args, stdin="Задание", fail=fail)
        return result if fail else json.loads(result)

    def issue(self, name="ann", work="F1", issuer="jebiga_staff", **kw):
        case = f"case-{name}-{work}.md"
        (self.task / case).write_text("Задание")
        return self.command("staff", TASK, "issue", work, name, "--case", case, "--issuer", issuer, **kw)

    def record(self, name="ann", work="F1", trial=None, **kw):
        return self.q("record", work, name, "flight_test", "2", "pass", "--reviewer", "jebiga_staff",
                      "--proof", "proof.md", "--observed", "Полёт принят",
                      *(("--run-id", trial) if trial else ()), **kw)

    def admit(self, name="ann", work="F1", **kw):
        return self.q("admit", work, name, "--reason", "Принято", **kw)

    def assign(self, name="ann", work="F1"):
        self.define(work)
        actor = self.nominate(name, work)
        self.issue(name, work)
        trial = self.execute("--trial", name, work=work)
        self.record(name, work, trial["id"])
        self.admit(name, work)
        return actor

    def test_project_language_for_staff_trials_and_work(self):
        self.command("language", "sr-Latn")
        marker = "Язык заказчика — sr-Latn."
        self.assertIn(marker, self.command("context", TASK))
        self.assertIn(marker, self.command("staff", TASK, "service"))
        self.register()
        self.define()
        self.nominate()
        self.issue(fail=True)
        self.command("qualify", TASK, "trial", "F1", "ann", fail=True)
        self.execute("--trial", "ann", fail=True)
        self.propose()
        self.issue(issuer="jebiga_lead", fail=True)
        self.execute("--trial", "ann", fail=True)
        self.issue()
        self.assertIn(marker, self.command("qualify", TASK, "trial", "F1", "ann"))
        self.command("run", TASK, "--work", "F1", "--trial", "ann", stdin="Подмена", fail=True)
        trial = self.execute("--trial", "ann")
        self.assertIn(marker, trial["result"])
        self.record(trial=trial["id"])
        self.admit()
        self.command("run", TASK, "--work", "F1", stdin="Проверь резерв.", fail=True)
        self.assertEqual(self.execute()["result"].count(marker), 1)
        self.propose("ann", "training", "rotation", "--test", "Проверить разворот")
        self.assertIn(marker, self.command("staff", TASK, "trial", "2", "--issuer", "jebiga_staff"))

    def test_employee_across_assignments_and_independent_team(self):
        self.register()
        self.register("Ann", fail=True)
        self.command("employee", "register", "empty", ROLE, "--runtime", "", "--basis", "Проверка", fail=True)
        self.propose("", fail=True)
        self.command("employee", "register", "none", "jebiga_absent", "--manual", "--basis", "Проверка", fail=True)
        self.propose()
        self.execute(fail=True)
        actor = self.assign()
        self.assertEqual((actor["runtime"]["name"], actor["access"], actor["cost"]), ("first", ["lab"], "50 в час"))
        self.assertEqual(self.execute()["binding"]["agent"], "ann")
        self.execute("--runtime", "second", fail=True)
        self.command("run", TASK, "jebiga_lead", "--work", "F1", stdin="Проверка", fail=True)
        self.q("candidate", "F1", "ann", ROLE, "--basis", "Подмена", "--access", "other", fail=True)
        self.q("candidate", "F1", "ann", ROLE, "--basis", "Подмена", "--runtime", "second", fail=True)
        self.define("F2")
        another = self.nominate(work="F2")
        self.assertEqual(another["employee"], actor["employee"])
        self.execute(work="F2", fail=True)
        self.issue(work="F2", fail=True)
        self.execute("--trial", "ann", work="F2", fail=True)
        original = self.q("history", "F1")[-1]
        second = self.admit(work="F2")
        self.assertEqual(second["evidence"], original["evidence"])
        self.assertNotEqual(second["id"], original["id"])
        self.assertEqual(self.execute(work="F2")["runtime"]["model"], "first-v1")
        self.command("new", "--team", "flight")
        self.define(task="JEBIGA-002")
        self.nominate(task="JEBIGA-002")
        self.assertFalse(self.q("compare", "F1", task="JEBIGA-002")["candidates"][0]["member"])
        self.assertIn("ann", self.command("staff", TASK, "status"))
        self.assertEqual(json.loads(self.command("employee", "show", "ann"))["version"], 1)

    def test_scope_in_profile_changes_permission_without_retesting(self):
        self.register()
        self.propose()
        path = self.root / "scope.toml"

        def revise(version, kind):
            self.command("memory", TASK, "put", "scope", "--kind", kind, "--author", "owner",
                         "--base", str(version - 1), "--source", "order", stdin="Решение о допуске.")
            path.write_text(f'task="F1"\ndecision="R1"\nresult="Полёт"\nbasis_refs=["{TASK}:scope@{version}"]\n'
                            '[required]\nflight_test=2')
            self.q("define", path, "--catalog", EXAMPLES / "competencies.toml")
            self.nominate()

        revise(1, "decision")
        self.issue()
        run = self.execute("--trial", "ann")
        check = self.record(trial=run["id"])
        self.admit(fail=True)
        revise(2, "authorization")
        self.execute(fail=True)
        self.assertIn("подтверждена", self.issue(fail=True))
        self.q("trial", "F1", "ann", fail=True)
        self.record(trial=run["id"], fail=True)
        self.assertEqual(self.admit()["evidence"], {"flight_test": check["id"]})
        self.execute()
        revise(3, "revocation")
        self.execute(fail=True)
        self.admit(fail=True)
        revise(4, "authorization")
        self.execute(fail=True)
        self.assertEqual(self.admit()["evidence"], {"flight_test": check["id"]})
        self.execute()
        self.assertEqual([r["action"] for r in self.q("history", "F1")
                          if r["action"] in ("issue", "record")], ["issue", "record"])
        (self.task / "case-ann-F1.md").write_text("Подмена первоначального задания")
        self.execute(fail=True)
        self.admit(fail=True)

    def test_only_unproven_skills_need_a_new_case(self):
        self.register(profile=None)
        self.propose()
        self.define()
        self.nominate()
        self.issue()
        first = self.record()
        self.admit()
        new = self.root / "landing.toml"
        new.write_text((self.root / "F1.toml").read_text() + '\nlanding=1\n')
        catalog = self.root / "catalog.toml"
        catalog.write_text((EXAMPLES / "competencies.toml").read_text() +
                           '\n[competencies.landing]\ncategory="Посадка"\ndescription="Посадить аппарат"\n'
                           'levels=["По инструкции", "Самостоятельно", "Проверить посадку"]')
        self.q("define", new, "--catalog", catalog)
        self.nominate()
        self.assertEqual(set(self.q("compare", "F1")["candidates"][0]["gaps"]["competencies"]), {"landing"})
        (self.task / "landing.md").write_text("Посадите аппарат.")
        issued = self.command("staff", TASK, "issue", "F1", "ann", "--case", "landing.md", "--issuer", "jebiga_staff")
        self.assertEqual(json.loads(issued)["skills"], ["landing"])
        brief = self.command("qualify", TASK, "trial", "F1", "ann")
        self.assertIn("landing", brief)
        self.assertNotIn("flight_test", brief)
        self.record(fail=True)
        self.admit(fail=True)
        landing = self.q("record", "F1", "ann", "landing", "1", "pass", "--reviewer", "jebiga_staff",
                         "--proof", "proof.md", "--observed", "Посадка по инструкции")
        self.assertEqual(self.admit()["evidence"], {"flight_test": first["id"], "landing": landing["id"]})
        self.issue(fail=True)
        (self.task / "case-ann-F1.md").write_text("Другой пример")
        self.admit(fail=True)
        self.assertEqual(set(self.q("compare", "F1")["candidates"][0]["gaps"]["competencies"]), {"flight_test"})

    def test_reuse_stops_after_failure_in_matching_conditions(self):
        self.register(profile=None)
        self.propose()
        self.define()
        self.nominate()
        self.issue()
        self.record()
        self.admit()
        self.define(work="F2")
        self.nominate(work="F2")
        self.assertEqual(self.q("compare", "F2")["recommended"], ["ann"])
        self.q("record", "F1", "ann", "flight_test", "2", "fail", "--reviewer", "jebiga_staff",
               "--proof", "proof.md", "--observed", "Нарушен порядок действий")
        self.assertIn("не пройдена", self.admit(work="F2", fail=True))
        self.command("brief", TASK, "--work", "F1", fail=True)
        self.issue(work="F2")

    def test_approval_and_manual_work(self):
        self.register(profile=None)
        self.command("staff", TASK, "policy", "recruitment", "approval", "--decision", "По согласию")
        self.assertIn("pending", self.propose())
        self.define()
        self.nominate()
        self.record(fail=True)
        self.admit(fail=True)
        self.command("staff", TASK, "approve", "2", "--decision", "Принято")
        self.admit(fail=True)
        self.issue()
        self.record()
        self.admit()
        self.assertIn("ann", self.command("brief", TASK, "--work", "F1"))
        self.execute(fail=True)
        self.command("run", TASK, ROLE, "--runtime", "first", "--work", "F1", stdin="Задание", fail=True)

    def test_only_staff_service_can_issue_and_record_current_case(self):
        self.register(profile=None)
        self.propose()
        self.define()
        self.nominate()
        self.record(fail=True)
        self.issue()
        self.q("record", "F1", "ann", "flight_test", "2", "pass", "--reviewer", "jebiga_lead",
               "--proof", "proof.md", "--observed", "Проверено", fail=True)
        self.q("record", "F1", "ann", "flight_test", "2", "pass", "--reviewer", "jebiga_staff",
               "--proof", "case-ann-F1.md", "--observed", "Подмена протокола", fail=True)
        self.record()
        self.admit()
        (self.task / "case-ann-F1.md").write_text("Другие условия")
        self.command("brief", TASK, "--work", "F1", fail=True)
        self.record(fail=True)
        self.command("staff", TASK, "issue", "F1", "ann", "--case", "case-ann-F1.md", "--issuer", "jebiga_staff")
        self.admit(fail=True)
        self.record()
        self.admit()
        self.command("run", TASK, ROLE, "--runtime", "first", stdin="Задание", fail=True)

    def test_separate_training_and_terms_for_two_people_in_one_role(self):
        for name in ("ann", "bob", "carl"):
            self.register(name)
            self.propose(name, fail=name == "carl")
        self.assign("ann", "F1")
        self.assign("bob", "F2")
        self.propose("ann", "training", "rotation", "--test", "Проверить разворот")
        self.assertIn("угол", self.command("staff", TASK, "trial", "3", "--issuer", "jebiga_staff"))
        self.command("staff", TASK, "check", "3", "pass", "--evidence", "Угол совпал", "--issuer", "jebiga_staff")
        self.execute(fail=True)
        self.assertNotIn("угол", self.execute(work="F2")["result"])
        self.execute("--trial", "ann", fail=True)
        self.issue()
        trial = self.execute("--trial", "ann")
        self.assertIn("угол", trial["result"])
        self.record(trial=trial["id"])
        self.admit()
        self.assertIn("угол", self.execute()["result"])
        info = json.loads(self.command("employee", "show", "ann", "--task", TASK))
        self.assertIn("rotation", info["assignment"]["methods"])
        self.assertEqual([r["work"] for r in info["admitted"]], ["F1"])
        self.command("message", TASK, "send", "--from", "jebiga_lead", "--to", "@ann", "--key", "m1",
                     stdin="Ваш протокол")
        self.assertEqual(json.loads(self.command("message", TASK, "inbox", "@bob")), [])
        self.assertIn("Ваш протокол", self.command("message", TASK, "inbox", "@ann"))
        self.propose("ann", "release")
        self.command("message", TASK, "inbox", "@ann", fail=True)
        self.execute(fail=True)
        self.admit(fail=True)
        self.assertEqual(self.execute(work="F2")["binding"]["agent"], "bob")
        self.propose("ann")
        self.execute(fail=True)
        self.assertEqual(self.execute(work="F2")["binding"]["agent"], "bob")

    def test_environment_drift_and_revised_employee(self):
        self.register()
        self.propose()
        self.assign()
        self.command("runtime", "add", "first", "--adapter", self.root / "simulator.py",
                     "--model", "first-v2", "--replace")
        self.execute(fail=True)
        self.nominate(fail=True)
        self.assertIn("Профиль среды изменился", self.command("staff", TASK, "status"))
        self.command("employee", "revise", "ann", "--runtime", "second", "--access", "lab", "--basis", "Замена")
        self.assertEqual(len(json.loads(self.command("employee", "show", "ann", "--history"))), 2)
        self.assertIn("Профиль сотрудника изменился", self.command("staff", TASK, "status"))
        self.nominate()
        self.admit(fail=True)
        self.propose()
        self.admit(fail=True)
        self.assign()
        self.assertEqual(self.execute()["runtime"]["model"], "second-v1")

    def test_cannot_approve_an_old_profile(self):
        self.register()
        self.command("staff", TASK, "policy", "recruitment", "approval", "--decision", "Проверка")
        self.propose()
        self.command("employee", "revise", "ann", "--manual", "--basis", "Новый способ")
        self.command("staff", TASK, "approve", "2", "--decision", "Принято", fail=True)
        self.command("staff", TASK, "reject", "2", "--decision", "Устарело")
        self.command("staff", TASK, "policy", "recruitment", "fixed", "--decision", "Закрыто")
        self.propose(fail=True)
        self.assertNotIn(ROLE, self.command("staff", TASK, "status").split("#")[0])

    def test_automatic_dispatch_respects_trial_and_work_reserves(self):
        self.register()
        self.propose()
        self.define()
        self.command("budget", "set", "--limit", "rusk=900", "--capacity", "slot=2", "--decision", "Лимиты")
        actor = self.nominate()
        self.issue()
        self.execute("--trial", "ann", fail=True)
        self.command("budget", "overhead", TASK, "trial." + str(actor["id"]), EXAMPLES / "flight.toml")
        self.record(trial=self.execute("--trial", "ann")["id"])
        self.command("budget", "estimate", TASK, "F1", "ann", EXAMPLES / "flight.toml")
        self.admit()
        self.execute(fail=True)
        reserve = json.loads(self.command("budget", "reserve", TASK, "F1"))
        self.assertEqual(self.execute()["binding"]["reservation"], reserve["id"])
