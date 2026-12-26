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
        self.assertEqual(len(guides), 33)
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

    def test_evidence_filters_and_checks_method_selection(self):
        c = test_releases.TestReleases()
        self.addCleanup(c.doCleanups)
        c.setUp()
        c.run_cli(ROOT / "install.py", "--core", "--module", c.module, ".")
        c.run_cli(c.cli, "install-roles", c.package)
        case = ROOT / "examples/architecture"
        facts = c.home / "facts.json"
        brief = c.home / "brief.md"
        brief.write_bytes((case / "brief.md").read_bytes())
        observations = json.loads((case / "facts.json").read_text(encoding="utf-8"))
        facts.write_text(json.dumps(observations), encoding="utf-8")
        command = (c.cli, "compose", "--from", c.components, "--facts", facts)
        build = (*command, "booking", "--goal", "Сравнить варианты", "--entry", "jebiga_project_manager",
                 "--service", "jebiga_staffing", "--pick", "architecture.style_fit")
        ports = ("--pick", "architecture.ports_adapters")

        def shortlist():
            result = c.run_cli(*command, "--list", "--part", "architecture")
            return json.loads(result)["parts"]["architecture"]

        choices = shortlist()
        self.assertEqual(set(choices["method_options"]), {"style_fit", "knowledge_ownership"})
        self.assertEqual(choices["method_gaps"]["ports_adapters"]["missing"], ["isolation_need"])
        self.assertIn("isolation_need", c.run_cli(*build, *ports, fail=True))
        quote = "Нужен запуск проверки брони без подключения к шлюзу."
        record = dict(source=brief.name, quote=quote, status="confirmed")
        observations["isolation_need"] = record
        facts.write_text(json.dumps(observations))
        self.assertIn("цитат", c.run_cli(*build, *ports, fail=True))
        brief.write_text(brief.read_text() + "\n" + quote + "\n")
        for status in ("unknown", "conflict", "absent"):
            observations["isolation_need"] = {**record, "status": status}
            facts.write_text(json.dumps(observations))
            self.assertNotIn("ports_adapters", shortlist()["method_options"])
        observations["isolation_need"] = record
        facts.write_text(json.dumps(observations))
        self.assertIn("ports_adapters", shortlist()["method_options"])
        c.run_cli(*build, *ports)
        c.run_cli(c.cli, "new", "--team", "booking")
        paths = list((c.first / "team/methods/architecture").glob("*.methodology"))
        self.assertEqual({file.stem for file in paths}, {"style_fit", "ports_adapters"})
        for file in (c.first / "team").rglob("*"):
            if file.is_file():
                self.assertNotIn(quote.encode(), file.read_bytes())
        c.run_cli(*command, "--list", fail=True)
        c.run_cli(*command, "empty", "--part", "architecture", fail=True)

    def test_alternatives_load_and_data_are_distinct_decisions(self):
        library = check_methods.packages()
        methods = {f.stem: library[f.stem] for f in
                   (ROOT / "components/architecture/methods/architecture").glob("*.methodology")}
        basis = dict(status="confirmed", source="case.md", quote="Наблюдение в учебном случае")

        def eligible(*keys):
            tracks = {"choice": {"facts": dict.fromkeys(keys, basis)}}
            return set(check_methods.governance.assess(methods, tracks)["choice"]["options"])

        self.assertEqual(eligible("single_release", "domain_responsibilities"), {"modular_monolith"})
        self.assertFalse(eligible("service_candidate", "independent_change", "inseparable_commit"))
        self.assertEqual(eligible("service_candidate", "independent_change"), {"service_boundaries"})
        self.assertFalse(eligible("repeated_rule", "change_examples", "unrelated_intents"))
        self.assertEqual(eligible("workload_profile", "service_objectives"), {"load_envelope"})
        self.assertFalse(eligible("key_distribution", "access_paths", "no_key_observations"))
        for name in ("load_envelope", "queue_pressure", "tail_latency", "shard_key"):
            self.assertTrue(methods[name]["calculation_required"])

    def test_peak_model_and_delayed_requests(self):
        program = ROOT / "examples/architecture/load.py"
        run = subprocess.run([sys.executable, "-I", str(program)], check=True, text=True, capture_output=True)
        lines = run.stdout.splitlines()
        self.assertEqual(len(lines), 7)
        for line, expected in zip(lines, ("-40", "1000", "50", "нет", "(10, 10, 10, 1)", "(10, 10, 200, 2)",
                                          "([700, 100, 100, 100], [250, 250, 250, 250], 4)"), strict=True):
            self.assertTrue(line.endswith(" " + expected), line)
