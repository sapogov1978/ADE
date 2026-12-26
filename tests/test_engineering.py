"""Подбор инженеров и проверка исправления в установленной копии JEBIGA."""

from importlib.util import module_from_spec, spec_from_file_location
import json
from hashlib import sha256
import shutil
import unittest

import test_releases

EXAMPLE = test_releases.ROOT / "examples/engineering"
spec = spec_from_file_location("engineering_demo", EXAMPLE / "demo.py")
demo = module_from_spec(spec)
spec.loader.exec_module(demo)
HR = "jebiga_staffing"
WORK = "TEST_FIRST"
PEER = "VERIFY_TEST_FIRST"


class EngineeringTests(unittest.TestCase):
    def setUp(self):
        self.case = c = test_releases.TestReleases()
        self.addCleanup(c.doCleanups)
        c.setUp()
        self.task = c.first
        self.methods = self.task / "team/methods/programming"
        self.catalog = self.methods.parent / "qualification/competencies.toml"

    def cli(self, *args, **kwargs):
        return self.case.run_cli(self.case.cli, *args, **kwargs)

    def project(self, *names):
        self.case.staffed_project("booking", "Исправить отказ при записи группы",
                                  picks=tuple("engineering." + name for name in names))

    def define(self, name, specialization=None, fail=False):
        args = ("--specialization", specialization) if specialization else ()
        for prefix in ("", "verify_"):
            self.cli("qualify", self.task.name, "define", next(self.methods.parent.glob("*/" + prefix + name + ".toml")),
                     "--catalog", self.catalog, *args, fail=fail)

    def match(self, work=WORK, *args):
        return json.loads(self.case.staff("match", work, "VERIFY_" + work, "--issuer", HR, *args))

    def test_base_without_staffing_and_optional_procedures(self):
        c = self.case
        c.run_cli(test_releases.ROOT / "install.py", "--core", "--module", c.module, ".")
        self.cli("install-roles", c.package)
        opts = ("--from", c.components)
        listing = json.loads(self.cli("compose", "--list", "--part", "engineering", *opts))
        self.assertNotIn("method_options", listing["parts"]["engineering"])
        self.assertEqual(listing["parts"]["engineering"]["method_routes"]["test_first"], "programming")
        listing = json.loads(self.cli("compose", "--list", "--part", "programming", *opts))
        options = listing["parts"]["programming"]["method_options"]
        self.assertIn("specialization", options["test_first"]["evidence"])
        base = ("--goal", "Оценить изменение", "--entry", "jebiga_project_manager", *opts)
        self.cli("compose", "base", *base, "--part", "engineering")
        self.cli("new", "--team", "base")
        self.assertFalse(self.methods.exists())
        self.assertFalse(self.catalog.exists())
        self.cli("compose", "nohr", *base, "--pick", "engineering.test_first", fail=True)

    def test_match_by_competence(self):
        pairs = {
            "architecture_choice": ("technologist", "system_architect"),
            "consumer_contract": ("backend", "code_reviewer"),
            "test_first": ("python", "code_reviewer"),
            "change_review": ("code_reviewer", "lead"),
            "boundary_analysis": ("observer", "test_strategist"),
            "parallel_change": ("database", "system_architect"),
            "canary_plan": ("devops", "regression_guard"),
        }
        self.project(*pairs)
        for name in ("rule.md", "decision.toml"):
            shutil.copyfile(EXAMPLE / name, self.task / name)
        for role in sorted({r for pair in pairs.values() for r in pair} - {"observer", "regression_guard"}):
            self.case.employee(role, "jebiga_" + role)
        self.cli("employee", "register", "regression_guard", "jebiga_regression_guard",
                 "--manual", "--access", "calculation_review", "--basis", "Пересчёт показателей выпуска")
        for key, (author, reviewer) in pairs.items():
            with self.subTest(key=key):
                self.define(key, "decision.toml" if key in ("test_first", "change_review") else None)
                result = self.match(key.upper())
                self.assertEqual(result["action"], "candidate", result["reasons"])
                self.assertEqual(result["selected"], {key.upper(): author, "VERIFY_" + key.upper(): reviewer})

    def test_specialization_and_its_basis_control_selection(self):
        self.project("test_first")
        self.assertEqual(len(list(self.methods.iterdir())), 3)
        self.case.employee("python_dev", "jebiga_python")
        self.case.employee("peer", "jebiga_code_reviewer")
        self.define("test_first", fail=True)
        self.define("test_first", "../decision.toml", fail=True)
        source = self.task / "rule.md"
        decision = self.task / "decision.toml"
        shutil.copyfile(EXAMPLE / "rule.md", source)
        text = (EXAMPLE / "decision.toml").read_text()
        decision.write_text(text.replace("python_change", "api_contract"))
        self.define("test_first", decision.name, fail=True)
        decision.write_text(text.replace("на Python.", "на Rust."))
        self.define("test_first", decision.name, fail=True)
        decision.write_text(text)
        self.define("test_first", decision.name)
        self.assertEqual(self.match()["selected"][WORK], "python_dev")
        source.write_text("Действующий модуль написан на Rust.")
        self.case.staff("match", WORK, PEER, "--issuer", HR, fail=True)
        decision.write_text(text.replace("Python", "Rust").replace("python_change", "rust_change"))
        self.define("test_first", decision.name)
        self.assertEqual(self.match()["action"], "blocked")
        self.case.employee("rust_dev", "jebiga_rust")
        self.assertEqual(self.match()["selected"][WORK], "rust_dev")
        decision.write_text(text)
        self.case.staff("match", WORK, PEER, "--issuer", HR, fail=True)

    def test_engineering_plan_selects_two_providers_after_local_trials(self):
        """Локальные адаптеры возвращают известные ответы. Реальные модели не вызываются."""
        from test_model_selection import metering
        self.project("test_first")
        for name in ("rule.md", "decision.toml"):
            shutil.copyfile(EXAMPLE / name, self.task / name)
        self.define("test_first", "decision.toml")
        manager = "jebiga_project_manager"

        def staff(*args, issuer=HR):
            return json.loads(self.case.staff(*args, "--issuer", issuer))

        def save(data):
            path = self.case.home / "input.json"
            path.write_text(json.dumps(data))
            return path

        fixture = """
import json, sys
request = json.load(sys.stdin)
effort = request["reasoning"]
reply = dict(api=1, model=request["model"], reasoning=effort)
if request["action"] == "describe":
    reply.update(adapter=PROVIDER, version="1.0.0", engine="fixture", delivery="local", available=True, tools=[])
else:
    size = int(request["context"].splitlines()[-1])
    answer = 0 < size <= 10 if effort == "high" else 0 < size < 10
    reply.update(id=request["id"], result=json.dumps({"allowed": answer}),
                 usage=dict(input_tokens=100, cached_input_tokens=0, output_tokens=20, reasoning_output_tokens=0))
print(json.dumps(reply))
"""
        for name, adapter, effort in (("fast", "first", "low"), ("full", "first", "high"), ("second", "other", "high")):
            path = self.case.home / (adapter + ".py")
            path.write_text(fixture.replace("PROVIDER", repr(adapter)))
            self.cli("runtime", "add", name, "--adapter", path, "--model", adapter + "-one", "--reasoning", effort)
        self.assertEqual(self.match()["action"], "blocked")
        jobs = {key: dict(after=[], acceptance="Группа до десяти человек включительно", calls=1,
                          min_score=100, risk="critical", min_providers=2, distinct_provider=True)
                for key in (WORK, PEER)}
        plan = dict(goal="Восстановить запись полной группы", currency="USD", ceiling="1", priority="cost", jobs=jobs)
        staff("plan", save(plan), issuer=manager)
        for work in jobs:
            cases = [dict(id="limit", input="10", expected={"allowed": True}, critical=True),
                     dict(id="excess", input="11", expected={"allowed": False}, critical=True)]
            staff("suite", work, save(dict(instructions="Допустимо от одного до десяти включительно.",
                                           repeats=1, valid_days=7, cases=cases)))
        for name in ("fast", "full", "second"):
            rates = {unit: "1" if name == "fast" else "2" for unit in metering.UNITS}
            staff("price", save({"runtime": name, "currency": "USD", "source": "Учебные значения",
                                 "from": "2020-01-01", "until": "2099-01-01", "per_call": "0", "per_million": rates}))
        self.assertFalse(self.match()["selected"])
        for work in jobs:
            batch = staff("benchmark", work, "--full")
            self.assertEqual(batch["calls"], 6)
            for entry in batch["pending"]:
                request = ("benchmark", work, entry["agent"])
                pending = staff(*request)
                staff(*request, "--apply", pending["revision"])
        choice = self.match()
        self.assertEqual(choice["action"], "candidate", choice["reasons"])
        selected = {key: choice["works"][key]["candidates"][agent] for key, agent in choice["selected"].items()}
        self.assertEqual({k: v["role"] for k, v in selected.items()}, {WORK: "jebiga_python", PEER: "jebiga_code_reviewer"})
        self.assertEqual({v["comparison"]["runtime"] for v in selected.values()}, {"full", "second"})
        self.assertEqual(staff("economy")["count"], 12)
        for key in jobs:
            bad = [r["comparison"] for r in choice["works"][key]["excluded"].values()
                   if r.get("comparison", {}).get("runtime") == "fast"]
            self.assertEqual(bad[0]["critical_errors"], ["limit"])

    def admit(self):
        c = self.case
        c.employee("author", "jebiga_python")
        c.employee("reviewer", "jebiga_code_reviewer")
        c.staff("policy", "recruitment", "automatic", "--decision", "Учебная задача")
        for action in ("candidate", "recruitment"):
            result = self.match()
            self.assertEqual(result["action"], action)
            self.match(WORK, "--apply", result["revision"])
        result = self.match()
        self.assertEqual(result["action"], "trial")
        for work, agent in result["selected"].items():
            c.issue(work, agent, "Исправить условие допуска на границе и показать случай, опровергающий слабый тест.")
            proof = work + ".md"
            (self.task / proof).write_text("Учебный допуск. Отказ при равенстве и проверка превышения лимита.")
            for skill, level in result["works"][work]["requirements"]["required"].items():
                self.cli("qualify", self.task.name, "record", work, agent, skill, str(level), "pass",
                         "--reviewer", HR, "--proof", proof, "--observed", "Выявлена ошибка на границе")
            self.cli("qualify", self.task.name, "admit", work, agent, "--reason", "Критерии выполнены")

    def test_repair_requires_unchanged_test_and_an_independent_report(self):
        self.project("test_first")
        root = self.task
        runs = demo.experiment(root, root / "team/tools/record_run.py")
        self.define("test_first", "decision.toml")
        self.admit()
        method = ("method", root.name)
        report = json.loads(self.cli(*method, "template", "test_first"))
        self.assertEqual(report["runs"].keys(), runs.keys())
        report.update(work=WORK, review_work=PEER, inputs="Правила записи", limits="Целый размер группы",
                      conclusion="Включена верхняя граница", target="current/booking.py", runs=runs)
        facts = [
            ("Правило записи", "rule.md", "десяти участников включительно"),
            ("Старая версия отклоняет полную группу", "red.json", "Ошибка на верхней границе"),
            ("Новая версия принимает полную группу", "green.json", "Верхняя граница принята"),
            ("Контрольная ошибка обнаружена", "mutation.json", "Ошибка на верхней границе"),
            ("Соседние размеры проверены", "regression.json", "Соседние значения прошли проверку"),
        ]
        for step, (result, name, quote) in zip(report["steps"], facts, strict=True):
            step.update(result=result, file=name, quote=quote)
        folder = root / "method-results" / WORK
        folder.mkdir(parents=True)
        path = folder / "test_first.json"
        path.write_text(json.dumps(report))
        check = (*method, "check", "test_first", WORK, "--context", WORK)
        repeated = json.loads(path.read_text())
        for step in repeated["steps"]:
            step["result"] = "Успешно"
        path.write_text(json.dumps(repeated))
        self.assertIn("отдельное свидетельство", self.cli(*check, "--for-review", fail=True))
        path.write_text(json.dumps(report))
        preview = json.loads(self.cli(*check, "--for-review"))
        review = dict(revision=preview["revision"], reviewer="reviewer", decision="approve",
                      checks={k: "Проверено" for k in preview["checks"]}, calculations=[])
        receipt = folder / "test_first.review.json"
        receipt.write_text(json.dumps(review))
        self.cli(*check, fail=True)
        observations = demo.independent(root)
        checks = {
            "scope": "Проверяю целые значения из согласованного диапазона",
            "red": "Исходная версия — " + observations["before"],
            "green": "Текущая версия — " + observations["current"],
            "challenge": "Изменённое сравнение — " + observations["variant"],
            "decision": "Список допустимых размеров совпал с правилом",
        }
        notes = root / "review.md"
        notes.write_text("\n".join(checks.values()))
        checksum = sha256(notes.read_bytes()).hexdigest()
        review["checks"] = {k: dict(finding=v, file=notes.name, quote=v, sha256=checksum) for k, v in checks.items()}
        repeated_review = json.loads(json.dumps(review))
        for entry in repeated_review["checks"].values():
            entry["finding"] = "Проверено"
        receipt.write_text(json.dumps(repeated_review))
        self.assertIn("отдельное свидетельство", self.cli(*check, fail=True))
        receipt.write_text(json.dumps(review))
        response = json.loads(self.cli(*check))
        self.assertIn(notes.name, response["files"])
        for name in ("current/check.py", "current/booking.py", "review.md", "decision.toml"):
            f = root / name
            saved = f.read_bytes()
            f.write_bytes(saved + b"!")
            self.cli(*check, fail=True)
            f.write_bytes(saved)
        green = root / "green.json"
        data = json.loads(green.read_text())
        for changes in (dict(command=["true"]), dict(exit_code=1), dict(marker="нет признака"),
                        dict(subject="before/booking.py"), dict(test="../check.py")):
            green.write_text(json.dumps(dict(data, **changes)))
            self.cli(*check, "--for-review", fail=True)

    def test_construction_uses_its_own_profiles_without_software(self):
        c = self.case
        c.staffed_project("pavilion", "Проверить модель павильона", picks=("construction.coordination_issue",))
        c.employee("architect", "jebiga_system_architect")
        c.employee("expert", "jebiga_building_reviewer")
        self.define("coordination_issue")
        self.assertFalse((self.task / "team/tools/record_run.py").exists())
        self.assertFalse(self.methods.exists())
        self.assertEqual(self.match("COORDINATION_ISSUE")["action"], "blocked")
        c.employee("coordinator", "jebiga_bim_coordinator")
        self.assertEqual(self.match("COORDINATION_ISSUE")["selected"],
                         {"COORDINATION_ISSUE": "coordinator", "VERIFY_COORDINATION_ISSUE": "expert"})

    def test_language_and_layer_are_independent(self):
        c = self.case
        c.staffed_project("interface", "Исправить приложение павильона", picks=("programming.test_first",))
        c.employee("js", "jebiga_javascript")
        c.employee("server", "jebiga_backend")
        c.employee("peer", "jebiga_code_reviewer")
        src = self.task / "scope.md"
        decision = self.task / "scope.toml"
        src.write_text("JavaScript в браузере. Сервер также использует JavaScript.")
        common = 'reason="Правка выбранного модуля"\nsource="scope.md"\nquote="JavaScript в браузере. Сервер также использует JavaScript."\n'
        decision.write_text(common + 'skill="web_change"')
        self.define("test_first", decision.name, fail=True)
        decision.write_text(common + 'skill="javascript_change"\narea="web_change"')
        self.define("test_first", decision.name)
        self.assertEqual(self.match()["selected"], {})
        c.employee("browser", "jebiga_frontend")
        self.assertEqual(self.match()["selected"][WORK], "browser")
        decision.write_text(common + 'skill="javascript_change"\narea="server_change"')
        self.define("test_first", decision.name)
        self.assertEqual(self.match()["selected"][WORK], "server")
        decision.write_text(common + 'skill="javascript_change"\narea="rust_change"')
        self.define("test_first", decision.name, fail=True)

    def test_game_implementation_requires_design_and_the_right_engine(self):
        c = self.case
        c.staffed_project("tube", "Воспроизвести отскок", picks=("mobile_games.game_build",))
        c.employee("unity", "jebiga_unity")
        c.employee("tester", "jebiga_game_qa")
        source = EXAMPLE.parent / "mobile_games"
        for filename in ("decision.toml", "stack.md", "rules.md", "model.md"):
            shutil.copyfile(source / filename, self.task / filename)
        self.define("game_build", "decision.toml", fail=True)
        shutil.copyfile(source / "rules.md", self.task / "cases.json")
        self.define("game_build", "decision.toml", fail=True)
        shutil.copyfile(source / "cases.json", self.task / "cases.json")
        self.define("game_build", "decision.toml")
        self.assertEqual(self.match("GAME_BUILD")["selected"], {})
        c.employee("godot", "jebiga_godot")
        self.assertEqual(self.match("GAME_BUILD")["selected"],
                         {"GAME_BUILD": "godot", "VERIFY_GAME_BUILD": "tester"})
        for filename in ("rules.md", "model.md", "cases.json"):
            (self.task / filename).write_text("Редакция изменилась")
            c.staff("match", "GAME_BUILD", "VERIFY_GAME_BUILD", "--issuer", HR, fail=True)
            shutil.copyfile(source / filename, self.task / filename)

    def test_each_language_has_a_distinct_candidate(self):
        c = self.case
        c.staffed_project("langs", "Исправить сравнение", picks=("programming.test_first",))
        language_roles = ("c", "python", "rust", "go", "javascript")
        for key in (*language_roles, "code_reviewer"):
            c.employee("person_" + key, "jebiga_" + key)
        for key in language_roles:
            with self.subTest(language=key):
                (self.task / "source.md").write_text("Модуль " + key)
                (self.task / "lang.toml").write_text(
                    f'skill="{key}_change"\nsource="source.md"\nreason="Сохранить язык"\nquote="Модуль {key}"')
                self.define("test_first", "lang.toml")
                self.assertEqual(self.match()["selected"][WORK], "person_" + key)
