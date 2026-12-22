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

    def build_expertise(self):
        self.run_cli(self.build, "--expertise", "0.1.0", "--output", self.out)
        return self.out / "ade-expertise-0.1.0.json"

    def test_core_examples_work_offline_and_send_distinct_instructions(self):
        archive = next(self.out.glob("ade-core-*.zip"))
        with ZipFile(archive) as bundle:
            bundle.extractall(self.home)
        unpacked = self.home / archive.stem
        self.run_cli(unpacked / "install.py", ".")
        shutil.rmtree(unpacked)
        examples = self.project / SKILL / "assets/examples"
        guide = (self.project / SKILL / "references/extensions.md").read_text()
        folder = self.project / ".ade/extensions"
        self.assertEqual(list(folder.iterdir()), [])
        topic = folder / "order_pickup.expertise"
        agent = folder / "ade_logistics.agent"
        shutil.copyfile(examples / topic.name, topic)
        self.assertIn(topic.read_text(), guide)
        self.assertIn("order_pickup", self.run_cli(self.cli, "list"))
        self.assertNotIn(agent.stem, self.run_cli(self.cli, "new"))
        self.run_cli(self.cli, "add", "ADE-001", ANALYST)
        original = self.run_cli(self.cli, "equip", "ADE-001", ANALYST, topic.stem)
        self.assertIn("Разберите один заказ", original)
        shutil.copyfile(examples / agent.name, agent)
        self.assertIn(agent.read_text(), guide)
        topic.write_text(topic.read_text().replace("Разберите", "Проверьте") +
                         '\nade_logistics = "Проверьте возврат со склада."\n')
        self.run_cli(self.cli, "extend", "ADE-001")
        self.run_cli(self.cli, "add", "ADE-001", agent.stem)
        self.run_cli(self.cli, "equip", "ADE-001", agent.stem, topic.stem, fail=True)
        self.assertEqual(self.run_cli(self.cli, "brief", "ADE-001", ANALYST), original)
        self.assertIn("ade_business_analyst, ade_logistics", self.run_cli(self.cli, "new"))
        agent.unlink()
        topic.unlink()
        self.assertNotIn("order_pickup", self.run_cli(self.cli, "list"))
        self.run_cli(self.cli, "extend", "ADE-002")
        self.run_cli(self.cli, "add", "ADE-002", ANALYST, agent.stem)
        analyst = self.run_cli(self.cli, "equip", "ADE-002", ANALYST, topic.stem)
        logistics = self.run_cli(self.cli, "equip", "ADE-002", agent.stem, topic.stem)
        self.assertIn("Проверьте один заказ", analyst)
        self.assertNotIn("возврат со склада", analyst)
        self.assertIn("Проследите путь", logistics)
        self.assertIn("возврат со склада", logistics)
        self.assertNotIn("Проверьте один заказ", logistics)

    def test_invalid_extensions_cannot_change_an_open_task(self):
        self.run_cli(ROOT / "install.py", "--core", ".")
        folder = self.project / ".ade/extensions"
        self.run_cli(self.cli, "new")
        self.run_cli(self.cli, "install-roles", self.package)
        self.run_cli(self.cli, "install-expertise", self.build_expertise())
        role = 'name = "{}"\ndescription = "Описание"\ndeveloper_instructions = "Метод"'
        method = 'name = "{}"\ndescription = "Описание"\n[instructions]\n{} = "Метод"'
        for filename, content in [
                ("ade_business_analyst.agent", role.format(ANALYST)),
                ("ade_python.agent", role.format("ade_python")),
                ("ade_other.agent", role.format("ade_typo")),
                ("bad.agent", role.format("bad")),
                ("broken.expertise", "name ="),
                ("unknown.expertise", method.format("unknown", "ade_typo")),
                ("stock_reservation.expertise", method.format("stock_reservation", ANALYST))]:
            with self.subTest(filename=filename):
                path = folder / filename
                path.write_text(content)
                self.run_cli(self.cli, "list", fail=True)
                self.run_cli(self.cli, "new", fail=True)
                self.run_cli(self.cli, "extend", "ADE-001", fail=True)
                path.unlink()
        link = folder / "ade_other.agent"
        external = self.home / "outside"
        external.write_text(role.format("ade_other"))
        link.symlink_to(external)
        self.run_cli(self.cli, "new", fail=True)
        self.assertNotIn("ade_qa", self.run_cli(self.cli, "list", "ADE-001"))
        self.assertFalse((self.first / "expertise-revision").exists())
        self.assertFalse((self.first / "extensions.json").exists())
        self.assertFalse((self.first.parent / "ADE-002").exists())

    def test_local_profiles_and_packages_do_not_shadow_each_other(self):
        self.run_cli(ROOT / "install.py", "--core", ".")
        folder = self.project / ".ade/extensions"
        local = folder / "ade_python.agent"
        local.write_text(json.loads(self.package.read_text())["roles"]["ade_python"])
        self.run_cli(self.cli, "new")
        self.run_cli(self.cli, "install-roles", self.package, fail=True)
        self.assertFalse((self.project / ".ade/catalogs").exists())
        local.unlink()
        self.run_cli(self.cli, "install-roles", self.package)
        self.run_cli(self.cli, "extend", "ADE-001", fail=True)
        self.assertIn("проект ", self.run_cli(self.cli, "list", "ADE-001"))
        self.assertNotIn("проект ", self.run_cli(self.cli, "list"))
        example = self.project / SKILL / "assets/examples/order_pickup.expertise"
        shutil.copyfile(example, folder / example.name)
        self.run_cli(self.cli, "install-expertise", self.build_expertise())
        self.run_cli(self.cli, "new")
        self.run_cli(self.cli, "add", "ADE-002", ANALYST)
        both = self.run_cli(self.cli, "equip", "ADE-002", ANALYST, "order_pickup", "stock_reservation")
        self.assertIn("order_pickup (проект ", both)
        self.assertIn("stock_reservation (0.1.0)", both)

    def test_optional_expertise_is_scoped_to_each_agent_and_task(self):
        self.run_cli(ROOT / "install.py", "--core", ".")
        package = self.build_expertise()
        self.assertNotIn("stock_reservation", self.run_cli(self.cli, "new"))
        self.run_cli(self.cli, "install-expertise", package)
        self.run_cli(self.cli, "add", "ADE-001", ANALYST)
        base = (self.first / "roles" / (ANALYST + ".toml")).read_bytes()
        equip = [self.cli, "equip", "ADE-001"]
        self.run_cli(*equip, ANALYST, "stock_reservation", fail=True)
        self.run_cli(self.cli, "extend", "ADE-001")
        self.run_cli(*equip, "ade_qa", "stock_reservation", fail=True)
        self.run_cli(*equip, ANALYST, "stock_reservation", "missing", fail=True)
        self.assertFalse((self.first / "expertise").exists())
        self.run_cli(*equip, ANALYST, "stock_reservation")
        brief = self.run_cli(*equip, ANALYST, "state_transitions", "stock_reservation")
        self.assertEqual(brief.count("Экспертиза stock_reservation"), 1)
        self.assertIn("Экспертиза state_transitions", brief)
        self.assertIn("Проследите судьбу", brief)
        self.assertNotIn("Одновременно оформите", brief)
        self.run_cli(self.cli, "install-roles", self.package)
        self.run_cli(self.cli, "extend", "ADE-001")
        self.run_cli(self.cli, "add", "ADE-001", "ade_qa", "ade_backend")
        qa = self.run_cli(*equip, "ade_qa", "stock_reservation")
        self.assertIn("Одновременно оформите", qa)
        self.assertNotIn("Проследите судьбу", qa)
        self.run_cli(*equip, "ade_backend", "stock_reservation", fail=True)
        self.run_cli(*equip, "../invalid", "stock_reservation", fail=True)
        self.assertEqual((self.first / "roles" / (ANALYST + ".toml")).read_bytes(), base)
        self.assertEqual(self.run_cli(self.cli, "brief", "ADE-001", ANALYST), brief)
        self.run_cli(self.cli, "new")
        self.run_cli(self.cli, "add", "ADE-002", ANALYST)
        self.assertNotIn("Экспертиза stock_reservation", self.run_cli(self.cli, "brief", "ADE-002", ANALYST))

    def test_expertise_release_is_pinned_and_validated(self):
        self.run_cli(ROOT / "install.py", "--core", ".")
        package = self.build_expertise()
        self.run_cli(self.cli, "install-roles", package, fail=True)
        self.run_cli(self.cli, "install-expertise", self.package, fail=True)
        self.run_cli(self.cli, "install-expertise", package)
        self.run_cli(self.cli, "new")
        data = json.loads(package.read_text())
        topics = data["expertise"]
        topics["stock_reservation"] = topics["stock_reservation"].replace("Проследите", "НОВАЯ ВЕРСИЯ")
        package.write_text(json.dumps(data))
        self.run_cli(self.cli, "install-expertise", package, fail=True)
        data["version"] = "0.2.0"
        topics["extra"] = topics["state_transitions"].replace("state_transitions", "extra")
        package.write_text(json.dumps(data))
        self.run_cli(self.cli, "install-expertise", package)
        self.run_cli(self.cli, "extend", "ADE-001")
        self.run_cli(self.cli, "new")
        for task, expected in [("ADE-001", "Проследите судьбу"), ("ADE-002", "НОВАЯ ВЕРСИЯ")]:
            self.run_cli(self.cli, "add", task, ANALYST)
            brief = self.run_cli(self.cli, "equip", task, ANALYST, "stock_reservation", "extra")
            self.assertIn(expected, brief)
            self.assertIn("Экспертиза extra (0.2.0)", brief)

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
