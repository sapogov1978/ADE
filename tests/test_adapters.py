"""Установка адаптеров проекта и проверка примеров из руководства без сети."""

import json
import os
from pathlib import Path
import re
import shlex
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch
from zipfile import ZipFile


ROOT = Path(__file__).resolve().parents[1]
SKILL = Path(".agents/skills/jebiga")
KEY = "temporary-offline-value"


class AdapterTests(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.home = Path(directory.name)
        self.project = self.home / "example project"
        self.project.mkdir()
        self.state = self.project / ".jebiga"
        self.cli = self.project / SKILL / "scripts/jebiga.py"
        self.env = dict(PATH="", HOME=str(self.home))
        self.command("--core", ".", cli=ROOT / "install.py")
        self.source = self.project / "counter.py"
        self.installed = self.state / "extensions/counter.adapter"
        self.create = ("add", "reader", "--adapter", "counter", "--model", "demo")
        self.run_role = ("run", "JEBIGA-001", "jebiga_reader", "--runtime", "reader")

    def command(self, *args, cli=None, error=False, stdin=""):
        result = subprocess.run([sys.executable, cli or self.cli, *args], cwd=self.project, env=self.env,
                                capture_output=True, text=True, input=stdin, timeout=20)
        self.assertNotIn("Traceback", result.stderr)
        self.assertNotIn(KEY, result.stdout + result.stderr)
        self.assertEqual(bool(result.returncode), error, result.stderr or result.stdout)
        return result.stderr if error else result.stdout

    def rt(self, *args, error=False):
        result = self.command("runtime", *args, error=error)
        return result if error else json.loads(result)

    def start(self):
        (self.state / "extensions/jebiga_reader.agent").write_text(
            'name="jebiga_reader"\ndescription="Читатель"\ndeveloper_instructions="Проверьте текст."')
        self.command("new", "--no-team")
        self.command("add", "JEBIGA-001", "jebiga_reader")

    def test_guide_from_standalone_archive(self):
        self.command("--core", "--output", self.home, cli=ROOT / "tools/build_release.py")
        archive = next(self.home.glob("jebiga-core-*.zip"))
        with ZipFile(archive) as bundle:
            bundle.extractall(self.home)
        self.project = self.home / "archive"
        self.project.mkdir()
        self.cli = self.project / SKILL / "scripts/jebiga.py"
        self.command(".", cli=self.home / archive.stem / "install.py")
        guide = (self.project / SKILL / "references/adapters.md").read_text()
        blocks = re.findall(r"```sh\n(.*?)```", guide, re.S)
        self.assertEqual(len(blocks), 6)
        for line in "\n".join(blocks[:3]).splitlines():
            if line.startswith("python3"):
                self.command(*shlex.split(line)[2:])
        role = blocks[3].split("<<'TOML'\n")[1].split("\nTOML")[0]
        (self.project / ".jebiga/extensions/jebiga_reader.agent").write_text(role)
        for line in blocks[3].splitlines():
            if line.startswith("python3"):
                self.command(*shlex.split(line)[2:])
        last = shlex.split(blocks[3].splitlines()[-1])
        row = json.loads(self.command(*last[5:], stdin=last[1]))
        self.assertEqual(row["result"], "Количество слов — 3.")
        self.assertEqual(row["usage"], {"words": 3})
        self.assertEqual(row["runtime"]["project_adapter"], "counter")
        self.assertFalse((self.state / "extensions/counter.adapter").exists())

    def test_install_and_discover_do_not_run_code_or_expose_it(self):
        self.rt("init", "counter")
        self.rt("init", "counter", error=True)
        self.source.write_text('from pathlib import Path\n(Path.home()/"executed").touch()\n' + self.source.read_text())
        installed = self.rt("install", self.source)
        self.source.unlink()
        result = self.rt("discover", "--provider", "counter")
        self.assertNotIn("executed", str(result))
        item = result["providers"]["counter"]
        self.assertEqual((item["origin"], item["version"], item["sha256"]),
                         ("project", "0.1.0", installed["sha256"]))
        self.assertFalse((self.home / "executed").exists())
        self.rt(*self.create)
        self.assertTrue((self.home / "executed").exists())
        self.rt("check", "reader")
        self.rt("add", "second", "--adapter", "counter", "--model", "demo")
        self.assertEqual(len(self.rt("list")), 2)

    def test_update_uninstall_and_preservation(self):
        self.start()
        self.rt("init", "counter")
        self.rt("install", self.source)
        self.rt(*self.create)
        self.source.write_text(self.source.read_text().replace("0.1.0", "0.2.0"))
        self.rt("install", self.source, error=True)
        self.assertEqual(self.rt("check", "reader")["profile"]["version"], "0.1.0")
        self.rt("install", self.source, "--replace")
        self.assertEqual(self.rt("discover")["invalid_profiles"], ["reader"])
        self.assertTrue(self.rt("list")[0]["blocked"])
        self.command(*self.run_role, stdin="Пример", error=True)
        self.rt(*self.create, "--replace")
        receipt = json.loads(self.command(*self.run_role, stdin="Пример"))
        self.assertEqual(receipt["runtime"]["version"], "0.2.0")
        self.rt("uninstall", "counter")
        self.assertTrue(self.source.is_file())
        self.assertTrue((self.state / "runtimes/reader.json").is_file())
        self.assertEqual(len(list((self.state / "tasks/JEBIGA-001/runs").glob("*.json"))), 1)
        self.assertNotIn("counter", self.rt("discover")["providers"])
        self.rt("check", "reader", error=True)
        self.rt("install", self.source)
        self.assertTrue(self.rt("check", "reader")["available"])

    def test_bad_files_reserved_names_and_corruption(self):
        for name in ("../escape", "broken.name", "grok"):
            self.rt("init", name, error=True)
            self.rt("uninstall", name, error=True)
        for code in ("ADAPTER = 'grok'", "ADAPTER = '../other'", "ADAPTER = str(2)", "ADAPTER = (",
                     "ADAPTER = 'test'\nADAPTER = 'other'", "ADAPTER = 'counter'\nVERSION = 'bad'"):
            self.source.write_text(code + '\nVERSION = "0.1.0"')
            self.rt("install", self.source, "--replace", error=True)
        self.source.unlink()
        self.rt("init", "counter")
        link = self.project / "link.py"
        link.symlink_to(self.source)
        self.rt("install", link, error=True)
        self.installed.symlink_to(self.source)
        self.rt("install", self.source, "--replace", error=True)
        self.installed.unlink()
        self.rt("install", self.source)
        self.rt(*self.create)
        self.installed.write_text(self.installed.read_text().replace("word-count-1", "other"))
        self.assertEqual(self.rt("discover")["invalid_adapters"], ["counter"])
        self.rt("discover", "--provider", "counter", error=True)
        self.rt(*self.create, "--replace", error=True)
        self.rt("check", "reader", error=True)
        collision = self.state / "extensions/grok.adapter"
        collision.write_text("invalid")
        found = self.rt("discover", "--provider", "grok")
        self.assertEqual(found["providers"]["grok"]["origin"], "core")
        self.assertIn("grok", found["invalid_adapters"])
        self.rt("uninstall", "grok", error=True)
        self.assertTrue(collision.is_file())

    def test_metadata_must_match_the_installed_adapter(self):
        self.rt("init", "counter")
        template = self.source.read_text()
        for old, new in (("adapter=ADAPTER", 'adapter="grok"'), ("version=VERSION", 'version="0.2.0"')):
            self.source.write_text(template.replace(old, new))
            self.rt("install", self.source, "--replace")
            self.rt(*self.create, error=True)
        self.assertFalse((self.state / "runtimes/reader.json").exists())
        self.source.write_text(template)
        self.rt("install", self.source, "--replace", "--api-key")
        self.assertIn("delivery=external", self.rt(*self.create, "--allow-external", error=True))

    def test_external_adapter_needs_explicit_permission_and_dedicated_key(self):
        self.start()
        self.rt("init", "counter")
        code = self.source.read_text().replace('delivery="local"', 'delivery="external"')
        code = code.replace('    words =', '''    import os
    assert os.environ["JEBIGA_API_KEY"]
    assert not {"JEBIGA_COUNTER_API_KEY", "XAI_API_KEY"} & os.environ.keys()
    words =''').replace('    info = describe', '''    import os
    if request["action"] == "describe":
        assert "JEBIGA_API_KEY" not in os.environ
    info = describe''')
        self.source.write_text(code)
        self.rt("install", self.source)
        self.rt(*self.create, "--allow-external", "--credential", "env:JEBIGA_COUNTER_API_KEY", error=True)
        self.rt("install", self.source, "--api-key", "--replace")
        self.rt(*self.create, error=True)
        for ref in ["env:XAI_API_KEY", "env:OTHER_API_KEY", KEY]:
            self.rt(*self.create, "--allow-external", "--credential", ref, error=True)
        self.rt(*self.create, "--allow-external")
        self.assertIn("JEBIGA_COUNTER_API_KEY", self.rt("check", "reader", error=True))
        self.env.update(JEBIGA_COUNTER_API_KEY=KEY, XAI_API_KEY="irrelevant")
        self.assertTrue(self.rt("check", "reader")["available"])
        row = json.loads(self.command(*self.run_role, stdin="Раз два"))
        self.assertEqual(row["runtime"]["credential"], "env:JEBIGA_COUNTER_API_KEY")
        self.assertEqual(row["usage"]["words"], 2)
        self.rt("install", self.source, "--replace")
        self.command(*self.run_role, stdin="Раз", error=True)
        self.source.write_text(code.replace('result=f"Количество слов — {words}."', 'result=os.environ["JEBIGA_API_KEY"]'))
        self.rt("install", self.source, "--api-key", "--replace")
        self.rt(*self.create, "--allow-external", "--replace")
        self.assertIn("ключ API", self.command(*self.run_role, stdin="Раз", error=True))
        for item in self.state.rglob("*"):
            if item.is_file():
                self.assertNotIn(KEY.encode(), item.read_bytes())

    def test_api_example_uses_only_test_transport(self):
        guide = (self.project / SKILL / "references/adapters.md").read_text()
        snippet = re.search(r"```python\n(.*?)```", guide, re.S)[1]
        self.rt("init", "atlas")
        path = self.project / "atlas.py"
        code = path.read_text()
        code = code[:code.index("def describe")] + snippet + "\n\ndef main()" + code.split("def main()")[1]
        path.write_text(code)
        self.env["JEBIGA_ATLAS_API_KEY"] = KEY
        for line in re.findall(r"```sh\n(.*?)```", guide, re.S)[4].splitlines():
            self.command(*shlex.split(line)[2:])
        namespace = {"__name__": "test"}
        exec(compile(code, str(path), "exec"), namespace)
        request = dict(model="text-v1", id="trial", instructions="Роль", context="Пример")
        with patch("http.client.HTTPSConnection") as client, patch.dict(os.environ, {"JEBIGA_API_KEY": KEY}, clear=True):
            response = client.return_value.getresponse.return_value
            response.status = 200
            response.read.return_value = b'{"model":"text-v1","completed":true,"text":"OK"}'
            self.assertEqual(namespace["run"](request)["result"], "OK")
            headers = client.return_value.request.call_args.kwargs["headers"]
            self.assertEqual(headers["Authorization"], "Bearer " + KEY)
            self.assertNotIn(KEY, str(client.return_value.request.call_args.kwargs["body"]))
            os.environ["JEBIGA_API_KEY"] = KEY
            response.status = 302
            with self.assertRaises(SystemExit):
                namespace["run"](request)
