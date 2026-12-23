"""Сквозные проверки ADR-0006 без обращения к моделям и учётным записям."""

from http.server import BaseHTTPRequestHandler, HTTPServer
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import threading
import unittest


ROOT = Path(__file__).resolve().parents[1]
EXAMPLES = ROOT / "examples/budget"
TASK = "JEBIGA-001"
ROLE = "jebiga_pilot"
FAKE = """
import json, os, sys, time
from pathlib import Path
q = json.load(sys.stdin)
assert q["api"] == 1 and "SECRET" not in os.environ
assert not Path(".jebiga").exists()
home = Path.home()
model = q["model"]
if q["action"] == "describe":
    assert set(q) == {"api", "action", "model"}
    print(json.dumps(dict(api=1, adapter="test", version="1.0.0", model=model,
        engine=(home/"version").read_text(), available=model!="missing",
        delivery="external" if model=="external" else "local", tools=["reader"])))
else:
    assert "Составьте протокол" in q["instructions"]
    if model=="slow":
        time.sleep(10)
    if model=="failed":
        sys.exit("private diagnostic")
    print(json.dumps(dict(api=1, id="other" if model=="wrong_id" else q["id"],
        model="other" if model=="wrong_model" else model, result=q["purpose"]+" "+q["context"],
        usage={"steps": -1 if model=="bad_count" else 3})))
"""


class TestRuntime(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.root = Path(folder.name)
        self.project = self.root / "project"
        self.project.mkdir()
        self.state = self.project / ".jebiga"
        self.task = self.state / "tasks" / TASK
        self.cli = self.project / ".agents/skills/jebiga/scripts/jebiga.py"
        self.adapter = self.root / "custom adapter.py"
        self.adapter.write_text(FAKE)
        (self.root / "version").write_text("1")
        self.env = dict(PATH="", HOME=str(self.root), SECRET="not for adapters")
        self.command("--core", ".", script=ROOT / "install.py")
        (self.state / "extensions" / (ROLE + ".agent")).write_text(
            'name="jebiga_pilot"\ndescription="Испытатель"\ndeveloper_instructions="Составьте протокол"')
        self.command("new")
        self.command("add", TASK, ROLE)

    def command(self, *args, script=None, fail=False, stdin=None):
        result = subprocess.run([sys.executable, script or self.cli, *args], cwd=self.project,
                                env=self.env, text=True, capture_output=True, input=stdin, timeout=20)
        self.assertNotIn("Traceback", result.stderr)
        self.assertEqual(bool(result.returncode), fail, result.stderr or result.stdout)
        return result.stderr if fail else result.stdout

    def data(self, *args, **opts):
        from management_fixture import reviewed
        if not opts.get("fail"):
            args = reviewed(self.project, self.cli, args, self.env)
        return json.loads(self.command(*args, **opts))

    def add(self, name="reader", model="v1", *extra, fail=False, adapter=None):
        return self.command("runtime", "add", name, "--adapter", adapter or self.adapter,
                            "--model", model, *extra, fail=fail)

    def start(self, *extra, name="reader", fail=False):
        return self.command("run", TASK, ROLE, "--runtime", name, *extra, stdin="Проверка", fail=fail)

    def setup_work(self, conditions=""):
        self.command("--core", "--module", "management", ".", script=ROOT / "install.py")
        work = self.root / "work.toml"
        work.write_text((EXAMPLES / "flight-work.toml").read_text() + conditions)
        self.data("qualify", TASK, "define", work, "--catalog", EXAMPLES / "competencies.toml")
        (self.task / "check.md").write_text("Протокол рецензента")

    def nominate(self, agent="alice", name="reader"):
        return self.data("qualify", TASK, "candidate", "F1", agent, ROLE,
                         "--basis", "Симулятор", "--runtime", name)

    def record(self, *extra, agent="alice", fail=False):
        self.command("qualify", TASK, "record", "F1", agent, "flight_test", "2", "pass",
                     "--observed", "Проверено", "--proof", "check.md", "--reviewer", "lead", *extra, fail=fail)

    def test_language_is_in_instructions_and_not_in_user_data(self):
        self.command("language", "ja")
        self.assertIn("Язык заказчика — ja.", self.command("brief", TASK, ROLE))
        self.adapter.write_text(FAKE.replace('assert "Составьте протокол" in q["instructions"]',
                                             'assert "Язык заказчика — ja." in q["instructions"]'))
        self.add()
        self.assertEqual(json.loads(self.start())["result"], "work Проверка")

    def test_agnostic_core_is_offline_until_explicit_run(self):
        self.assertFalse((self.cli.parents[1] / "agents/openai.yaml").exists())
        self.assertEqual(self.data("runtime", "list"), [])
        self.add("reader", "missing", fail=True)
        self.add("../escape", fail=True)
        self.add("a", "external", fail=True)
        self.add()
        self.add(fail=True)
        self.add("reader", "missing", "--replace", fail=True)
        self.adapter.unlink()
        self.assertTrue(self.data("runtime", "check", "reader")["available"])
        self.command("run", TASK, "jebiga_unknown", "--runtime", "reader", fail=True, stdin="Тест")
        self.command("run", TASK, ROLE, "--runtime", "reader", fail=True, stdin="")
        result = json.loads(self.start())
        self.assertEqual(result["result"], "work Проверка")
        self.assertEqual(result["usage"], {"steps": 3})
        self.assertFalse((self.task / "result.md").exists())
        self.assertNotIn("source", self.data("runtime", "list")[0])
        self.assertEqual(result, json.loads((self.task / "runs" / (result["id"] + ".json")).read_text()))
        (self.root / "version").write_text("2")
        self.command("runtime", "check", "reader", fail=True)
        self.start(fail=True)
        config = self.state / "runtimes/reader.json"
        config.write_text(config.read_text().replace("import json", "import this"))
        self.command("runtime", "check", "reader", fail=True)

    def test_rejected_responses_and_timeout(self):
        for model in ("failed", "wrong_model", "wrong_id", "bad_count", "slow"):
            self.add("reader", model, "--replace", "--timeout", "1")
            self.assertNotIn("private diagnostic", self.start(fail=True))
        records = [json.loads(p.read_text()) for p in (self.task / "runs").glob("*.json")]
        self.assertEqual(len(records), 5)
        self.assertTrue(all(r["status"] == "failed" and "result" not in r for r in records))

    def test_selection_trials_and_substitution(self):
        self.setup_work('\n[runtime]\nlocal_only=true\ntools=["reader"]\nmax_trial_ms=10000\n')
        self.add()
        self.add("foreign", "external", "--allow-external")
        self.nominate()
        self.nominate("bob", "foreign")
        self.start("--work", "F1", "--trial", "bob", name="foreign", fail=True)
        self.start("--work", "F1", "--trial", "alice", name="foreign", fail=True)
        self.start("--work", "F1", fail=True)
        self.start(fail=True)
        self.assertFalse((self.task / "runs").exists())
        trial = json.loads(self.start("--work", "F1", "--trial", "alice"))
        self.assertEqual(trial["result"], "trial Проверка")
        self.record(fail=True)
        self.record("--run-id", trial["id"])
        report = self.data("qualify", TASK, "compare", "F1")
        self.assertEqual(report["recommended"], ["alice"])
        self.assertIn("runtime", report["candidates"][1]["gaps"])
        self.data("qualify", TASK, "admit", "F1", "alice", "--reason", "Результат проверен")
        self.command("brief", TASK, ROLE, "--work", "F1", fail=True)
        self.start("--work", "F1", name="foreign", fail=True)
        work = json.loads(self.start("--work", "F1"))
        self.assertEqual(work["binding"]["agent"], "alice")
        self.record("--run-id", work["id"], fail=True)
        self.add("reader", "v2", "--replace")
        self.assertEqual(self.data("qualify", TASK, "status")[0]["status"], "blocked")
        self.start("--work", "F1", fail=True)
        self.nominate()
        self.record("--run-id", trial["id"], fail=True)
        self.assertEqual(self.data("qualify", TASK, "compare", "F1")["recommended"], [])
        another = json.loads(self.start("--work", "F1", "--trial", "alice"))
        self.record("--run-id", another["id"])
        self.data("qualify", TASK, "admit", "F1", "alice", "--reason", "Повторное испытание")
        self.assertEqual(json.loads(self.start("--work", "F1"))["runtime"]["model"], "v2")
        (self.task / "runs" / (another["id"] + ".json")).write_text("{}")
        self.start("--work", "F1", fail=True)

    def test_manual_grant_cannot_start_a_model(self):
        self.add()
        self.setup_work()
        self.data("qualify", TASK, "candidate", "F1", "alice", ROLE, "--basis", "Ручная передача")
        self.record()
        self.data("qualify", TASK, "admit", "F1", "alice", "--reason", "Достаточно")
        self.command("brief", TASK, ROLE, "--work", "F1")
        self.start("--work", "F1", fail=True)
        self.assertFalse((self.task / "runs").exists())

    def test_budget_gate_and_loss_of_availability(self):
        self.setup_work()
        self.add()
        self.data("budget", "set", "--limit", "rusk=500", "--capacity", "slot=1", "--decision", "Лимит")
        actor = self.nominate()
        trial_args = ("--work", "F1", "--trial", "alice")
        self.start(*trial_args, fail=True)
        extra = self.data("budget", "overhead", TASK, f"trial.{actor['id']}", EXAMPLES / "inspection.toml")
        run = json.loads(self.start(*trial_args))
        self.record("--run-id", run["id"])
        self.data("budget", "close", str(extra["id"]), "--reason", "Проверено")
        self.data("budget", "estimate", TASK, "F1", "alice", EXAMPLES / "flight.toml")
        self.data("qualify", TASK, "admit", "F1", "alice", "--reason", "Проверено")
        self.start("--work", "F1", fail=True)
        reserve = self.data("budget", "reserve", TASK, "F1")
        (self.root / "version").write_text("updated")
        self.start("--work", "F1", fail=True)
        self.assertTrue(self.data("runtime", "list")[0]["blocked"])
        self.assertEqual(self.data("qualify", TASK, "compare", "F1")["recommended"], [])
        self.assertEqual(self.data("qualify", TASK, "status")[0]["status"], "blocked")
        (self.root / "version").write_text("1")
        self.data("runtime", "check", "reader")
        issued = json.loads(self.start("--work", "F1"))
        self.assertEqual(issued["binding"]["reservation"], reserve["id"])
        self.data("budget", "close", str(reserve["id"]), "--reason", "Завершено")
        self.start("--work", "F1", fail=True)

    def test_tool_requirements_and_unconfirmed_manual_candidate(self):
        self.setup_work('\n[runtime]\ntools=["other_tool"]\n')
        self.add()
        self.nominate()
        self.data("qualify", TASK, "candidate", "F1", "manual", ROLE, "--basis", "Ручная передача")
        self.start("--work", "F1", "--trial", "alice", fail=True)
        candidates = self.data("qualify", TASK, "compare", "F1")["candidates"]
        self.assertIn("other_tool", candidates[0]["gaps"]["runtime"])
        self.assertIn("runtime", candidates[1]["gaps"])
        self.assertFalse((self.task / "runs").exists())

    def test_two_models_same_role_and_distinct_trial_results(self):
        self.setup_work()
        self.add("first", "v1")
        self.add("second", "v2")
        self.nominate("one", "first")
        self.nominate("two", "second")
        first = json.loads(self.start("--work", "F1", "--trial", "one", name="first"))
        self.record("--run-id", first["id"], agent="two", fail=True)
        self.record("--run-id", first["id"], agent="one")
        self.assertEqual(self.data("qualify", TASK, "compare", "F1")["recommended"], ["one"])
        second = json.loads(self.start("--work", "F1", "--trial", "two", name="second"))
        self.record("--run-id", second["id"], agent="two")
        results = self.data("qualify", TASK, "compare", "F1")
        self.assertEqual(results["recommended"], ["one", "two"])
        self.assertEqual([r["runtime"]["model"] for r in results["candidates"]], ["v1", "v2"])
        self.data("qualify", TASK, "admit", "F1", "two", "--reason", "Вторая конфигурация")
        self.start("--work", "F1", name="first", fail=True)
        self.assertEqual(json.loads(self.start("--work", "F1", name="second"))["runtime"]["model"], "v2")

    def test_trial_speed_and_replacement_of_the_adapter(self):
        self.setup_work('\n[runtime]\nmax_trial_ms=1\n')
        self.add()
        self.nominate()
        trial = json.loads(self.start("--work", "F1", "--trial", "alice"))
        self.record("--run-id", trial["id"])
        report = self.data("qualify", TASK, "compare", "F1")
        self.assertIn("время", report["candidates"][0]["gaps"]["competencies"]["flight_test"])
        self.adapter.write_text(FAKE + "\n# Другая редакция\n")
        self.add("reader", "v1", "--replace")
        self.assertIn("runtime", self.data("qualify", TASK, "compare", "F1")["candidates"][0]["gaps"])

    def test_codex_exec_transport(self):
        program = self.root / "codex"
        program.write_text(f"#!{sys.executable}\n" + """
import json,sys
if sys.argv[1:]==["--version"]:
    print("test-cli 1")
else:
    assert sys.argv[1:]==["exec", "--json", "--ephemeral", "--skip-git-repo-check",
                          "--sandbox", "read-only", "--model", "v1", "-"]
    body=sys.stdin.read()
    assert "Составьте протокол" in body and "Проверка" in body
    print(json.dumps(dict(type="item.completed", item=dict(type="agent_message",text="Отчёт"))))
    print(json.dumps(dict(type="turn.completed",usage=dict(input_tokens=11))))
""")
        program.chmod(0o755)
        self.env["PATH"] = str(self.root)
        self.add("reader", "v1", "--allow-external", adapter=ROOT / "adapters/codex.py")
        result = json.loads(self.start())
        self.assertEqual(result["result"], "Отчёт")
        self.assertEqual(result["usage"], {"input_tokens": 11})

    def test_ollama_http_transport_and_changed_digest(self):
        class Handler(BaseHTTPRequestHandler):
            digest = "test-digest"
            queries = []

            def log_message(self, *args):
                pass

            def do_GET(self):
                self.reply({"/api/tags": {"models": [dict(name="v1", digest=self.digest)]},
                            "/api/version": dict(version="1")}[self.path])

            def do_POST(self):
                request = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
                if self.path == "/api/show":
                    return self.reply({})
                self.queries.append((self.path, request))
                self.reply(dict(model="v1", message=dict(role="assistant", content="Итог"), done=True,
                                prompt_eval_count=6, eval_count=2))

            def reply(self, body):
                self.send_response(200)
                self.end_headers()
                self.wfile.write(json.dumps(body).encode())

        with HTTPServer(("127.0.0.1", 0), Handler) as server:
            thread = threading.Thread(target=server.serve_forever, daemon=True)
            thread.start()
            try:
                self.adapter.write_text((ROOT / "adapters/ollama.py").read_text().replace(
                    "PORT = 11434", f"PORT = {server.server_port}"))
                self.add()
                self.assertEqual(json.loads(self.start())["usage"]["output_tokens"], 2)
                Handler.digest = "other"
                self.start(fail=True)
                self.assertEqual(len(Handler.queries), 1)
                path, request = Handler.queries[0]
                self.assertEqual(path, "/api/chat")
                self.assertEqual(request["messages"][1]["content"], "Проверка")
                self.assertIn("Составьте протокол", request["messages"][0]["content"])
            finally:
                server.shutdown()
                thread.join()
