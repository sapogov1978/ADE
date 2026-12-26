"""Проверить каталог, совместимость процедур и подбор в установленной копии."""

from fractions import Fraction
from importlib.util import module_from_spec, spec_from_file_location
from itertools import permutations, product
import json
from pathlib import Path
import re
import shutil
import sys
import tomllib
import unittest

import test_releases

ROOT = test_releases.ROOT
sys.path.insert(0, str(ROOT / "tools"))
import check_methods

COMPONENT = ROOT / "components/mobile_games"
METHODS = COMPONENT / "methods/mobile_games"
EXAMPLE = ROOT / "examples/mobile_games"
ENGINES = {"godot": "gdscript_change", "unity": "csharp_change", "unreal": "cpp_change"}


spec = spec_from_file_location("game_trials", EXAMPLE / "trials.py")
trials = module_from_spec(spec)
spec.loader.exec_module(trials)


def read(file):
    return tomllib.loads(file.read_text(encoding="utf-8"))


class GameLibraryTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        library = check_methods.packages()
        cls.methods = {k: library[k] for k in read(COMPONENT / "component.toml")["optional_methods"]}
        cls.pages = dict(check_methods.game_guides(library))

    def test_content_coverage(self):
        index = (ROOT / "docs/engineering/mobile_games.md").read_text(encoding="utf-8")
        roles = list((ROOT / "roles/games").glob("*.toml"))
        roles.extend([ROOT / "roles/architecture/jebiga_game_designer.toml",
                      ROOT / "roles/engineering/jebiga_game_developer.toml"])
        self.assertEqual(len(roles), 30 + len(ENGINES) + 1)
        self.assertEqual(set(self.pages), set((ROOT / "docs/engineering/mobile_games").glob("*.md")))
        self.assertEqual(set(self.methods), {p.stem for p in self.pages})
        self.assertEqual(len({item["trial"] for item in self.methods.values()}), len(self.methods))
        self.assertEqual(len({item["family"] for item in self.methods.values()}), len(self.methods))
        for name, item in self.methods.items():
            with self.subTest(name=name):
                procedure = item["practice"]
                self.assertGreaterEqual(len(procedure["steps"]), 4)
                self.assertTrue(procedure["source_focus"].strip())
                self.assertNotIn(procedure["counterexample"], item["trial"])
                self.assertNotEqual(procedure["pass"], procedure["example"])
                self.assertEqual(len(procedure["steps"]), len(check_methods.practice.template(item)["steps"]))
                page = ROOT / f"docs/engineering/mobile_games/{name}.md"
                self.assertIn(f"(mobile_games/{name}.md)", index)
                self.assertEqual(page.read_text(encoding="utf-8"), self.pages[page])
                for source in check_methods.practice.sources(item):
                    self.assertIn(source["url"], self.pages[page])
        for file in roles:
            with self.subTest(role=file.stem):
                self.assertIn(f"(../../{file.relative_to(ROOT).as_posix()})", index)
                role = read(file)
                levels = role["capabilities"]
                scores = [levels.get(m["practice"]["skill"], 0) for m in self.methods.values()]
                if file.stem == "jebiga_game_reviewer":
                    self.assertIn(3, scores)
                else:
                    self.assertGreaterEqual(scores.count(2), 2)

    def test_approved_engine_and_author_are_not_substitutable(self):
        for engine, skill in ENGINES.items():
            method = self.methods["game_" + engine]
            self.assertEqual(method["required"][skill], 2)
            for other in ENGINES:
                caps = read(ROOT / f"roles/games/jebiga_{other}.toml")["capabilities"]
                self.assertEqual(caps.get(skill, 0) >= 2, engine == other)
                self.assertEqual(caps.get(method["practice"]["skill"], 0) >= 2, engine == other)

    def test_documented_authors_and_independent_reviewers_cover_the_same_stack(self):
        from policy.qualification import Requirements

        catalog = read(ROOT / "components/qualification/methods/qualification/competencies.toml")["competencies"]
        profiles = {p.stem: read(p).get("capabilities", {}) for p in (ROOT / "roles").rglob("*.toml")}
        index = (ROOT / "docs/engineering/mobile_games.md").read_text(encoding="utf-8")
        mapped = {}
        for line in index.splitlines():
            names = re.findall(r"\(mobile_games/(\w+)\.md\)", line)
            if names:
                role = re.search(r"/(jebiga_\w+)\.toml\)", line).group(1)
                for name in names:
                    self.assertNotIn(name, mapped)
                    mapped[name] = role
        self.assertEqual(set(self.methods), set(mapped))

        for name, role in mapped.items():
            item = self.methods[name]
            layers = ENGINES.values() if "specialization" in item["evidence"] else (None,)
            for language in layers:
                with self.subTest(name=name, language=language):
                    for prefix in ("", "verify_"):
                        job = read(METHODS / (prefix + name + ".toml"))
                        check_methods.practice.bind(job, [item])
                        if language:
                            job["required"][language] = 2
                        req = Requirements(job, catalog)
                        self.assertFalse(req.errors)
                        candidates = {person for person, caps in profiles.items()
                                      if all(caps.get(key, 0) >= level for key, level in req.required.items())}
                        if prefix:
                            self.assertTrue(candidates - {role})
                        else:
                            if name == "game_build":
                                engine = next(k for k, value in ENGINES.items() if value == language)
                                self.assertEqual(candidates, {"jebiga_" + engine})
                            else:
                                self.assertIn(role, candidates)

    def test_compatible_procedures_and_unsafe_contexts(self):
        assess = check_methods.governance.assess
        evidence = dict(status="confirmed", source="case.md", quote="Наблюдение в учебной сессии")
        for choices in (["game_rules", "game_motion", "game_collision"],
                        ["game_silhouette", "game_storyboard"], ["game_frame", "game_thermal"],
                        ["game_blind", "game_findings"], ["game_events", "game_funnel"]):
            facts = {key: evidence for k in choices for key in self.methods[k]["when"]}
            track = dict(facts=facts, choice=choices, reason="Решения проверяются вместе")
            self.assertEqual(assess(self.methods, {"test": track}, final=True)["test"]["choice"], choices)
        incomplete = dict.fromkeys(("study_question", "fresh_players"), evidence)
        options = assess(self.methods, {"test": {"facts": incomplete}})["test"]
        self.assertNotIn("game_blind", options["options"])
        self.assertEqual(options["gaps"]["game_blind"]["missing"], ["study_consent"])
        for name, blocker in (("game_blind", "no_consent"), ("game_ads", "production_ads"),
                              ("game_purchase", "live_account"), ("game_thermal", "emulator_only"),
                              ("game_build", "unapproved_rules"), ("game_rollout", "no_recovery")):
            with self.subTest(name=name):
                facts = dict.fromkeys(self.methods[name]["when"], evidence)
                self.assertIn(name, assess(self.methods, {"test": {"facts": facts}})["test"]["options"])
                facts[blocker] = evidence
                result = assess(self.methods, {"test": {"facts": facts}})["test"]
                self.assertNotIn(name, result["options"])
                self.assertIn(blocker, result["gaps"][name]["excluded"])


class InstalledGameTests(unittest.TestCase):
    def setUp(self):
        self.c = c = test_releases.TestReleases()
        self.addCleanup(c.doCleanups)
        c.setUp()

    def test_facts_guide_selection_on_unrelated_projects(self):
        c = self.c
        c.run_cli(ROOT / "install.py", "--core", "--module", c.module, ".")
        c.run_cli(c.cli, "install-roles", c.package)
        sources = EXAMPLE / "selection"
        command = (c.cli, "compose", "--from", c.components)
        expected = {"tube": {"game_motion", "game_rules"}, "path": {"game_reach"}, "study": set()}
        for task, options in expected.items():
            facts = sources / (task + ".json")
            output = c.run_cli(*command, "--list", "--part", "mobile_games", "--facts", facts)
            mobile = json.loads(output)["parts"]["mobile_games"]
            self.assertEqual(set(mobile["method_options"]), options)
            if task == "study":
                self.assertEqual(mobile["method_gaps"]["game_blind"]["excluded"], ["no_consent"])
                reply = c.run_cli(*command, task, "--goal", "Проверить жест", "--facts", facts,
                                  "--entry", "jebiga_project_manager", "--service", "jebiga_staffing",
                                  "--pick", "mobile_games.game_blind", fail=True)
                self.assertIn("no_consent", reply)
        c.run_cli(*command, "tube", "--goal", "Проверить правила", "--facts", sources / "tube.json",
                  "--entry", "jebiga_project_manager", "--service", "jebiga_staffing",
                  "--pick", "mobile_games.game_rules", "--pick", "mobile_games.game_motion")
        c.run_cli(c.cli, "new", "--team", "tube")
        actual = c.first / "team/methods/mobile_games"
        self.assertEqual({p.stem for p in actual.glob("*.methodology")}, expected["tube"])
        for name in expected["tube"]:
            report = json.loads(c.run_cli(c.cli, "method", c.first.name, "template", name))
            self.assertEqual(len(report["steps"]), 5)
            result = json.loads(c.run_cli(c.cli, "method", c.first.name, "show", name, "--step", "compare"))
            self.assertEqual(result["sources"][0]["focus"], read(actual / (name + ".methodology"))["practice"]["source_focus"])
            self.assertEqual(result["step"]["id"], "compare")

    def test_appointments_and_missing_specialist(self):
        c = self.c
        names = ["game_" + key for key in ENGINES] + ["game_motion", "game_build"]
        c.staffed_project("rally", "Проверить перенос управления", picks=["mobile_games." + k for k in names])
        folder = c.first / "team/methods"
        self.assertEqual(set(names), {p.stem for p in (folder / "mobile_games").glob("*.methodology")})

        def define(name, *extra):
            for prefix in ("", "verify_"):
                c.run_cli(c.cli, "qualify", c.first.name, "define", folder / "mobile_games" / (prefix + name + ".toml"),
                          "--catalog", folder / "qualification/competencies.toml", *extra)

        def match(name):
            reply = c.staff("match", name, "VERIFY_" + name, "--issuer", "jebiga_staffing")
            return json.loads(reply)["selected"]

        c.employee("qa", "jebiga_game_qa")
        c.employee("second_qa", "jebiga_game_qa")
        for engine in ENGINES:
            name = "game_" + engine
            define(name)
            work = name.upper()
            self.assertEqual(match(work), {})
            c.employee(engine, "jebiga_" + engine)
            result = match(work)
            self.assertEqual(result[work], engine)
            self.assertIn(result["VERIFY_" + work], {"qa", "second_qa"})
        for filename in ("rules.md", "model.md", "cases.json"):
            shutil.copyfile(EXAMPLE / filename, c.first / filename)
        (c.first / "stack.md").write_text("Проект реализован на C++ в Unreal Engine.", encoding="utf-8")
        (c.first / "choice.toml").write_text(
            'skill="cpp_change"\nsource="stack.md"\nquote="на C++ в Unreal Engine"\nreason="Язык проекта"\n'
            '[inputs]\nrules="rules.md"\nmodel="model.md"\ncases="cases.json"\n', encoding="utf-8")
        define("game_build", "--specialization", "choice.toml")
        result = match("GAME_BUILD")
        self.assertEqual(result["GAME_BUILD"], "unreal")
        self.assertIn(result["VERIFY_GAME_BUILD"], {"qa", "second_qa"})
        define("game_motion")
        c.employee("math", "jebiga_game_math")
        self.assertEqual(match("GAME_MOTION"), {})
        c.employee("without_access", "jebiga_game_physics_qa")
        self.assertEqual(match("GAME_MOTION"), {})
        c.run_cli(c.cli, "employee", "register", "independent", "jebiga_game_physics_qa",
                  "--manual", "--access", "calculation_review", "--basis", "Пересчёт закона контакта")
        self.assertEqual(match("GAME_MOTION"),
                         {"GAME_MOTION": "math", "VERIFY_GAME_MOTION": "independent"})


class GameCases(unittest.TestCase):
    def test_route_boundaries_match_all_paths(self):
        goals = [(-3, -2), (-1, 1), (0, 0), (2, 4)]
        for speed, route in product(range(4), product(goals, repeat=3)):
            paths = list(trials.enumerate_paths(route, speed))
            destination = list(trials.reachable(route, speed))[-1]
            ends = {path[-1] for path in paths}
            self.assertEqual(ends, set() if destination is None else set(range(destination[0], destination[1] + 1)))
        self.assertEqual(list(trials.reachable([(2, 4), (-3, -2)], 3)), [(2, 3), None])

    def test_collision_limits_and_seam(self):
        self.assertEqual(trials.plane_hit(2, Fraction(1, 2), -2, 1, Fraction(1, 2)), Fraction(1, 2))
        self.assertIsNone(trials.plane_hit(2, Fraction(1, 2), -2, 1, Fraction(49, 100)))
        self.assertIsNone(trials.plane_hit(1, 1, 3, 1, 1))
        self.assertEqual(trials.plane_hit(1, 1, -3, 1, 1), 0)
        with self.assertRaises(ValueError):
            trials.plane_hit(0, 1, -3, 1, 1)
        for angle in (0, 45, 179, 360):
            self.assertEqual(trials.wrapped_angle(359 + angle, 1 + angle), 2)

    def test_uneven_frames_and_debt(self):
        self.assertEqual(trials.fixed_steps([7, 28], 10, 2), (2, 15))
        self.assertEqual(trials.fixed_steps([7, 28, 5], 10, 2), trials.fixed_steps([10] * 4, 10, 2))
        self.assertEqual(trials.reaction_window(0, 180, 40, 150), -10)
        self.assertEqual(trials.reaction_window(10, 200, 40, 150), 0)

    def test_close_and_resume_order(self):
        for events in permutations(["closed", "foreground", "closed"]):
            self.assertEqual(trials.next_round(events), [max(events.index(k) for k in ("closed", "foreground"))])
        self.assertEqual(trials.next_round(["foreground", "background", "closed"]), [])
        self.assertEqual(trials.next_round(["closed", "closed"]), [])
