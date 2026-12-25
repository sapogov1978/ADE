"""Проверка поставки и сборки команд в чистом проекте без Git."""

import json
import shutil
import subprocess
import tomllib
import unittest

import test_releases


class TestComposition(unittest.TestCase):
    def setUp(self):
        self.case = case = test_releases.TestReleases()
        self.addCleanup(case.doCleanups)
        case.setUp()
        case.run_cli(test_releases.ROOT / "install.py", "--core", "--module", case.module, ".")
        self.state = case.project / ".jebiga"
        shutil.copytree(case.components, self.state / "components")

    def cli(self, *args, **kwargs):
        return self.case.run_cli(self.case.cli, *args, **kwargs)

    def test_team_can_compare_methods_before_assembly(self):
        root = self.state / "components"
        summary = json.loads(self.cli("compose", "--list"))
        self.assertNotIn("method_options", summary["parts"]["marketing"])
        # Каталог произвольного компонента также доступен до создания команды.
        folder = root / "fieldwork"
        (root / "marketing").rename(folder)
        manifest = folder / "component.toml"
        manifest.write_text(manifest.read_text().replace('name = "marketing"', 'name = "fieldwork"'))
        command = ("compose", "--list", "--part", "fieldwork", "--from", root)
        result = json.loads(self.cli(*command))
        self.assertEqual(set(result["parts"]), {"fieldwork"})
        part = result["parts"]["fieldwork"]
        self.assertEqual(sorted(part["method_options"]), part["optional_methods"])
        for name, option in part["method_options"].items():
            card = folder / "methods/marketing" / (name + ".methodology")
            item = tomllib.loads(card.read_text())
            for key in ("title", "when", "exclude", "output", "required", "version"):
                self.assertEqual(option[key], item[key])
            for key in ("inputs", "limits"):
                self.assertEqual(option[key], item["practice"][key])
            self.assertNotIn(item["practice"]["pass"], str(option))
        self.assertFalse(list(self.state.glob("teams/*")))
        self.cli(*command, "--pick", "fieldwork.stage_funnel", fail=True)
        self.cli(*command, "--part", "fieldwork", fail=True)
        self.cli("compose", "--list", "--part", "../fieldwork", fail=True)
        self.cli("compose", "--list", "--part", "absent", fail=True)

    def test_no_team_in_distribution(self):
        repo = test_releases.ROOT
        if (repo / ".git").exists():
            paths = subprocess.check_output(
                ["git", "ls-files", "--", "teams/default", "*.team", "*.workflow"], cwd=repo, text=True
            )
            self.assertEqual(paths, "")
        else:
            self.assertFalse((repo / "teams/default").exists())
            self.assertEqual(list((repo / "teams").rglob("*.team")), [])
        self.assertFalse((self.state / "components/default").exists())
        self.assertEqual(list((self.state / "components").rglob("*.team")), [])
        self.assertEqual(list((self.state / "components").rglob("*.workflow")), [])
        self.assertIn("Каталог пуст.", self.cli("list"))
        catalog = json.loads(self.cli("compose", "--list"))
        self.assertIn("interview", catalog["parts"])
        self.assertIn("presentation", catalog["publications"])
        self.cli(
            "compose", "missing", "--goal", "Проверить текст", "--entry", "jebiga_technical_writer", fail=True
        )
        self.assertFalse((self.state / "teams/missing").exists())

    def test_same_project_separate_goals_no_default(self):
        self.cli("install-roles", self.case.package)
        for number, name, goal, role, options in (
            (1, "guide", "Описать маршрут по выставке", "jebiga_technical_writer", []),
            (2, "check", "Проверить план выставки", "jebiga_qa", ["--publication", "presentation"]),
        ):
            result = json.loads(self.cli("compose", name, "--goal", goal, "--entry", role, *options))
            self.assertEqual(result["participants"], [role])
            self.assertEqual(result["parts"], [])
            self.cli("new", "--team", name)
            task = self.state / f"tasks/JEBIGA-{number:03d}"
            self.assertEqual([p.stem for p in (task / "roles").iterdir()], [role])
            self.assertFalse((task / "team/tools").exists())
            self.assertIn(goal, self.cli("context", task.name))
            self.assertEqual(list(json.loads(self.cli("plan", task.name, "formats"))), options[1:])
        self.cli("new")
        self.assertFalse((self.state / "tasks/JEBIGA-003/team").exists())

    def test_check_requirements_before_installing(self):
        self.cli("install-roles", self.case.package)
        args = ("compose", "study", "--goal", "Уточнить задачу", "--entry", "jebiga_qa")
        self.cli(*args, "--part", "interview", "--service", "jebiga_staffing", fail=True)
        self.cli(*args, "--part", "coordination", fail=True)
        self.cli(*args, "--publication", "../presentation", fail=True)
        self.cli(*args, "--publication", "offer", "--publication", "offer", fail=True)
        part = self.state / "components/loop"
        part.mkdir()
        (part / "component.toml").write_text(
            'name="loop"\ndescription="Цикл"\ninstructions="Проверка"\nneeds=["loop"]\n'
        )
        self.cli(*args, "--part", "loop", fail=True)
        self.assertFalse((self.state / "teams/study").exists())
        result = json.loads(
            self.cli(
                *args, "--service", "jebiga_staffing", "--part", "planning", "--publication", "business_plan"
            )
        )
        self.assertEqual(result["parts"], ["qualification", "audit", "planning"])
        self.cli("new", "--team", "study")
        self.assertFalse((self.case.first / "team/methods/interview").exists())
        self.assertEqual(list(json.loads(self.cli("plan", "JEBIGA-001", "formats"))), ["business_plan"])
