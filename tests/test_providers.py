"""Проверка подключений из ADR-0007. Все ответы HTTPS и Связки ключей локальные."""

from contextlib import redirect_stdout
from hashlib import sha256
from io import StringIO
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch
from zipfile import ZipFile


ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = Path(".agents/skills/jebiga/scripts")
sys.path.insert(0, str(ROOT / SCRIPTS))
import connections
import runtime


KEY = "offline-example-value"
CLOUD = {"claude", "qwen", "grok", "deepseek", "gemini", "openrouter"}
PROMPT = "Для числа кресел задан диапазон от 1 до 9. Предложите граничный тест."
GROK = dict(model="demo", status="completed", output=[
    dict(type="reasoning"), dict(type="message", role="assistant", content=[
        dict(type="output_text", text="Проверьте 0, 1, 9 и 10.")])], usage=dict(input_tokens=13, output_tokens=7))


class ProviderTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.state = self.root / ".jebiga"
        self.cli = self.root / SCRIPTS / "jebiga.py"
        self.env = dict(PATH="", HOME=str(self.root))
        self.cli_call(".", cli=ROOT / "install.py")

    def cli_call(self, *args, cli=None, error=False, stdin=""):
        result = subprocess.run([sys.executable, cli or self.cli, *args], env=self.env, cwd=self.root,
                                input=stdin, capture_output=True, text=True, timeout=15)
        self.assertNotIn("Traceback", result.stderr)
        self.assertNotIn(KEY, result.stderr + result.stdout)
        self.assertEqual(error, bool(result.returncode), result.stderr)
        return result.stderr if error else result.stdout

    def register(self, name="grok", *options, error=False):
        return self.cli_call("runtime", "add", name + "_qa", "--model", "test/demo" if name == "openrouter" else "demo", "--adapter", name,
                             "--allow-external", *options, error=error)

    def test_read_only_discovery(self):
        self.env.update(CODEX_THREAD_ID="private-thread", XAI_API_KEY=KEY, GEMINI_API_KEY=" ", GOOGLE_API_KEY=KEY)
        prior = list(self.state.rglob("*"))
        found = self.cli_call("runtime", "discover")
        self.assertNotIn("private-thread", found)
        info = json.loads(found)
        self.assertEqual(info["environment"]["host"], "codex")
        self.assertEqual(set(info["providers"]), CLOUD | {"ollama", "codex"})
        for name, row in info["providers"].items():
            self.assertEqual(row["adapter"], "ready")
            self.assertEqual(row["api_key_required"], name in CLOUD)
            self.assertFalse(row["access_verified"])
            if name in CLOUD:
                self.assertEqual(row["key"], "present" if name == "grok" else "missing")
        self.assertEqual(info["providers"]["gemini"]["alternative_env"], {"GOOGLE_API_KEY": "present"})
        self.assertEqual(prior, list(self.state.rglob("*")))
        self.env.update(CLAUDECODE="1")
        found = json.loads(self.cli_call("runtime", "discover", "--provider", "grok"))
        self.assertEqual(found["environment"]["host"], "unknown")
        self.assertEqual(list(found["providers"]), ["grok"])
        self.cli_call("runtime", "discover", "--provider", "absent", error=True)
        with patch("connections.HTTPConnection") as server, patch("connections.subprocess.run") as runner:
            self.assertNotIn("local_models", connections.discover(ROOT, "ollama", False)["providers"]["ollama"])
            server.assert_not_called()
            response = server.return_value.getresponse.return_value
            response.status = 200
            response.read.return_value = b'{"models":[{"name":"demo"},{"name":"remote","remote_host":"x"}]}'
            self.assertEqual(connections.discover(ROOT, "ollama", True)["providers"]["ollama"]["local_models"], ["demo"])
            runner.assert_not_called()

    def test_cloud_profiles_and_missing_key(self):
        self.cli_call("runtime", "add", "qa", "--adapter", "grok", "--model", "demo", error=True)
        self.assertIn("--region", self.register("qwen", error=True))
        self.register("qwen", "--region", "test", error=True)
        self.register("gemini", "--region", "singapore", error=True)
        for bad in (KEY, "env:PATH", "env:ANTHROPIC_API_KEY", "env:GOOGLE_API_KEY", "keychain:../fake"):
            self.register("grok", "--credential", bad, error=True)
        for name in sorted(CLOUD):
            options = ["--region", "beijing"] if name == "qwen" else []
            config = json.loads(self.register(name, *options))
            key = connections.providers()[name]["env"]
            self.assertEqual(config["credential"], "env:" + key)
            check = ("runtime", "check", name + "_qa")
            self.assertIn(key, self.cli_call(*check, error=True))
            with self.assertRaises(ValueError):
                runtime.profile(self.state, name + "_qa")
            self.env[key] = KEY
            self.assertFalse(json.loads(self.cli_call(*check))["access_verified"])
        self.assertFalse(any(p["blocked"] for p in json.loads(self.cli_call("runtime", "list"))))
        self.assertFalse(any(KEY in p.read_text() for p in (self.state / "runtimes").glob("*json")))

    def test_rejects_modified_code_even_if_profile_digest_was_updated(self):
        self.register()
        path = self.state / "runtimes/grok_qa.json"
        record = json.loads(path.read_text())
        record["source"] += "\n# edited\n"
        record["profile"]["sha256"] = sha256(record["source"].encode()).hexdigest()
        path.write_text(json.dumps(record))
        self.env["XAI_API_KEY"] = KEY
        self.assertIn("каталогу", self.cli_call("runtime", "check", "grok_qa", error=True))
        self.assertEqual(json.loads(self.cli_call("runtime", "discover"))["invalid_profiles"], ["grok_qa"])
        fake = self.root / "fake.py"
        fake.write_text(record["source"])
        self.cli_call("runtime", "add", "fake", "--adapter", fake, "--model", "demo",
                      "--allow-external", "--credential", "env:XAI_API_KEY", error=True)
        self.cli_call("runtime", "add", "fake", "--adapter", fake, "--model", "demo",
                      "--allow-external", error=True)

    def test_standalone_release_is_self_contained(self):
        out = self.root / "dist"
        args = [item for name in sorted(CLOUD) for item in ("--adapter", name)]
        self.cli_call("--core", *args, "--output", out, cli=ROOT / "tools/build_release.py")
        with ZipFile(next(out.glob("*.zip"))) as bundle:
            bundle.extractall(out)
        core = next(out.glob("jebiga-core-*/install.py"))
        project = self.root / "clean"
        project.mkdir()
        self.cli_call(project, cli=core)
        self.cli = project / SCRIPTS / "jebiga.py"
        self.assertEqual(json.loads(self.cli_call("runtime", "discover"))["providers"]["grok"]["adapter"], "ready")
        for name in sorted(CLOUD):
            path = next(out.glob("jebiga-adapter-" + name + "-*.py"))
            self.assertEqual(sha256(path.read_bytes()).hexdigest(), connections.providers()[name]["sha256"])
            self.cli_call("runtime", "add", name, "--adapter", path, "--allow-external", "--model",
                          "test/demo" if name == "openrouter" else "demo",
                          *(["--region", "singapore"] if name == "qwen" else []))

    def test_keychain_only_by_reference(self):
        config = {"adapter": "grok", "credential": "keychain:work"}
        with patch("connections.sys.platform", "darwin"), patch("connections.subprocess.run") as run:
            connections.validate_options(connections.providers()["grok"], config)
            self.assertEqual(connections.credential_state(config), "unchecked")
            run.assert_not_called()
            run.return_value.stdout = (KEY + "\n").encode()
            self.assertEqual(connections.get_key(config), KEY)
            self.assertEqual(run.call_args.args[0][-5:], ["-s", "JEBIGA.grok", "-a", "work", "-w"])
            run.side_effect = subprocess.CalledProcessError(1, "security", stderr=KEY)
            with self.assertRaisesRegex(ValueError, "Связке ключей") as error:
                connections.get_key(config)
            self.assertNotIn(KEY, str(error.exception))

    def test_chat_to_qa_with_mock_transport(self):
        # Подменяем только HTTPS в дочернем процессе запуска. Остальной путь проходит через CLI.
        self.env.update(TEAM_API_KEY=KEY, OTHER_API_KEY="unrelated")
        self.register("grok", "--credential", "env:TEAM_API_KEY")
        self.cli_call("new", "--no-team", "--local-roles")
        self.cli_call("add", "JEBIGA-001", "jebiga_qa")
        run = ("run", "JEBIGA-001", "jebiga_qa", "--runtime", "grok_qa")
        del self.env["TEAM_API_KEY"]
        self.assertIn("TEAM_API_KEY", self.cli_call(*run, stdin=PROMPT, error=True))
        self.env.update(TEAM_API_KEY=KEY)
        work = self.root / "qa.toml"
        work.write_text('task="QA"\ndecision="R1"\nresult="Проверить границы."\n[required]\nboundary=1')
        skills = self.root / "skills.toml"
        skills.write_text('[competencies.boundary]\ncategory="Контроль"\ndescription="Проверить диапазон."\n'
                          'levels=["Назвать значения по обе стороны каждой границы.", "Написать тест.", "Проверить тесты."]')
        qualify = ("qualify", "JEBIGA-001")
        self.cli_call(*qualify, "define", work, "--catalog", skills)
        self.cli_call(*qualify, "candidate", "QA", "tester", "jebiga_qa", "--runtime", "grok_qa",
                      "--basis", "Граничные проверки")
        run += ("--work", "QA")
        helper = self.root / "offline.py"
        prelude = """
import http.client, json, os, runpy, sys
class Offline:
    status = 200
    def __init__(self, host, timeout):
        assert host == 'api.grok.com'
        assert all(k not in os.environ for k in ['OTHER_API_KEY','TEAM_API_KEY', 'JEBIGA_API_KEY'])
    def request(self, method, path, body, headers):
        assert (method,path) == ('POST','/v1/responses')
        assert headers['Authorization'] == 'Bearer ' + %r
        q = json.loads(body)
        assert q['store'] is False
        assert 'критери' in q['input'][0]['content']
        assert q['input'][1]['content'] == %r
    def getresponse(self): return self
    def read(self, n): return %r
    def close(self): pass
http.client.HTTPSConnection = Offline
runpy.run_path(sys.argv[1],run_name='__main__')
""" % (KEY, PROMPT, json.dumps(GROK).encode())
        helper.write_text("""
import runpy, sys, subprocess
real = subprocess.Popen
def offline(cmd, **kw):
    if cmd[0] == sys.executable and cmd[1] == "-I":
        if "JEBIGA_API_KEY" in kw["env"]:
            cmd = cmd[:2] + ["-c", %r] + cmd[2:]
        else:
            assert "TEAM_API_KEY" not in kw["env"]
    return real(cmd, **kw)
subprocess.Popen = offline
sys.path.insert(0, %r)
runpy.run_path(%r, run_name='__main__')
""" % (prelude, str(self.cli.parent), str(self.cli)))
        self.cli_call(*run, stdin=PROMPT, cli=helper, error=True)
        trial = json.loads(self.cli_call(*run, "--trial", "tester", stdin=PROMPT, cli=helper))
        self.assertEqual(trial["binding"]["purpose"], "trial")
        (self.state / "tasks/JEBIGA-001/check.md").write_text("Проверены границы 0, 1, 9 и 10.")
        self.cli_call(*qualify, "record", "QA", "tester", "boundary", "1", "pass", "--run-id", trial["id"],
                      "--observed", "Проверены обе границы", "--proof", "check.md", "--reviewer", "lead")
        self.cli_call(*qualify, "admit", "QA", "tester", "--reason", "Получен ожидаемый результат")
        row = json.loads(self.cli_call(*run, stdin=PROMPT, cli=helper))
        self.assertEqual(row["binding"]["purpose"], "work")
        self.assertEqual(row["role"], "jebiga_qa")
        self.assertEqual(row["result"], "Проверьте 0, 1, 9 и 10.")
        self.assertEqual(row["usage"], GROK["usage"])
        self.env["XAI_API_KEY"] = KEY
        self.register("grok", "--replace")
        self.cli_call(*run, stdin=PROMPT, cli=helper, error=True)
        self.assertEqual(json.loads(self.cli_call(*qualify, "status"))[0]["status"], "blocked")
        for path in self.state.rglob("*"):
            if path.is_file():
                self.assertNotIn(KEY.encode(), path.read_bytes())


class TransportTests(unittest.TestCase):
    def execute(self, name, answer, status=200, mode=None):
        src = connections.source_file(ROOT / "adapters" / (name + ".py"))
        data = dict(api=1, action="run", instructions="Роль", context=PROMPT, model="demo", id="trial")
        if mode is not None:
            data.update(reasoning=mode)
        if name == "qwen":
            data.update(region="hong_kong")
        result = StringIO()
        with (patch.dict(os.environ, {"JEBIGA_API_KEY": KEY}, clear=True),
              patch("http.client.HTTPSConnection") as client, patch("sys.stdin", StringIO(json.dumps(data))),
              redirect_stdout(result)):
            response = client.return_value.getresponse.return_value
            response.status = status
            response.read.return_value = json.dumps(answer).encode()
            try:
                exec(compile(src, name + ".py", "exec"), {"__name__": "__main__"})
            except SystemExit as error:
                self.assertEqual(result.getvalue(), "")
                return error.code
            client.assert_called_once()
            args = client.return_value.request.call_args
            self.assertNotIn(KEY, str(args.kwargs["body"]))
            self.assertNotIn(KEY, result.getvalue())
            return (client.call_args.args[0], args.args[1], args.kwargs["headers"], json.loads(args.kwargs["body"]),
                    json.loads(result.getvalue()))

    def test_provider_modes_and_usage(self):
        chat = dict(model="demo", choices=[dict(finish_reason="stop", message=dict(role="assistant", content="OK"))],
                    usage=dict(prompt_tokens=13, completion_tokens=7, prompt_cache_hit_tokens=6,
                               completion_tokens_details=dict(reasoning_tokens=4)))
        claude = dict(model="demo", stop_reason="end_turn", role="assistant", content=[dict(type="text", text="OK")],
                      usage=dict(input_tokens=13, output_tokens=7, cache_read_input_tokens=6, cache_creation_input_tokens=4))
        gemini = dict(modelVersion="demo", candidates=[dict(finishReason="STOP", content=dict(
            role="model", parts=[dict(text="OK")]))], usageMetadata=dict(
                promptTokenCount=13, candidatesTokenCount=7, cachedContentTokenCount=6, thoughtsTokenCount=4))
        grok = dict(GROK, usage=dict(GROK["usage"], input_tokens_details=dict(cached_tokens=6),
                                     output_tokens_details=dict(reasoning_tokens=4)))
        for name, reply, mode, field, value in (
                ("grok", grok, "high", "reasoning", {"effort": "high"}),
                ("deepseek", chat, "high", "reasoning_effort", "high"),
                ("qwen", chat, "on", "enable_thinking", True),
                ("claude", claude, "high", "output_config", {"effort": "high"}),
                ("gemini", gemini, "low", "generationConfig", {"thinkingConfig": {"thinkingLevel": "LOW"}})):
            with self.subTest(name=name):
                *_, body, result = self.execute(name, reply, mode=mode)
                self.assertEqual(body[field], value)
                self.assertEqual(result["reasoning"], mode)
                usage = result["usage"]
                self.assertEqual(usage["cache_read_input_tokens" if name == "claude" else "cached_input_tokens"], 6)
                detail = {"claude": "cache_write_input_tokens", "gemini": "thinking_tokens"}
                self.assertEqual(usage[detail.get(name, "reasoning_output_tokens")], 4)
                self.assertEqual(self.execute(name, reply, mode="unknown"), 45)

    def test_local_transport_modes(self):
        from adapters import codex, ollama
        data = dict(action="run", model="demo", instructions="Роль", context=PROMPT, id="trial", reasoning="high")
        with patch.object(ollama, "api") as chat:
            chat.return_value = dict(model="demo", done=True, message=dict(role="assistant", content="OK"))
            self.assertEqual(ollama.handle(data)["reasoning"], "high")
            self.assertEqual(chat.call_args.args[1]["think"], "high")
        with patch("shutil.which", return_value="codex"), patch("subprocess.run") as cli:
            cli.return_value.stdout = "\n".join(json.dumps(event) for event in [
                dict(type="item.completed", item=dict(type="agent_message", text="OK")),
                dict(type="turn.completed", usage=GROK["usage"])])
            self.assertEqual(codex.handle(data)["reasoning"], "high")
            self.assertIn('model_reasoning_effort="high"', cli.call_args.args[0])

    def test_headers_content_and_usage(self):
        chat = dict(model="demo", choices=[dict(finish_reason="stop", message=dict(role="assistant", content="OK"))],
                    usage=dict(prompt_tokens=13, completion_tokens=7))
        claude = dict(model="demo", stop_reason="end_turn", role="assistant", content=[dict(type="text", text="OK")],
                      usage=GROK["usage"])
        gemini = dict(modelVersion="demo", candidates=[dict(finishReason="STOP", content=dict(
            role="model", parts=[dict(text="skip", thought=True), dict(text="OK")]))],
            usageMetadata=dict(promptTokenCount=13, candidatesTokenCount=7))
        cases = [
            ("qwen", chat, "cn-hongkong.dashscope.aliyuncs.com", "/compatible-mode/v1/chat/completions"),
            ("deepseek", chat, "api.deepseek.com", "/chat/completions"),
            ("claude", claude, "api.anthropic.com", "/v1/messages"),
            ("gemini", gemini, "generativelanguage.googleapis.com", "/v1beta/models/demo:generateContent"),
        ]
        for name, answer, domain, path in cases:
            with self.subTest(provider=name):
                host, target, headers, body, reply = self.execute(name, answer)
                self.assertEqual((host, target), (domain, path))
                self.assertEqual(reply, dict(api=1, model="demo", id="trial", result="OK", usage=GROK["usage"]))
                if name == "claude":
                    self.assertEqual(headers["x-api-key"], KEY)
                    self.assertIn("anthropic-version", headers)
                    self.assertEqual(body["system"], "Роль")
                elif name == "gemini":
                    self.assertEqual(headers["x-goog-api-key"], KEY)
                    self.assertEqual(body["systemInstruction"]["parts"][0]["text"], "Роль")
                else:
                    self.assertEqual(headers["Authorization"], "Bearer " + KEY)
                    self.assertEqual(body["messages"][0]["role"], "system")
                self.assertIn(PROMPT, str(body))

    def test_no_redirects_fallback_or_partial_results(self):
        for status, code in [(302, 43), (401, 41), (403, 41), (429, 42), (503, 43)]:
            self.assertEqual(self.execute("grok", {"message": KEY}, status), code)
        self.assertEqual(self.execute("grok", dict(GROK, model="other")), 46)
        self.assertEqual(self.execute("grok", dict(GROK, status="incomplete")), 44)
        self.assertEqual(self.execute("grok", dict(GROK, output=[])), 44)
        echoed = dict(type="message", role="assistant", content=[dict(type="output_text", text=KEY)])
        self.assertEqual(self.execute("grok", dict(GROK, output=[echoed])), 44)
