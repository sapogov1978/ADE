"""Проверить связи методик, профилей, ролей, исходных данных и версий."""

from pathlib import Path
import subprocess
import sys
import tomllib
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import check_methods


def read(path):
    return tomllib.loads(path.read_text(encoding="utf-8"))


class EngineeringCatalogTests(unittest.TestCase):
    def test_each_specialty_has_a_qualified_path_to_independent_review(self):
        catalog = check_methods.packages()
        skills = {p.stem: read(p).get("capabilities", {}) for p in (ROOT / "roles").rglob("*.toml")}

        def candidates(job, method):
            check_methods.practice.bind(job, [method])
            return {role for role, levels in skills.items()
                    if all(levels.get(key, 0) >= level for key, level in job["required"].items())}

        found = set()
        for section, _ in check_methods.engineering_sections():
            folder = ROOT / "components" / section
            part = read(folder / "component.toml")
            for name, paths in part["optional_methods"].items():
                with self.subTest(method=name):
                    self.assertNotIn(name, found)
                    found.add(name)
                    method = catalog[name]
                    self.assertEqual(method["domain"], "engineering")
                    author, reviewer = [read(folder / file) for file in paths if file.endswith(".toml")]
                    self.assertEqual(author["review_work"], reviewer["task"])
                    self.assertEqual(author["methods"], [name])
                    self.assertEqual(reviewer["methods"], [name])
                    if method.get("calculation_required"):
                        self.assertIn("calculation_review", reviewer["access"])
                    self.assertGreaterEqual(reviewer["required"][method["practice"]["skill"]], 3)
                    writers, reviewers = candidates(author, method), candidates(reviewer, method)
                    self.assertTrue(any(a != b for a in writers for b in reviewers), (writers, reviewers))
        self.assertEqual(found, {k for k, m in catalog.items() if m.get("domain") == "engineering"})
        for name, section in read(ROOT / "components/engineering/component.toml")["method_routes"].items():
            self.assertIn(name, read(ROOT / "components" / section / "component.toml")["optional_methods"])

    def test_contact_examples(self):
        script = ROOT / "examples/mobile_games/check.py"
        result = subprocess.run([sys.executable, "-I", str(script)], check=True, text=True, capture_output=True)
        self.assertEqual(len(result.stdout.splitlines()), 6)
        self.assertIn("moving [5, 2, 4]", result.stdout)
        self.assertIn("leaving [3, 4, 5]", result.stdout)
