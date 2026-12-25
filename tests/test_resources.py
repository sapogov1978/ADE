"""Проверка реестра без сетевых запросов и ключей поставщиков."""

from contextlib import redirect_stdout
from datetime import timedelta
from io import StringIO
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch
import json
import os
import sys
import tempfile
import unittest

import test_releases

ROOT = Path(__file__).resolve().parents[1]
with patch.object(sys, "path", [str(ROOT / ".agents/skills/jebiga/scripts"), *sys.path]):
    import connections
    import model_catalog as catalog
    import resources
    import runtime
    from policy import metering, selection

SECRET = "example-token-exclude-from-files"
MODEL = "example/reviewer"
PRICE = {"prompt": "0.000002", "completion": "0.000006", "input_cache_read": "0.0000005",
         "overrides": [{"min_prompt_tokens": 100, "prompt": "0.000003"}]}
ITEM = dict(id=MODEL, pricing=PRICE, context_length=4096, supported_parameters=["tools", "reasoning"],
            reasoning={"supported_efforts": ["high", "low"]})
REPORT = """- dirname: 2025-case
  model: Reviewer
  test_cases: 225
  command: aider --model openrouter/example/reviewer
  pass_num_2: 100
  commit_hash: initial
  total_cost: 3.5
"""


def fixture(host, path, headers=None):
    if path == "/api/v1/models/user":
        assert host == "openrouter.ai" and headers == {"Authorization": "Bearer " + SECRET}
        return json.dumps(dict(data=[ITEM]))
    assert not headers
    if path == "/api/v1/models":
        return json.dumps(dict(data=[ITEM, dict(ITEM, id="example/not-authorized")]))
    if path.endswith(".json"):
        return json.dumps({"deepseek/example": dict(litellm_provider="deepseek", mode="chat",
                          input_cost_per_token=1e-6, output_cost_per_token=2e-6)})
    if path.endswith(".yml"):
        return REPORT
    if "https://" + host + path in catalog.business.SOURCES.values() or path.endswith("/README.md"):
        raise OSError("Нет дополнительного источника")
    raise AssertionError("Неожиданный адрес")


def args(**extra):
    return SimpleNamespace(**dict(dict(action="setup", provider=["openrouter"], model=[], reasoning=[], hours=1,
                           region=None, account="work", no_input=True, allow_external=True, detected=False,
                           replace=False, offline=False), **extra))


class RegistryTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name) / ".jebiga"
        self.root.mkdir()
        env = patch.dict(os.environ, {"OPENROUTER_API_KEY": SECRET})
        env.start()
        self.addCleanup(env.stop)
        read = patch.object(catalog, "read", side_effect=fixture)
        self.read = read.start()
        self.addCleanup(read.stop)

    def prepare(self, **extra):
        return resources.manage(self.root, ROOT, args(**extra))

    def test_setup_detects_before_choice_without_using_access(self):
        stream = StringIO()
        def choose(prompt):
            self.assertIn("openrouter", stream.getvalue())
            self.assertIn("gemini", stream.getvalue())
            self.assertIn("Ollama · 1", stream.getvalue())
            return ""
        with patch.dict(os.environ, {"OPENROUTER_API_KEY": SECRET, "GOOGLE_API_KEY": SECRET}, clear=True), \
             patch.object(connections, "local_models", return_value=["example"]), \
             patch.object(sys, "stderr", stream), patch.object(stream, "isatty", return_value=True), \
             patch.object(sys.stdin, "isatty", return_value=True), patch("builtins.input", side_effect=choose):
            report = self.prepare(provider=[], no_input=False)
        self.assertEqual(report["detected"]["keys"], ["gemini", "openrouter"])
        self.assertEqual(report["enabled"], [])
        self.assertNotIn(SECRET, stream.getvalue() + json.dumps(report))
        self.assertNotIn("detected", resources.load(self.root))
        self.assertEqual(self.read.call_count, len(catalog.SOURCES))

    def test_detected_requires_permission_and_does_not_probe_local_server_in_batch(self):
        with patch.dict(os.environ, {"OPENROUTER_API_KEY": SECRET}, clear=True), \
             patch.object(connections, "local_models") as probe:
            with self.assertRaisesRegex(ValueError, "allow-external"):
                self.prepare(provider=[], detected=True, allow_external=False)
            self.read.assert_not_called()
            report = self.prepare(provider=[], detected=True)
            self.assertEqual(report["enabled"], ["openrouter"])
            self.assertEqual(report["profiles"], 3)
            probe.assert_not_called()

    def test_discovery_filter_and_verified_profile(self):
        with self.assertRaisesRegex(ValueError, "allow-external"):
            self.prepare(allow_external=False)
        self.read.assert_not_called()
        self.assertEqual(self.prepare()["profiles"], 3)
        data = resources.load(self.root)
        self.assertEqual(len(data["public"]["openrouter"]), 2)
        self.assertEqual(set(data["accounts"]["openrouter"]), {MODEL})
        self.assertEqual(len(list(runtime.profiles(self.root))), 3)
        for profile in data["profiles"].values():
            cfg, source = runtime.read_profile(self.root, profile["name"])
            runtime.verify(self.root, cfg, source, check_key=True)
            self.assertEqual(cfg["model"], MODEL)
            self.assertEqual(resources.references(self.root, cfg)[0]["passed"], 100)
            self.assertEqual(resources.tariff(self.root, cfg)["tariff"]["per_million"]["cached"], "0.5")
        self.assertEqual(self.prepare(replace=True, model=["example/*"], reasoning=["low"])["profiles"], 1)
        self.assertEqual(self.prepare(replace=True, model=["example/not-authorized"])["profiles"], 0)
        self.assertFalse(any(SECRET in f.read_text() for f in self.root.rglob("*.json")))

    def test_refresh_revokes_stale_and_preserves_previous(self):
        self.prepare()
        data = resources.load(self.root)
        config = next(iter(data["profiles"].values()))
        self.read.reset_mock()
        resources.manage(self.root, ROOT, args(action="refresh", due=True))
        self.read.assert_not_called()
        future = resources.clock() + timedelta(hours=2)
        with patch.object(resources, "clock", return_value=future):
            self.assertIsNone(resources.tariff(self.root, config))
            with self.assertRaises(ValueError):
                runtime.profile(self.root, config["name"])
            self.read.side_effect = OSError(SECRET)
            from contextlib import nullcontext
            resources.auto(self.root, ROOT, lambda *a: nullcontext())
            report = resources.load(self.root)
            self.assertIn("openrouter", report["errors"])
            self.assertNotIn(SECRET, json.dumps(report))
            self.assertFalse(report["profiles"])
            self.assertFalse(report["changes"])
            self.assertEqual(json.loads((self.root / "resources.previous.json").read_text()), data)
            with self.assertRaises(ValueError):
                runtime.profile(self.root, config["name"])

    def test_tariff_and_receipt_preserved(self):
        self.prepare(reasoning=["high"])
        cfg = next(runtime.profiles(self.root))
        config, source = runtime.read_profile(self.root, cfg["name"])
        task = self.root / "tasks/JEBIGA-001"
        task.mkdir(parents=True)
        def local(source, request, *args):
            return dict(model=MODEL, id=request["id"], result="Результат", reasoning="high",
                        usage=dict(input_tokens=100, output_tokens=10, provider_usd_pico=350000000))
        with patch.object(runtime, "invoke", side_effect=local):
            runtime.dispatch(task, "test", config, source, "Проверка", "Текст", {})
        fee = metering.rate([], config, task=task)
        self.assertEqual(fee["tariff"]["per_million"]["input"], "2")
        self.assertEqual(metering.display(metering.charge(dict(input=99, output=0, cached=0, write=0, reasoning=0),
                                                        fee["tariff"])), "0.000198")
        with patch.dict(ITEM, pricing=dict(prompt="0.00001", completion="0.00002")):
            resources.manage(self.root, ROOT, args(action="refresh", due=False))
        self.assertNotEqual(metering.rate([], config, task=task)["id"], fee["id"])
        self.assertEqual(resources.load(self.root)["changes"][0]["change"], "changed")
        report = metering.economy(task, [])
        self.assertEqual(report["totals"]["USD"], dict(estimate="0.00036", reported="0.00035"))
        self.assertEqual(report["unbilled"], 1)
        self.assertEqual(report["known_tokens"], 110)
        manual = dict(kind="price", config=metering.digest(config), tariff={"from":"2000-01-01", "until":"2099-12-31"})
        self.assertEqual(metering.rate([manual], config, task=task), manual)

    def test_offline_and_no_implicit_connections(self):
        self.assertFalse(resources.manage(self.root, ROOT, args(action="resources"))["configured"])
        report = self.prepare(offline=True, provider=[])
        self.assertEqual(report["profiles"], 0)
        self.read.assert_not_called()
        with self.assertRaises(ValueError):
            self.prepare(offline=True, replace=True)
        with patch.object(connections, "local_models", return_value=["local:1"]), patch.object(
                runtime, "describe", return_value=dict(adapter="ollama", version="0.2.0", delivery="local",
                                                        engine="test", tools=[], model="local:1")):
            self.assertEqual(self.prepare(offline=True, provider=["ollama"], replace=True)["profiles"], 1)
        self.read.assert_not_called()

    def test_short_report_keeps_winner_and_full_counts(self):
        profiles = {str(i): dict(model=str(i)) for i in range(17)}
        rows = {k: dict(comparison=dict(runtime=k, next="price")) for k in profiles if k != "16"}
        work = dict(excluded=rows, candidates={"16": dict(comparison=dict(runtime="16"))})
        full = dict(profiles=profiles, selected={"TASK": "16"}, works={"TASK": work}, revision="fixed")
        brief = selection.concise(full)
        self.assertEqual(brief["works"]["TASK"]["needs"], dict(price=16))
        self.assertIn("16", brief["profiles"])
        self.assertEqual(brief["revision"], full["revision"])
        self.assertEqual(len(full["works"]["TASK"]["excluded"]), 16)
        self.assertLess(len(brief["profiles"]), len(profiles))

    def test_local_vault_only_stores_reference(self):
        import vault
        with (patch.object(vault.sys, "platform", "linux"), patch.object(vault.sys.stdin, "isatty", return_value=True),
              patch.object(vault.sys.stderr, "isatty", return_value=True), patch.object(vault, "backend") as system,
              patch.object(vault.getpass, "getpass", return_value=SECRET)):
            system.return_value.get_password.return_value = None
            self.assertEqual(vault.prompt("openrouter", "work"), "vault:work")
            system.return_value.set_password.assert_called_once_with("JEBIGA.openrouter", "work", SECRET)
            system.return_value.get_password.return_value = SECRET
            config = dict(adapter="openrouter", credential="vault:work")
            self.assertEqual(connections.get_key(config), SECRET)
            with self.assertRaises(ValueError):
                vault.prompt("openrouter", "work")
            self.assertEqual(system.return_value.set_password.call_count, 1)

    def test_account_efforts_and_retirement(self):
        end = resources.clock() + timedelta(minutes=10)
        caps = dict(effort=dict(supported=True, low=dict(supported=True), high=dict(supported=False)),
                    server_tools=dict(supported=True, web_search=dict(supported=True)))
        rows = [dict(id="active", capabilities=caps, retires_at=end.isoformat()),
                dict(id="expired", retires_at=(end - timedelta(minutes=20)).isoformat()),
                dict(id="offline", lifecycle="retired")]
        def reply(host, path, headers=None):
            if host == "api.anthropic.com":
                return json.dumps(dict(data=rows))
            return fixture(host, path, headers)
        self.read.side_effect = reply
        with patch.dict(os.environ, {"ANTHROPIC_API_KEY": SECRET}):
            report = self.prepare(provider=["claude"])
        self.assertEqual(report["next_check"], end.isoformat())
        data = resources.load(self.root)
        self.assertEqual(data["accounts"]["claude"]["active"]["server_tools"], ["web_search"])
        self.assertEqual([(p["model"], p.get("reasoning"), p["tools"]) for p in data["profiles"].values()],
                         [("active", None, []), ("active", "low", [])])

    def test_private_lists_no_key_in_url(self):
        for vendor, host in [("claude","api.anthropic.com"), ("deepseek","api.deepseek.com"),
                             ("grok","api.grok.com"), ("gemini","generativelanguage.googleapis.com"),
                             ("qwen","dashscope-intl.aliyuncs.com")]:
            opts = {"credential": "env:" + connections.providers()[vendor]["env"]}
            if vendor == "qwen":
                opts["region"] = "singapore"
            with self.subTest(vendor=vendor), patch.object(connections, "get_key", return_value=SECRET):
                self.read.side_effect = None
                self.read.return_value = json.dumps(dict(data=[dict(id="demo")], models=[
                    dict(name="models/demo", supportedGenerationMethods=["generateContent"], thinking=True)]))
                result = catalog.account(vendor, opts, {})
                self.assertIn("demo", result)
                if vendor == "gemini":
                    self.assertTrue(result["demo"]["reasoning"])
                    self.assertNotIn("modes", result["demo"])
                self.assertEqual(self.read.call_args.args[0], host)
                self.assertNotIn(SECRET, self.read.call_args.args[1])
                self.assertIn(SECRET, str(self.read.call_args.args[2]))

    def test_router_transport(self):
        source = connections.source_file(ROOT / "adapters/openrouter.py")
        def invoke(answer):
            request = dict(api=1, action="run", id="1", model=MODEL, instructions="Роль", context="Текст", reasoning="low")
            result = StringIO()
            with (patch("http.client.HTTPSConnection") as client, patch.dict(os.environ, {"JEBIGA_API_KEY": SECRET}),
                  patch("sys.stdin", StringIO(json.dumps(request))), redirect_stdout(result)):
                response = client.return_value.getresponse.return_value
                response.status = 200
                response.read.return_value = json.dumps(answer).encode()
                exec(compile(source, "adapter.py", "exec"), {"__name__":"__main__"})
                call = client.return_value.request.call_args
                self.assertEqual(call.args[1], "/api/v1/chat/completions")
                body = json.loads(call.kwargs["body"])
                self.assertFalse(body["provider"]["allow_fallbacks"])
                self.assertEqual(body["reasoning"]["effort"], "low")
                self.assertNotIn(SECRET, result.getvalue() + call.kwargs["body"].decode())
                return json.loads(result.getvalue())
        answer = dict(model=MODEL, choices=[dict(finish_reason="stop", message=dict(role="assistant", content="OK"))],
                      usage=dict(prompt_tokens=100, completion_tokens=20, cost=0.002,
                                 prompt_tokens_details=dict(cached_tokens=20, cache_write_tokens=5),
                                 completion_tokens_details=dict(reasoning_tokens=4)))
        data = invoke(answer)["usage"]
        self.assertEqual(data["provider_usd_pico"], 2000000000)
        self.assertEqual(metering.normalize(data), dict(input=75, cached=20, write=5, output=16, reasoning=4))
        with self.assertRaises(SystemExit) as err:
            invoke(dict(answer, model="other/model"))
        self.assertEqual(err.exception.code, 46)

    def test_hr_receives_available_profiles_without_paid_calls(self):
        c = test_releases.TestReleases()
        self.addCleanup(c.doCleanups)
        c.setUp()
        c.staffed_project("contracts", "Сверить контракт", parts=("recruiting",))
        self.root = c.first.parents[1]
        self.prepare(reasoning=["low"])
        for work in ("prepare", "verify"):
            c.run_cli(c.cli, "qualify", c.first.name, "define", ROOT / "examples/model-selection" / (work + ".toml"),
                      "--catalog", c.first / "team/methods/qualification/competencies.toml")
        opts = ("--issuer", "jebiga_staffing")
        plan = json.loads((ROOT / "examples/model-selection/plan.template.json").read_text())
        plan.update(ceiling="0", currency="USD")
        path = c.home / "plan.json"
        path.write_text(json.dumps(plan))
        c.staff("plan", path, "--issuer", "jebiga_project_manager")
        result = json.loads(c.staff("match", "PREPARE", "VERIFY", *opts))
        self.assertEqual(result["registry"]["profiles"], 1)
        self.assertFalse(result["selected"])
        self.assertIn("suite", {r.get("comparison", {}).get("next")
                                for r in result["works"]["PREPARE"]["excluded"].values()})
        self.assertFalse((c.first / "runs").exists())
        self.assertEqual(next(iter(result["profiles"].values()))["model"], MODEL)
