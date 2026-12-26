"""Проверить подключение Handmade, подбор, обучение и независимые учебные примеры."""

from importlib.util import module_from_spec, spec_from_file_location
from itertools import product
import json
import os
import shutil
import subprocess
import tempfile
from pathlib import Path
import sys
import tomllib
import unittest

import test_releases

ROOT = test_releases.ROOT
sys.path.insert(0, str(ROOT / "tools"))
import check_methods

PART = ROOT / "components/handmade"
EXAMPLE = ROOT / "examples/handmade"
HR = "jebiga_staffing"
spec = spec_from_file_location("handmade_lab", EXAMPLE / "lab.py")
lab = module_from_spec(spec)
sys.modules[spec.name] = lab
spec.loader.exec_module(lab)


def read(file):
    return tomllib.loads(file.read_text(encoding="utf-8"))


class HandmadeCatalog(unittest.TestCase):
    def test_materials_and_role_boundaries(self):
        part = read(PART / "component.toml")
        methods = part["optional_methods"]
        profiles = {p.stem: read(p)["capabilities"] for p in (ROOT / "roles").rglob("*.toml")
                    if "capabilities" in read(p)}
        pages = dict(check_methods.handmade_guides(check_methods.packages()))
        self.assertEqual({f.stem for f in pages}, set(methods))
        self.assertEqual(len(pages), 6)
        for name, files in methods.items():
            with self.subTest(name=name):
                item, author, peer = (read(PART / f) for f in files)
                path = ROOT / f"docs/engineering/handmade/{name}.md"
                self.assertEqual(path.read_text(encoding="utf-8"), pages[path])
                skill = item["practice"]["skill"]
                topic = read(ROOT / f"expertise/{name}.toml")
                self.assertEqual(topic["develops"], [skill])
                self.assertEqual(author["review_work"], peer["task"])
                self.assertEqual(len(item["practice"]["steps"]), 5)
                self.assertTrue(item["practice"]["source_focus"])
                self.assertEqual(bool(item.get("calculation_required")),
                                 "calculation_review" in peer.get("access", []))
                for role in topic["instructions"]:
                    caps = profiles[role]
                    if caps.get(skill, 0) == 3:
                        self.assertTrue(any(caps.get(k, 0) < v for k, v in author["required"].items()))
                        self.assertTrue(all(caps.get(k, 0) >= v for k, v in peer["required"].items()))
                    else:
                        self.assertTrue(all(caps.get(k, 0) >= v for k, v in author["required"].items() if k != skill))
                for ref in check_methods.practice.sources(item):
                    self.assertIn(ref["url"], pages[path])

    def test_seam_and_replay(self):
        for start, end in product(range(360), repeat=2):
            state = lab.State(start)
            value = lab.input_step(state, "touch", end).angle
            self.assertEqual(value, lab.direction_probe(start, end))
        start = lab.State(359)
        events = [(8, 0, "touch", 1), (8, 1, "release", 0)]
        expected = lab.replay(start, events)
        self.assertEqual(lab.replay(start, events), expected)
        self.assertEqual(expected[-1][1], lab.State(1))
        actual = lab.replay(start, events, broken=True)
        self.assertEqual(lab.first_difference(expected, actual), ((8, 0), lab.State(1, True), lab.State(356, True)))
        with self.assertRaises(ValueError):
            lab.replay(start, events[::-1])

    def test_difference_against_intersections(self):
        boxes = [(x, y, x+w, y+h) for x, y, w, h in product(range(-1, 2), range(-1, 2), (1, 2), (1, 2))]
        for a, b in product(boxes, repeat=2):
            self.assertEqual(lab.minkowski(a, b), lab.intersection(a, b))
            self.assertEqual(lab.minkowski(b, a), lab.intersection(a, b))
        with self.assertRaises(ValueError):
            lab.minkowski((0, 0, 0, 1), boxes[0])

    @unittest.skipUnless(os.name == "posix" and shutil.which("cc"), "Для опыта на C нужен компилятор в POSIX")
    def test_four_passes_on_identical_inputs(self):
        with tempfile.TemporaryDirectory() as tmp:
            exe = Path(tmp) / "layout"
            subprocess.run(["cc", "-std=c11", "-O2", str(EXAMPLE / "layout.c"), "-o", str(exe)], check=True)
            result = subprocess.run([str(exe)], capture_output=True, text=True, check=True)
        head, *rows = result.stdout.splitlines()
        self.assertIn("records=65536", head)
        variants = {"rows_call", "rows_tag", "arrays_call", "arrays_tag"}
        self.assertEqual(len(rows), 12 * len(variants))
        observed = set()
        for line in rows:
            series, name, duration = line.split()
            self.assertGreater(int(duration), 0)
            observed.add((int(series), name))
        self.assertEqual(observed, set(product(range(12), variants)))

    def test_cost_and_change_boundaries(self):
        self.assertEqual(lab.timing([(90, 10), (160, 20), (70, 5)]), (8, 9, 14))
        for rows in ([], [(4, 0)], [(-2, 10)]):
            with self.assertRaises(ValueError):
                lab.timing(rows)
        self.assertEqual(lab.preview_fields("a,,b,"), ["a", "", "b"])
        self.assertEqual(lab.export_fields("a,,b,"), ["a", "", "b", ""])


class InstalledHandmade(unittest.TestCase):
    def setUp(self):
        self.c = c = test_releases.TestReleases()
        self.addCleanup(c.doCleanups)
        c.setUp()

    def define(self, name):
        c = self.c
        folder = c.first / "team/methods"
        for prefix in ("", "verify_"):
            c.run_cli(c.cli, "qualify", c.first.name, "define", folder / "handmade" / (prefix + name + ".toml"),
                      "--catalog", folder / "qualification/competencies.toml")

    def match(self, name):
        return json.loads(self.c.staff("match", name, "VERIFY_" + name, "--issuer", HR))

    def test_selection_and_limits(self):
        c = self.c
        c.staffed_project("trial", "Проверить повтор", picks=["handmade.hm_replay", "handmade.hm_walk"])
        for filename, choices in (("input", {"hm_replay", "hm_walk"}), ("export", {"hm_compress"}), ("cavity", set())):
            cmd = (c.cli, "compose", "--from", c.components, "--facts", EXAMPLE / (filename + ".json"))
            result = json.loads(c.run_cli(*cmd, "--list", "--part", "handmade"))["parts"]["handmade"]
            self.assertEqual(set(result["method_options"]), choices)
            if filename == "cavity":
                self.assertIn("concave_input", result["method_gaps"]["hm_minkowski"]["excluded"])
                error = c.run_cli(*cmd, "cavity", "--entry", "jebiga_project_manager", "--service", HR,
                                  "--goal", "Проверить полость", "--pick", "handmade.hm_minkowski", fail=True)
                self.assertIn("concave_input", error)
        folder = c.first / "team/methods/handmade"
        self.assertEqual({f.stem for f in folder.glob("*.methodology")}, {"hm_walk", "hm_replay"})
        self.assertFalse((folder.parent / "mobile_games").exists())
        self.define("hm_replay")
        c.employee("tester", "jebiga_game_device_qa")
        c.employee("other", "jebiga_game_device_qa")
        self.assertEqual(self.match("HM_REPLAY")["selected"], {})
        c.employee("developer", "jebiga_game_developer")
        match = self.match("HM_REPLAY")
        self.assertEqual(match["selected"]["HM_REPLAY"], "developer")
        self.assertIsNone(match["works"]["HM_REPLAY"]["admitted"])

    def test_calculations_require_separate_access(self):
        c = self.c
        c.staffed_project("cost", "Сравнить два прохода", picks=["handmade.hm_layout", "handmade.hm_repeat"])
        c.employee("author", "jebiga_c")
        for method, role, person in (("hm_repeat", "jebiga_game_performance_qa", "timing"),
                                     ("hm_layout", "jebiga_code_reviewer", "review")):
            self.define(method)
            c.employee(person + "_without", role)
            self.assertEqual(self.match(method.upper())["selected"], {})
            c.run_cli(c.cli, "employee", "register", person, role, "--manual",
                      "--access", "calculation_review", "--basis", "Независимый пересчёт")
            result = self.match(method.upper())
            self.assertEqual(result["selected"], {method.upper(): "author", "VERIFY_" + method.upper(): person})

    def test_training_is_personal_and_cannot_grant_admission(self):
        c = self.c
        role = "jebiga_python"
        c.staffed_project("fields", "Сравнить два правила", picks=["handmade.hm_compress"])
        self.define("hm_compress")
        c.employee("writer", role)
        c.employee("other", role)
        c.employee("reader", "jebiga_code_reviewer")

        def training(report):
            return report["works"]["HM_COMPRESS"]["excluded"]["other"]["training"]

        before = self.match("HM_COMPRESS")
        self.assertEqual(before["selected"], {})
        self.assertEqual(training(before), {"hm_compress": ["apply_hm_compress"]})
        c.propose("recruitment", role, "--employee", "writer")
        c.staff("approve", "1", "--decision", "Проверить обучение")
        c.propose("training", role, "hm_compress", "--employee", "writer", "--test", "Пустое поле в конце строки")
        c.staff("approve", "2", "--decision", "Разрешено обучение одного сотрудника")
        c.staff("trial", "2")
        self.assertEqual(self.match("HM_COMPRESS")["selected"], {})
        c.staff("check", "2", "pass", "--evidence", "Проверены два режима разбора строки")
        result = self.match("HM_COMPRESS")
        self.assertEqual(result["selected"], {"HM_COMPRESS": "writer", "VERIFY_HM_COMPRESS": "reader"})
        self.assertEqual(training(result), training(before))
        self.assertIsNone(result["works"]["HM_COMPRESS"]["admitted"])
