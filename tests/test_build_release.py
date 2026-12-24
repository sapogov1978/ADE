"""Проверка хранения промежуточных сборок в отдельной копии проекта."""

import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class TestBuildRelease(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        for folder in (".agents/skills/jebiga", "roles", "expertise", "adapters", "components"):
            shutil.copytree(ROOT / folder, self.root / folder, ignore=shutil.ignore_patterns("__pycache__"))
        for file in ("tools/build_release.py", "install.py", "docs/core.md", "LICENSE"):
            (self.root / file).parent.mkdir(exist_ok=True)
            shutil.copyfile(ROOT / file, self.root / file)
        self.dist = self.root / "dist"
        self.dist.mkdir()

    def build(self, *args, fail=False):
        result = subprocess.run([sys.executable, "tools/build_release.py", *args], cwd=self.root,
                                capture_output=True, text=True, check=False)
        if fail:
            self.assertNotEqual(result.returncode, 0)
            self.assertNotIn("Traceback", result.stderr)
            self.assertFalse(result.stdout)
        else:
            self.assertEqual(result.returncode, 0, result.stderr)
        return result

    def test_latest_numeric_version_of_each_requested_component(self):
        self.build("--roles", "0.9.9", "--expertise", "1.0.0", "--components", "0.1.0")
        self.build("--roles", "0.10.0", "--components", "0.1.1", "--output", "dist")
        self.build("--roles", "0.10.0")
        expected = {"jebiga-roles-0.10.0.json", "jebiga-expertise-1.0.0.json", "jebiga-components-0.1.1.zip"}
        self.assertEqual({p.name for p in self.dist.iterdir()}, expected)
        error = self.build("--roles", "0.9.10", fail=True)
        self.assertIn("--output", error.stderr)
        self.assertEqual({p.name for p in self.dist.iterdir()}, expected)

    def test_ignored_files_and_other_adapters_are_preserved(self):
        keep = ["jebiga-core-0.0.1.zip.bak", "jebiga-roles-0.1.json", "jebiga-roles-other-1.0.0.json",
                "jebiga-adapter-ollama-0.0.1.py", "notes.md", "plan-example/report.pdf"]
        for name in keep:
            path = self.dist / name
            path.parent.mkdir(exist_ok=True)
            path.write_text("keep")
        (self.dist / "jebiga-core-0.0.2.zip").mkdir()
        link = self.dist / "jebiga-core-0.0.3.zip"
        link.symlink_to("notes.md")
        old = ["jebiga-adapter-codex-0.0.1.py", "jebiga-core-0.0.1.zip", "jebiga-management-0.0.1.zip"]
        for name in old:
            (self.dist / name).write_bytes(b"old")
        self.build("--core", "--module", "management", "--adapter", "codex", "--agent", "jebiga_qa")
        for name in old:
            self.assertFalse((self.dist / name).exists())
        for name in keep:
            self.assertEqual((self.dist / name).read_text(), "keep")
        self.assertTrue(link.is_symlink())
        self.assertTrue((self.dist / "jebiga-core-0.0.2.zip").is_dir())
        self.assertTrue((self.dist / "jebiga_qa.agent").is_file())

    def test_failed_batch_keeps_previous_files(self):
        self.build("--roles", "1.0.0", "--expertise", "2.0.0")
        before = {p.name: p.read_bytes() for p in self.dist.iterdir()}
        self.build("--roles", "1.1.0", "--adapter", "absent", fail=True)
        self.build("--roles", "1.1.0", "--expertise", "1.0.0", fail=True)
        self.assertEqual({p.name: p.read_bytes() for p in self.dist.iterdir()}, before)

    def test_other_output_directory_keeps_history(self):
        for version in ("1.1.0", "1.0.0", "1.2.0"):
            self.build("--roles", version, "--output", "archive")
        self.assertEqual(len(list((self.root / "archive").glob("jebiga-roles-*.json"))), 3)
        self.assertFalse(list(self.dist.iterdir()))
