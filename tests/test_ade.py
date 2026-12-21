import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import tomllib
import unittest

ROOT = Path(__file__).resolve().parents[1]
SKILL = Path(".agents/skills/ade")


class TestADE(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.repo = Path(temp.name) / "role catalog"
        self.project = Path(temp.name) / "consumer"
        self.project.mkdir()
        self.runner = self.project / SKILL / "scripts/ade.py"
        self.first = self.project / ".ade/tasks/ADE-001"
        shutil.copytree(ROOT / SKILL, self.repo / SKILL)
        shutil.copytree(ROOT / "roles", self.repo / "roles")
        shutil.copyfile(ROOT / "install.py", self.repo / "install.py")
        self.git("init", "-q")
        self.commit()
        self.call("git", "-C", self.project, "init", "-q")

    def call(self, *args, fail=False):
        env = {k: v for k, v in os.environ.items() if k != "ADE_HOME" and not k.startswith("GIT_")}
        result = subprocess.run(args, capture_output=True, text=True, env=env, cwd=self.project)
        if fail:
            self.assertNotEqual(result.returncode, 0)
            self.assertNotIn("Traceback", result.stderr)
        else:
            self.assertEqual(result.returncode, 0, result.stderr)
        return result.stdout

    def git(self, *args):
        return self.call("git", "-C", self.repo, *args)

    def commit(self):
        self.git("add", ".")
        self.git("-c", "user.name=Test", "-c", "user.email=test@example.invalid",
                 "-c", "commit.gpgsign=false", "commit", "-qm", "test")

    def install(self, **kwargs):
        return self.call(sys.executable, self.repo / "install.py", self.project, **kwargs)

    def ade(self, *args, **kwargs):
        return self.call(sys.executable, self.runner, *args, **kwargs)

    def test_minimal_install_and_task_isolation(self):
        instructions = self.project / "AGENTS.md"
        instructions.write_text("LOCAL")
        native = self.project / ".codex/agents/local.toml"
        native.parent.mkdir(parents=True)
        native.write_text("LOCAL")
        self.install()
        self.install()
        self.assertFalse(list((self.project / SKILL).rglob("*.toml")))
        self.assertEqual(instructions.read_text(), "LOCAL")
        self.assertEqual(native.read_text(), "LOCAL")
        self.assertIn("ade_qa", self.ade("new"))
        self.assertFalse(list((self.first / "roles").iterdir()))
        self.ade("add", "ADE-001", "ade_python", "ade_frontend")
        self.ade("add", "ADE-001", "ade_python")
        self.assertEqual({p.stem for p in (self.first / "roles").iterdir()}, {"ade_python", "ade_frontend"})
        self.assertIn("ADE-002", self.ade("new"))
        self.assertFalse(list((self.first.parent / "ADE-002/roles").iterdir()))
        self.assertNotIn(".ade/", self.call("git", "status", "--porcelain", "-uall"))

    def test_catalog_expansion_and_pinning(self):
        self.install()
        self.ade("new")
        original = self.repo / "roles/engineering/ade_python.toml"
        previous = original.read_bytes()
        new = self.repo / "roles/new_area/ade_example.toml"
        new.parent.mkdir()
        new.write_text(original.read_text().replace("ade_python", "ade_example"))
        original.write_text(original.read_text().replace("Разработчик Python", "Python 3"))
        self.commit()
        self.assertNotIn("ade_example", self.ade("list", "ADE-001"))
        self.ade("add", "ADE-001", "ade_example", fail=True)
        self.ade("add", "ADE-001", "ade_python")
        self.assertEqual((self.first / "roles/ade_python.toml").read_bytes(), previous)
        self.assertIn("ade_example", self.ade("new"))
        self.ade("add", "ADE-002", "ade_example")
        self.assertEqual((self.first.parent / "ADE-002/roles/ade_example.toml").read_bytes(), new.read_bytes())

    def test_conflicts_and_invalid_input(self):
        self.install()
        self.ade("new")
        self.ade("add", "ADE-001", "ade_qa", "../unknown", fail=True)
        self.ade("add", "../ADE-001", "ade_qa", fail=True)
        self.assertFalse(list((self.first / "roles").iterdir()))
        local = self.first / "roles/ade_qa.toml"
        local.write_text("LOCAL")
        self.ade("add", "ADE-001", "ade_qa", fail=True)
        self.assertEqual(local.read_text(), "LOCAL")
        self.runner.write_text("LOCAL")
        self.install(fail=True)
        self.assertEqual(self.runner.read_text(), "LOCAL")

    def test_reject_redirects(self):
        external = self.project.parent / "external"
        external.mkdir()
        link = self.project / ".ade"
        link.symlink_to(external, target_is_directory=True)
        self.install(fail=True)
        link.unlink()
        self.install()
        self.ade("new")
        folder = self.first / "roles"
        folder.rmdir()
        folder.symlink_to(external, target_is_directory=True)
        self.ade("add", "ADE-001", "ade_security", fail=True)
        self.assertFalse(list(external.iterdir()))

    def test_all_profiles(self):
        self.install()
        self.ade("new")
        files = list((self.repo / "roles").rglob("*.toml"))
        self.ade("add", "ADE-001", *(path.stem for path in files))
        for path in files:
            data = tomllib.loads(path.read_text())
            self.assertEqual(path.stem, data["name"])
            self.assertEqual((self.first / "roles" / path.name).read_bytes(), path.read_bytes())

    def test_duplicate_role(self):
        self.install()
        shutil.copy(self.repo / "roles/quality/ade_qa.toml", self.repo / "roles/services")
        self.commit()
        self.ade("new", fail=True)
        self.assertFalse(self.first.exists())


if __name__ == "__main__":
    unittest.main()
