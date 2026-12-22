"""Испытания автономного Core и двух выпусков ролей без Git."""

import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest
from zipfile import ZipFile


ROOT = Path(__file__).resolve().parents[1]
SKILL = Path(".agents/skills/ade")
ANALYST = "ade_business_analyst"


class TestReleases(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.home = Path(temp.name)
        self.project = self.home / "target project"
        self.project.mkdir()
        self.out = self.home / "dist"
        self.cli = self.project / SKILL / "scripts/ade.py"
        self.first = self.project / ".ade/tasks/ADE-001"
        self.build = ROOT / "tools/build_release.py"
        self.run_cli(self.build, "--core", "--roles", "0.1.0", "--output", self.out)
        self.package = self.out / "ade-roles-0.1.0.json"

    def run_cli(self, *args, fail=False, stdin=None):
        env = dict(os.environ, PATH=str(self.home / "empty"), ADE_HOME=str(self.home / "absent"))
        result = subprocess.run([sys.executable, *args], cwd=self.project, env=env,
                                capture_output=True, text=True, input=stdin)
        if fail:
            self.assertNotEqual(result.returncode, 0)
            self.assertNotIn("Traceback", result.stderr)
        else:
            self.assertEqual(result.returncode, 0, result.stderr)
        return result.stdout

    def test_core_archive_runs_without_source_and_keeps_project_settings(self):
        archive = next(self.out.glob("ade-core-*.zip"))
        with ZipFile(archive) as bundle:
            self.assertEqual([Path(p).stem for p in bundle.namelist() if p.endswith(".toml")], [ANALYST])
            bundle.extractall(self.home)
        unpacked = self.home / archive.stem
        instructions = self.project / "AGENTS.md"
        instructions.write_text("LOCAL")
        self.run_cli(unpacked / "install.py", ".")
        self.run_cli(unpacked / "install.py", ".")
        shutil.rmtree(unpacked)
        self.assertEqual(instructions.read_text(), "LOCAL")
        self.assertFalse((self.project / ".ade/source").exists())
        self.assertFalse((self.project / ".githooks").exists())
        start = self.run_cli(self.cli, "new")
        self.assertIn(ANALYST, start)
        self.assertNotIn("ade_qa", start)
        self.run_cli(self.cli, "add", "ADE-001", ANALYST)
        self.run_cli(self.cli, "add", "ADE-001", "ade_qa", fail=True)
        interview = self.cli.with_name("interview.py")
        self.assertIn("process", json.loads(self.run_cli(interview, "ADE-001", "profiles")))
        initial = json.loads(self.run_cli(interview, "ADE-001"))
        batch = dict(version=0, method=initial["method"], changes=[dict(op="profile", name="process")])
        saved = self.run_cli(interview, "ADE-001", "record", stdin=json.dumps(batch))
        self.run_cli(self.cli, "install-roles", self.package)
        self.assertNotIn("ade_qa", self.run_cli(self.cli, "list", "ADE-001"))
        self.run_cli(self.cli, "extend", "ADE-001")
        self.run_cli(self.cli, "add", "ADE-001", "ade_qa")
        self.assertEqual({p.stem for p in (self.first / "roles").iterdir()}, {ANALYST, "ade_qa"})
        self.assertEqual(self.run_cli(interview, "ADE-001"), saved)

    def test_upgrade_adds_roles_without_replacing_existing_task_profiles(self):
        self.run_cli(ROOT / "install.py", "--core", ".")
        self.run_cli(self.cli, "install-roles", self.package)
        self.run_cli(self.cli, "install-roles", self.package)
        self.run_cli(self.cli, "new")
        origin = json.loads(self.package.read_text())
        old = origin["roles"]["ade_python"]
        origin["version"] = "0.10.0"
        origin["roles"]["ade_python"] = old + "\n# Новая редакция\n"
        origin["roles"]["ade_extra"] = old.replace("ade_python", "ade_extra")
        self.package.write_text(json.dumps(origin))
        self.run_cli(self.cli, "install-roles", self.package)
        self.assertNotIn("ade_extra", self.run_cli(self.cli, "list", "ADE-001"))
        self.assertIn("ade_extra", self.run_cli(self.cli, "new"))
        self.run_cli(self.cli, "extend", "ADE-001")
        for number in ("ADE-001", "ADE-002"):
            self.run_cli(self.cli, "add", number, "ade_extra", "ade_python")
        self.assertEqual((self.first / "roles/ade_python.toml").read_text(), old)
        self.assertEqual((self.first.parent / "ADE-002/roles/ade_python.toml").read_text(),
                         origin["roles"]["ade_python"])
        self.run_cli(self.cli, "new", "--local-roles", fail=True)
        self.run_cli(ROOT / "install.py", ".", fail=True)

    def test_rejected_packages_leave_active_catalog_intact(self):
        self.run_cli(ROOT / "install.py", "--core", ".")
        self.run_cli(self.cli, "install-roles", self.package)
        expected = self.run_cli(self.cli, "list")
        package = json.loads(self.package.read_text())
        roles = package["roles"]
        changed = dict(roles, ade_qa=roles["ade_qa"] + "\n# Изменение\n")
        for edits in (dict(format="ade-roles/2"), dict(version="../unsafe"), dict(version="0.0.1"),
                      dict(roles=changed), dict(version="0.2.0", roles=dict(roles, ade_qa="invalid")),
                      dict(version="0.2.0", roles={"ade_qa": roles["ade_qa"]}),
                      dict(version="0.2.0", roles=dict(roles, ade_business_analyst="invalid"))):
            self.package.write_text(json.dumps({**package, **edits}))
            self.run_cli(self.cli, "install-roles", self.package, fail=True)
        self.assertEqual(self.run_cli(self.cli, "list"), expected)
        self.assertEqual([p.name for p in (self.project / ".ade/catalogs").iterdir()], ["0.1.0.json"])
