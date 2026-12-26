"""Подключение чатов к чистому проекту и перенос каталога без данных заказчика."""

import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import unittest
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]
SKILL = Path(".agents/skills/jebiga")
CLAUDE = Path(".claude/skills/jebiga/SKILL.md")


class ChatTests(unittest.TestCase):
    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.folder = Path(tmp.name)

    def command(self, *args, folder=None, fail=False):
        result = subprocess.run([sys.executable, *args], cwd=folder or self.folder,
                                capture_output=True, encoding="utf-8")
        self.assertEqual(result.returncode == 0, not fail, result.stderr)
        self.assertNotIn("Traceback", result.stderr)
        return result.stderr if fail else result.stdout

    def test_chat_clients_share_one_workflow(self):
        for i, flags in enumerate(([], ["--core", "--chat"], ["--no-chat"], ["--core"])):
            with self.subTest(flags=flags):
                project = self.folder / f"project {i}"
                project.mkdir()
                for _ in range(2):
                    self.command(ROOT / "install.py", project, *flags)
                for path in (CLAUDE, SKILL / "SKILL.md", SKILL / "references/session.md"):
                    self.assertEqual((project / path).is_file(), i < 2)
                    if i < 2:
                        self.assertEqual((project / path).read_bytes(), (ROOT / path).read_bytes())
                if i < 2:
                    entry = (project / CLAUDE).read_text()
                    self.assertIn(".agents/skills/jebiga/SKILL.md", entry)
                    self.assertIn("$ARGUMENTS", entry)

    def test_legacy_command_is_not_shadowed(self):
        old = self.folder / ".claude/commands/jebiga.md"
        old.parent.mkdir(parents=True)
        old.write_text("custom")
        self.assertIn("/jebiga", self.command(ROOT / "install.py", ".", fail=True))
        self.assertEqual(old.read_text(), "custom")
        self.assertFalse((self.folder / CLAUDE).exists())
        self.assertFalse((self.folder / ".agents").exists())

    def test_foreign_command_and_symlinks_are_preserved(self):
        for i, part in enumerate((".claude", ".claude/skills", ".claude/skills/jebiga", str(CLAUDE), None)):
            with self.subTest(part=part):
                project = self.folder / str(i)
                target = project / (part or CLAUDE)
                target.parent.mkdir(parents=True)
                if part:
                    target.symlink_to(self.folder / "elsewhere")
                else:
                    target.write_text("custom")
                self.assertIn("/jebiga", self.command(ROOT / "install.py", project, fail=True))
                self.assertFalse((project / ".jebiga").exists())
                self.assertFalse((project / ".agents").exists())
                self.assertFalse((self.folder / "elsewhere").exists())
                self.command(ROOT / "install.py", "--no-chat", project)
                if part:
                    self.assertTrue(target.is_symlink())
                else:
                    self.assertEqual(target.read_text(), "custom")

    def test_portable_chat_has_no_working_state(self):
        self.command(ROOT / "tools/build_release.py", "--chat", "--core", "--output", self.folder)
        core, = self.folder.glob("jebiga-core-*.zip")
        package, = self.folder.glob("jebiga-chat-*.zip")
        with ZipFile(core) as z:
            self.assertEqual(z.read(core.stem + "/LICENSE"), (ROOT / "LICENSE").read_bytes())
            self.assertFalse(any(name.endswith("/SKILL.md") for name in z.namelist()))
        with ZipFile(package) as z:
            self.assertEqual(z.read("JEBIGA/LICENSE"), (ROOT / "LICENSE").read_bytes())
            self.assertIn("JEBIGA/START.md", z.namelist())
            for example in (ROOT / "examples/handmade").iterdir():
                if example.is_file() and example.suffix in {".md", ".json", ".c", ".py"}:
                    key = "JEBIGA/" + example.relative_to(ROOT).as_posix()
                    self.assertEqual(z.read(key), example.read_bytes())
            for name in ("selection/tube.json", "selection/brief.md", "rules.md", "trials.py"):
                example = Path("examples/mobile_games") / name
                self.assertEqual(z.read("JEBIGA/" + example.as_posix()), (ROOT / example).read_bytes())
            for name in z.namelist():
                self.assertTrue(name.startswith("JEBIGA/"))
                self.assertNotIn("..", Path(name).parts)
                if name.startswith("JEBIGA/.jebiga/"):
                    self.assertIn(Path(name).parts[2], {".gitignore", "components", "catalogs",
                                                       "expertise-catalogs", "required-policy", "core"})
            z.extractall(self.folder)
        project = self.folder / "JEBIGA"

        def cli(*args):
            return self.command(SKILL / "scripts/jebiga.py", *args, folder=project)

        self.assertIsNone(json.loads(cli("language", "--prompt"))["language"])
        cli("language", "ru")
        self.assertIn("jebiga_business_analyst", cli("list"))
        self.assertIn("interview", json.loads(cli("compose", "--list"))["parts"])
        options = json.loads(cli("compose", "--list", "--part", "handmade", "--facts", "examples/handmade/input.json"))
        self.assertEqual(set(options["parts"]["handmade"]["method_options"]), {"hm_replay", "hm_walk"})
        cli("compose", "visitors", "--goal", "Выяснить причину пропусков", "--entry", "jebiga_project_manager",
            "--member", "jebiga_business_analyst", "--service", "jebiga_staffing", "--part", "coordination",
            "--part", "interview")
        self.assertIn("JEBIGA-001", cli("new", "--team", "visitors"))
        self.assertIn("visitors", cli("context", "JEBIGA-001"))
