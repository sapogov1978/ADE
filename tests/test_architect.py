"""Проверить рабочие поручения и справочник системного архитектора."""

import json
from pathlib import Path
import subprocess
import sys
import unittest

import test_releases

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import check_methods


class ArchitectTests(unittest.TestCase):
    def test_readable_guides_match_both_profiles_and_sources(self):
        library = check_methods.packages()
        index = (ROOT / "docs/engineering/architecture.md").read_text(encoding="utf-8")
        guides = dict(check_methods.architecture_guides(library))
        self.assertEqual(len(guides), 22)
        self.assertEqual(set(guides), set((ROOT / "docs/engineering/architecture").glob("*.md")))
        actions, trials = set(), set()
        for file, body in guides.items():
            row = library[file.stem]
            proc = row["practice"]
            with self.subTest(name=file.stem):
                self.assertEqual(body, file.read_text(encoding="utf-8"))
                self.assertIn(f"(architecture/{file.name})", index)
                self.assertIn(f'({row["source"]})', index)
                for source in check_methods.practice.sources(row):
                    self.assertIn(source["url"], body)
                for step in proc["steps"]:
                    self.assertNotIn(step["action"], actions)
                    actions.add(step["action"])
                    self.assertIn(step["check"], body)
                self.assertNotIn(row["trial"], trials)
                trials.add(row["trial"])
                for field in ("example", "counterexample", "pass"):
                    self.assertNotIn(proc[field], row["trial"])
        refs = library["object_patterns"]["practice"]["references"]
        _, groups = check_methods.pattern_groups(reversed(refs))
        self.assertEqual([len(group) for group in groups.values()], [5, 7, 11])
        self.assertEqual(len({label for group in groups.values() for label, _, _ in group}), 23)

    def test_pattern_selection_in_installed_package_cites_article_and_marks_local_checks(self):
        c = test_releases.TestReleases()
        self.addCleanup(c.doCleanups)
        c.setUp()
        c.staffed_project("rules", "Сравнить правила подсчёта", picks=("architecture.object_patterns",))
        article = "https://cseweb.ucsd.edu/~wgg/CSE210/ecoop93-patterns.pdf"
        listing = json.loads(c.run_cli(c.cli, "compose", "--list", "--part", "architecture",
                                       "--from", c.components))
        option = listing["parts"]["architecture"]["method_options"]["object_patterns"]
        self.assertEqual(option["source"], article)
        for section in ("§ 2", "§ 6", "Strategy"):
            self.assertIn(section, option["source_focus"])
        args = (c.cli, "method", c.first.name, "show", "object_patterns")
        step = json.loads(c.run_cli(*args, "--step", "change"))
        self.assertEqual(step["sources"][0]["url"], article)
        self.assertIn("Проверка JEBIGA", step["step"]["action"])
        self.assertIn("§ 6", json.loads(c.run_cli(*args, "--step", "variation"))["step"]["action"])
        _, groups = check_methods.pattern_groups(step["sources"])
        for group in groups.values():
            for label, url, details in group:
                with self.subTest(pattern=label):
                    self.assertNotIn(url, (article, "https://refactoring.guru/ru/design-patterns/catalog"))
                    self.assertIn(" Проверка JEBIGA — ", details)

    def test_guide_rejects_an_unattributed_pattern_check(self):
        library = check_methods.packages()
        refs = library["object_patterns"]["practice"]["references"]
        entry = next(ref for ref in refs if " · Strategy · " in ref["focus"])
        entry["focus"] = entry["focus"].split(" Проверка JEBIGA — ")[0]
        with self.assertRaisesRegex(ValueError, "Strategy"):
            dict(check_methods.architecture_guides(library))

    def test_only_selected_procedure_reaches_admitted_architect(self):
        c = test_releases.TestReleases()
        self.addCleanup(c.doCleanups)
        c.setUp()
        c.staffed_project("storage", "Оценить срок хранения и восстановление", picks=("architecture.atam_review",))
        task = c.first
        methods = task / "team/methods"
        work, review = "ATAM_REVIEW", "VERIFY_ATAM_REVIEW"

        def cli(*args):
            return c.run_cli(c.cli, *args)

        def match(*args):
            return json.loads(c.staff("match", work, review, "--issuer", "jebiga_staffing", *args))

        listing = json.loads(cli("compose", "--list", "--part", "architecture", "--from", c.components))
        options = listing["parts"]["architecture"]["method_options"]
        package = json.loads(cli("method", task.name, "show", "atam_review"))
        proc = package["practice"]
        self.assertEqual(options["atam_review"]["source"], package["source"])
        self.assertEqual(options["atam_review"]["source_focus"], proc["source_focus"])
        self.assertFalse((methods / "architecture/object_patterns.methodology").exists())
        second = json.loads(cli("method", task.name, "show", "atam_review", "--step", "second_pass"))
        self.assertEqual(second["inputs"], proc["steps"][6]["output"])
        self.assertEqual(second["sources"][0]["url"], package["source"])
        self.assertEqual(len(proc["steps"]), 9)
        for code in (work, review):
            cli("qualify", task.name, "define", methods / "architecture" / (code.lower() + ".toml"),
                "--catalog", methods / "qualification/competencies.toml")
        c.employee("architect", "jebiga_system_architect")
        c.employee("checker", "jebiga_architecture_reviewer")
        c.staff("policy", "recruitment", "automatic", "--decision", "Учебная задача")
        for action in ("candidate", "recruitment"):
            proposal = match()
            self.assertEqual(proposal["action"], action)
            match("--apply", proposal["revision"])
        proposal = match()
        self.assertEqual(proposal["action"], "trial")
        self.assertEqual(proposal["selected"], {work: "architect", review: "checker"})
        for code, agent in proposal["selected"].items():
            c.issue(code, agent, "Проверить восстановление архива по запросу после удаления данных.")
            proof = code + ".md"
            (task / proof).write_text("Учебный протокол. Проверены даты до и после очистки.", encoding="utf-8")
            for skill, level in proposal["works"][code]["requirements"]["required"].items():
                cli("qualify", task.name, "record", code, agent, skill, str(level), "pass",
                    "--reviewer", "jebiga_staffing", "--proof", proof, "--observed", "Обнаружена потеря истории")
            cli("qualify", task.name, "admit", code, agent, "--reason", "Критерии выполнены")
            brief = cli("brief", task.name, "--work", code)
            for ref in second["sources"]:
                self.assertIn(ref["url"], brief)
                self.assertIn(ref["focus"], brief)
            self.assertIn(package["revisit"], brief)
            self.assertIn(second["step"]["check"], brief)
            self.assertNotIn(proc["pass"], brief)
            self.assertNotIn("refactoring.guru", brief)

    def test_delivery_after_lost_reply_and_expired_receipt(self):
        script = ROOT / "examples/architecture/delivery.py"
        result = subprocess.run([sys.executable, "-I", str(script)], check=True, text=True, capture_output=True)
        self.assertEqual(result.stdout.splitlines(), [
            "rollback [0, 0]",
            "restart ['duplicate', 1]",
            "acknowledged True",
            "conflict ['Под тем же ключом поступило другое время.', [(34800,)]]",
            "expired 2",
            "other_player ['saved', 2]",
        ])

    def test_combine_trace_with_delivery_only_for_confirmed_conditions(self):
        library = check_methods.packages()
        selected = ["interaction_trace", "queue_delivery"]
        methods = {k: library[k] for k in [*selected, "saga_paths", "object_patterns"]}
        basis = dict(status="confirmed", source="trace.md", quote="После потери ответа событие поступило дважды")
        observations = {key: basis for key in ("user_action", "interaction_log", "message_delivery", "consumer_ack")}
        track = dict(facts=observations, choice=selected, reason="Проверить порядок и повтор доставки")
        report = check_methods.governance.assess(methods, {"restart": track}, final=True)
        self.assertEqual(set(report["restart"]["options"]), set(selected))
        for change in ({"consumer_ack": {**basis, "status": "unknown"}}, {"synchronous_only": basis}):
            with self.subTest(change=change), self.assertRaisesRegex(ValueError, "queue_delivery"):
                check_methods.governance.assess(methods, {"restart": {**track, "facts": observations | change}})
