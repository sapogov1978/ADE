"""Проверки управления через установленный модуль без внешних моделей."""

import json
import unittest

import test_audit
import test_releases
from management_fixture import method_report

ROOT = test_releases.ROOT
PM = "jebiga_project_manager"
DIRECTOR = "jebiga_executive_manager"
TARIFF = ROOT / "examples/audit/review.toml"


class ManagementTests(unittest.TestCase):
    def setUp(self):
        self.case = case = test_releases.TestReleases()
        self.addCleanup(case.doCleanups)
        case.setUp()
        case.staffed_project("show", "Сократить очередь на выставку", DIRECTOR, parts=("leadership", "execution"))
        self.task = case.first
        self.n = self.task.name
        self.methods = self.task / "team/methods"
        self.proof = self.task / "cost.md"
        self.proof.write_text("Протокол проверки.")
        self.number = 0
        self.version = 0

    def cli(self, *args, **options):
        return self.case.run_cli(self.case.cli, *args, **options)

    def file(self, name, value):
        path = self.task / name
        path.write_text(json.dumps(value, ensure_ascii=False))
        return path

    def observed(self, quote):
        with (self.task / "observations.md").open("a") as f:
            print(quote, file=f)
        return {"status": "confirmed", "source": "observations.md", "quote": quote}

    def manage(self, action, *args, fail=False):
        changing = action in ("propose", "decide", "suspend", "step", "improve")
        base = ("--base", str(self.version)) if changing else ()
        raw = self.cli("manage", self.n, action, *args, *base, fail=fail)
        if not fail:
            if changing:
                self.version += 1
            return json.loads(raw)

    def member(self, who, role):
        if who not in ("observer", "iris"):
            self.case.employee(who, role)
        self.case.propose("recruitment", role, "--employee", who)
        self.number += 1
        self.case.staff("approve", str(self.number), "--decision", "Назначить")

    def grant(self, work, who, skills, profile=None):
        if not profile:
            profile = self.task / (work + ".toml")
            profile.write_text(f'task="{work}"\ndecision="1"\nresult="Результат {work}"\n[required]\ndelivery=2\n')
        q = ("qualify", self.n)
        extra = ("--method", "lean") if "apply_lean" in skills else ()
        if extra and work == "STRATEGY":
            source = profile.read_text()
            profile = self.task / "reviewer.toml"
            profile.write_text(source.replace("[required]", "[required]\napply_lean=3"))
        self.cli(*q, "define", profile, "--catalog", self.methods / "qualification/competencies.toml", *extra)
        self.cli(*q, "candidate", work, who, "--basis", "Испытание")
        self.case.issue(work, who)
        for skill in skills:
            self.cli(
                *q,
                "record",
                work,
                who,
                skill,
                "3" if skill == "apply_lean" and work == "STRATEGY" else "2",
                "pass",
                "--reviewer",
                "jebiga_staffing",
                "--observed",
                "Обнаружил потерю допуска",
                "--proof",
                "cost.md",
            )
        self.cli("budget", "estimate", self.n, work, who, TARIFF)
        self.cli(*q, "admit", work, who, "--reason", "Проверено")
        self.cli("budget", "reserve", self.n, work)

    def test_management_guide(self):
        guide = (ROOT / "docs/management-guide.md").read_text(encoding="utf-8")
        catalog = self.manage("methods")
        for name, method in catalog.items():
            with self.subTest(method=name):
                rule = f"../components/management_methods/methods/management/{name}.methodology"
                rows = [line for line in guide.splitlines() if f"]({rule})" in line]
                self.assertEqual(len(rows), 1)
                self.assertIn(f"[{method['title']}]({method['source']})", rows[0])

        tracks = json.loads(guide.split("```json\n", 1)[1].split("```", 1)[0])
        for fact in tracks["entry"]["facts"].values():
            self.observed(fact["quote"])
        report = self.manage("assess", self.file("tracks.json", tracks))["entry"]
        self.assertEqual(set(report["options"]), {"lean", "six_sigma", "lean_six_sigma"})
        self.assertEqual(report["shortlist"]["improvement"], ["lean_six_sigma"])
        del tracks["entry"]["facts"]["measurements"]
        report = self.manage("assess", self.file("tracks.json", tracks))["entry"]
        self.assertEqual(set(report["options"]), {"lean"})
        for name in ("six_sigma", "lean_six_sigma"):
            self.assertEqual(report["gaps"][name]["missing"], ["measurements"])

    def test_method_selection_and_snapshot(self):
        context = self.cli("context", self.n)
        self.assertIn("management_practice", context)
        self.assertIn("STRATEGY", context)
        catalog = self.manage("methods")
        self.assertGreaterEqual(len(catalog), 18)
        method = ("method", self.n)
        self.assertEqual(json.loads(self.cli(*method, "list")).keys(), catalog.keys())
        step = json.loads(self.cli(*method, "show", "six_sigma", "--step", "measure"))
        self.assertEqual(step["step"]["id"], "measure")
        procedure = json.loads(self.cli(*method, "show", "six_sigma"))["practice"]
        self.assertEqual(step["inputs"], procedure["steps"][0]["output"])
        self.assertEqual(step["terms"], procedure["terms"])
        self.assertNotIn("practice", step)
        self.cli(*method, "show", "six_sigma", "--step", "invalid", fail=True)
        source = self.case.components / "management_methods/methods/management/lean.methodology"
        source.write_text("сломано")
        self.assertEqual(catalog, self.manage("methods"))
        self.cli(
            "compose",
            "broken",
            "--goal",
            "Исследовать",
            "--entry",
            PM,
            "--part",
            "management_methods",
            "--service",
            "jebiga_staffing",
            "--from",
            self.case.components,
            fail=True,
        )
        tracks = {"line": {"facts": {"variation": self.observed("Повторные задержки"),
                                      "repeatable": self.observed("Журнал выдачи")}}}
        path = self.file("tracks.json", tracks)
        report = self.manage("assess", path)["line"]
        self.assertEqual(report["gaps"]["six_sigma"]["missing"], ["measurements"])
        self.assertNotIn("six_sigma", report["options"])
        tracks["line"]["facts"]["measurements"] = self.observed("Замеры за две смены")
        self.assertIn("six_sigma", self.manage("assess", self.file(path.name, tracks))["line"]["options"])
        tracks["line"]["facts"]["waste"] = self.observed("Повторное заполнение")
        self.assertEqual(
            self.manage("assess", self.file(path.name, tracks))["line"]["shortlist"]["improvement"],
            ["lean_six_sigma"],
        )
        for key, method in catalog.items():
            facts = {k: self.observed("Свидетельство " + k) for k in method["when"]}
            tracks[key] = {"facts": facts, "choice": [key]}
        report = self.manage("assess", self.file(path.name, tracks))
        for key in catalog:
            self.assertIn(key, report[key]["options"])
        tracks["agile"]["facts"]["irreversible"] = self.observed("Предстоит литьё")
        self.manage("assess", self.file(path.name, tracks), fail=True)

    def test_local_method_and_simple_management(self):
        target = self.task.parents[1] / "extensions"
        target.mkdir(exist_ok=True)
        demo = target / "sample.methodology"
        demo.write_text((ROOT / "examples/management/sample.methodology").read_text())
        self.cli(
            "compose",
            "small",
            "--goal",
            "Проверить инструкцию",
            "--entry",
            PM,
            "--part",
            "management_methods",
            "--service",
            "jebiga_staffing",
            "--from",
            self.case.components,
        )
        self.cli("new", "--team", "small")
        methods = self.cli("manage", "JEBIGA-002", "methods")
        self.assertIn("sample", json.loads(methods))
        self.cli("compose", "pilot", "--goal", "Испытать инструкцию", "--entry", PM,
                 "--method", "sample", "--from", self.case.components)
        self.cli("new", "--team", "pilot")
        self.assertEqual(set(json.loads(self.cli("method", "JEBIGA-003", "list"))), {"sample"})
        self.cli("manage", "JEBIGA-003", "methods", fail=True)
        self.assertNotIn("sample", self.manage("methods"))
        self.assertNotIn(DIRECTOR, self.cli("context", "JEBIGA-002"))
        self.assertEqual(self.cli("manage", "JEBIGA-002", "methods"), methods)
        self.assertNotIn("execution", (self.task.parent / "JEBIGA-002/team/small.team").read_text())
        (self.task.parent / "JEBIGA-002/observations.md").write_text(
            (ROOT / "examples/management/observations.md").read_text())
        self.assertIn(
            "project",
            json.loads(self.cli("manage", "JEBIGA-002", "assess", ROOT / "examples/management/tracks.json")),
        )

    def test_incompatible_cycles_and_missing_employee(self):
        selection = {
            "route": {
                "facts": {
                    "stable": "Условия известны",
                    "sequential": "Сборка",
                    "traceable": "Проверка",
                    "verification": "Протокол",
                },
                "choice": ["waterfall", "v_model"],
            }
        }
        selection["route"]["facts"] = {k: self.observed(v) for k, v in selection["route"]["facts"].items()}
        self.manage("assess", self.file("choices.json", selection), fail=True)
        selection["route"].update(facts={"unknown": "Нет исполнителя"}, choice=[])
        report = self.manage("assess", self.file("choices.json", selection))
        self.assertEqual(report["route"]["options"], {})
        self.assertEqual(self.manage("status")["version"], 0)
        self.cli("brief", self.n, "--work", "MANAGE", fail=True)
        self.assertFalse((self.task / "management-history.json").exists())

    def test_negative_evidence_and_unknown_status_do_not_select_methods(self):
        facts = {"repeatable": self.observed("Проверка повторяется"), "variation": self.observed("Есть разброс"),
                 "measurements": "Измерений нет, исходные данные не собирали.",
                 "traceable": "Связи с требованиями отсутствуют", "verification": "Проверки не предусмотрены."}
        for value in (None, "unknown", "absent", "conflict"):
            if value:
                facts["measurements"] = dict(self.observed("Измерений нет"), status=value)
            options = self.manage("assess", self.file("negative.json", {"one": {"facts": facts}}))["one"]["options"]
            self.assertFalse({"six_sigma", "v_model"} & options.keys())
        for bad in ("Измерений нет", "No measurements", "Подмена цитаты"):
            facts["measurements"] = {"status": "confirmed", "source": "observations.md", "quote": bad}
            self.manage("assess", self.file("negative.json", {"one": {"facts": facts}}), fail=True)

    def test_consent_and_calculation_are_bound_to_evidence(self):
        path = self.setup_plan()
        self.cli("method", self.n, "grant", "agile", "MANAGE", fail=True)
        data = json.loads(path.read_text())
        original = data["tracks"]["line"]["facts"]
        original["stable"] = "Заказчик утвердил редакцию, тираж, комплектность, место и срок."
        self.assertIn("согласования", self.cli("manage", self.n, "assess",
                      self.file("check.json", data["tracks"]), fail=True))
        evidence = self.task / "approval.md"
        evidence.write_text("Согласую описание задачи v1. Макета пока нет.")
        record = dict(object="макет", version="v1", source=evidence.name, quote="Согласую описание задачи v1.")
        original["stable"] = record
        self.cli("manage", self.n, "assess", self.file("check.json", data["tracks"]), fail=True)
        record["object"] = "описание задачи"
        request = ("manage", self.n, "propose", path, "--base", "0")
        for field, bad in (("overhead", "Смета 200 + 40 + 660 = 840."), ("reason", "Проверить резерв.")):
            self.file(path.name, dict(data, **{field: bad}))
            message = self.cli(*request, "--for-review", fail=True)
            self.assertIn("равенстве" if field == "overhead" else "резерва", message)
        formula = dict(name="cost", formula="200 + 40 + 660", value="840", unit="шт", basis="Ведомость")
        data["calculations"] = [formula]
        self.file(path.name, data)
        self.assertIn("формулой", self.cli(*request, "--for-review", fail=True))
        formula["value"] = "900"
        data["assignments"] = [dict(owner="lead", action="Сверить", object="остаток резерва №3",
                                    source="budget status", due="до запуска", acceptance="Доступно 5 кредитов",
                                    stop="При дефиците отменить передачу")]
        incomplete = dict(data["assignments"][0])
        delegated = dict(incomplete, owner="заказчик", action="Разработать", object="процедуру проверки")
        self.file(path.name, dict(data, assignments=[delegated]))
        self.assertIn("исполнителя команды", self.cli(*request, "--for-review", fail=True))
        delegated.update(owner="lead", action="Спросить", object="у заказчика, как обеспечить проверку")
        self.file(path.name, dict(data, assignments=[delegated]))
        self.assertIn("сама определяет", self.cli(*request, "--for-review", fail=True))
        del incomplete["stop"]
        self.file(path.name, dict(data, assignments=[incomplete]))
        self.assertIn("stop", self.cli(*request, "--for-review", fail=True))
        self.file(path.name, data)
        self.assertIn("--review", self.cli(*request, fail=True))
        self.assertEqual(self.manage("status")["version"], 0)
        self.manage("propose", path)
        preview = self.cli("manage", self.n, "preview")
        self.assertIn("200 + 40 + 660 = 900", preview)
        self.assertIn("остаток резерва №3", preview)
        self.assertIn("Согласую описание задачи v1.", preview)
        evidence.write_text("Прошу пересмотреть задачу.")
        self.cli("manage", self.n, "preview", fail=True)
        self.manage("decide", "approve", "--statement", "Принимаю", fail=True)

    def test_customer_questions_remain_within_customer_authority(self):
        command = ("manage", self.n, "question")
        item = {
            "kind": "resource",
            "proposal": "Предлагаем гасить пропуск на выходе.",
            "check": "Проверим повторный вход и передачу пропуска.",
            "stop": "Если возможен второй голос, отложим подсчёт.",
            "question": "Какие пропуска уже входят в аренду?",
        }
        output = self.cli(*command, self.file("request.json", item))
        self.assertIn(item["check"], output)
        self.assertIn(item["question"], output)
        for bad in ({"kind": "method"}, {"check": ""}, {"question": "Как обеспечить защиту от повторов?"},
                    {"question": "Есть пропуска? Как это устроено?"}, {"question": "How do we design the test?"},
                    {"proposal": "Как обеспечить точность?"}, {"stop": item["check"]},
                    {"question": "Как защититься от повторных голосов?"}, {"proposal": "Смета 200 + 10 = 210."}):
            self.cli(*command, self.file("request.json", dict(item, **bad)), fail=True)
        self.assertEqual(self.manage("history"), [])

    def test_pending_and_approved_decisions_follow_exact_memory_versions(self):
        path = self.setup_plan()
        data = json.loads(path.read_text())
        request = ("manage", self.n, "propose", path, "--base", "0", "--for-review")

        def put(scope, name, title, *args):
            self.cli("memory", scope, "put", name, "--kind", "decision", "--author", "owner",
                     "--source", "R1", *args, stdin=title)

        put("project", "goal", "Изучить спрос")
        put(self.n, "metric", "Повторное посещение", "--depends", "project:goal@1")
        self.assertIn("basis_refs", self.cli(*request, fail=True))
        data["basis_refs"] = [self.n + ":metric@1"]
        data["questions"] = [{
            "kind": "resource", "proposal": "Разделим потоки.", "check": "Замерим ожидание.",
            "stop": "Если проход закрыт, остановим опыт.", "question": "Какие входы доступны?",
        }]
        self.file(path.name, dict(data, reason="Как обеспечить защиту от повторных голосов?"))
        self.assertIn("questions", self.cli(*request, fail=True))
        self.manage("propose", self.file(path.name, data))
        put("project", "unrelated", "Оформить афишу")
        self.assertIn("Какие входы доступны?", self.cli("manage", self.n, "preview"))
        put("project", "goal", "Проверить перевод", "--base", "1")
        state = self.manage("status")
        self.assertEqual((state["phase"], state["recorded_phase"]), ("stale", "propose"))
        self.assertIn("project:goal", state["hold"])
        self.cli("manage", self.n, "preview", fail=True)
        self.manage("decide", "approve", "--statement", "Да", fail=True)
        self.assertEqual(len(self.manage("history")), 1)
        self.manage("suspend", "--reason", "Смена цели")
        self.manage("decide", "approve", "--statement", "Да", fail=True)
        self.manage("propose", path, "--for-review", fail=True)
        put(self.n, "metric", "Сверка", "--base", "1", "--depends", "project:goal@2")
        self.manage("propose", path, "--for-review", fail=True)
        data.update(goal="Проверить перевод", basis_refs=[self.n + ":metric@2"])
        self.manage("propose", self.file(path.name, data))
        self.manage("decide", "approve", "--statement", "Новая цель")
        self.approve_audit()
        self.step("A", "assign")
        self.step("A", "start")
        self.cli("brief", self.n, "--work", "A")
        put(self.n, "metric", "Другой критерий", "--base", "2")
        self.assertEqual(self.manage("status")["phase"], "stale")
        portfolio = self.manage("portfolio")
        self.assertEqual(portfolio["projects"][self.n]["phase"], "stale")
        self.assertIn("observer", portfolio["busy"])
        self.assertIn("stale", self.cli("context", self.n))
        self.step("A", "submit", "--proof", self.proof.name, fail=True)
        self.cli("brief", self.n, "--work", "A", fail=True)
        self.cli("plan", self.n, "handoff", fail=True)
        self.cli("result", self.n, stdin="Готово", fail=True)
        self.manage("suspend", "--reason", "Уточнить критерий")
        self.assertEqual(self.manage("history")[-1]["proposal"], 3)

    def setup_plan(self):
        self.cli("budget", "set", "--limit", "credit=100", "--decision", "Лимит")
        self.member("lead", PM)
        self.member("executive", DIRECTOR)
        self.member("observer", "jebiga_qa")
        self.grant("MANAGE", "lead", ["delivery", "tailoring", "apply_lean"], self.methods / "management/manage.toml")
        self.grant("STRATEGY", "executive", ["strategy", "tailoring", "apply_lean"], self.methods / "management/strategy.toml")
        self.grant("CHAPTER", "lead", ["delivery"])
        p = ("plan", self.n)
        chapters = [{"id": "entry", "title": "Выдача", "work": "CHAPTER", "depends": []}]
        spec = {"title": "Выставка", "limits": {"credit": 30}, "chapters": chapters}
        self.cli(*p, "outline", self.file("outline.json", spec), "--base", "0")
        jobs = [
            {
                "id": k,
                "result": "Результат " + k,
                "inputs": "Карточка",
                "acceptance": "Проверка",
                "stop": "Нет данных",
                "required": {"delivery": 2},
                "depends": ["A"] if k == "B" else [],
                "cost": {"credit": 5},
            }
            for k in "ABC"
        ]
        data = {
            "body": "Очередь у входа",
            "sources": [{"title": "Смета", "ref": "cost.md", "locator": "1"}],
            "tasks": jobs,
        }
        self.cli(*p, "submit", "entry", self.file("entry.json", data), "--base", "0")
        self.cli(*p, "review", "entry", "1", "approve", "--statement", "Принимаю")
        self.cli(*p, "build")
        for work in "ABC":
            self.grant(work, "observer", ["delivery"])
        proposal = {
            "goal": "Сократить ожидание",
            "authority": "В пределах этапа",
            "overhead": "5 кредитов",
            "alternatives": "Одна очередь",
            "reason": "Часы пик",
            "wip": 2,
            "tracks": {
                "line": {"facts": {"waste": self.observed("Данные вводят дважды")}, "choice": ["lean"],
                         "reason": "Повторная проверка"}
            },
            "jobs": {k: {"track": "line", "minutes": 10, "priority": 1} for k in "ABC"},
        }
        proposal["jobs"]["B"]["control"] = {
            "risk": "low", "complexity": "simple", "reversible": True, "uncertainty": "clear",
            "obligations": [], "reason": "Сверить метку с утверждённым образцом",
            "check": {"kind": "text", "expected": json.dumps({"result": "B"})},
        }
        proposal["jobs"]["C"]["control"] = dict(
            proposal["jobs"]["B"]["control"], risk="high", reason="Обязательная приёмка",
            check={"kind": "text", "expected": json.dumps({"result": "C"})},
        )
        return self.file("proposal.json", proposal)

    def approve_audit(self):
        adapter = self.case.home / "judge.py"
        adapter.write_text(test_audit.ADAPTER)
        self.cli("runtime", "add", "audit_rt", "--adapter", adapter, "--model", "premium")
        self.cli(
            "employee",
            "register",
            "iris",
            test_audit.ROLE,
            "--runtime",
            "audit_rt",
            "--access",
            "flagship",
            "--cost",
            "5",
            "--basis",
            "Испытание",
        )
        self.member("iris", test_audit.ROLE)
        a = ("audit", self.n)
        job = json.loads(
            self.cli(
                *a,
                "open",
                "final",
                "business-plan.json",
                "--author",
                "lead",
                "--source",
                "cost.md",
                "--auditor",
                "iris",
                "--basis",
                "Проверка",
            )
        )
        work = test_audit.WORK
        self.cli("budget", "overhead", self.n, f"trial.{job['candidate']}", ROOT / "examples/audit/trial.toml")
        self.case.issue(work, "iris", "Проба")
        run = json.loads(self.cli("run", self.n, "--work", work, "--trial", "iris", stdin="Проба"))
        q = ("qualify", self.n)
        for skill, level in job["required"].items():
            self.cli(
                *q,
                "record",
                work,
                "iris",
                skill,
                str(level),
                "pass",
                "--run-id",
                run["id"],
                "--observed",
                "Сверил",
                "--reviewer",
                "jebiga_staffing",
                "--proof",
                "cost.md",
            )
        self.cli("budget", "estimate", self.n, work, "iris", TARIFF)
        self.cli(*q, "admit", work, "iris", "--reason", "Допущен")
        self.cli("budget", "reserve", self.n, work)
        self.cli(*a, "run", "1")
        self.cli(*a, "decide", "1", "proceed", "--statement", "Начать", "--accept-risks")

    def step(self, work, event, *args, fail=False):
        return self.manage("step", work, event, *args, "--reason", "Проверка", fail=fail)

    def test_execution(self):
        path = self.setup_plan()
        bad = json.loads(path.read_text())
        bad["tracks"]["line"].update(
            facts={"repeatable": "Журнал", "variation": "Разброс", "measurements": "Пробы"}, choice=["six_sigma"]
        )
        self.manage("propose", self.file("missing.json", bad), fail=True)
        conflict = json.loads(path.read_text())
        conflict["jobs"]["B"]["control"]["uncertainty"] = "conflict"
        self.manage("propose", self.file("conflict.json", conflict), fail=True)
        self.manage("propose", path)
        self.cli("manage", self.n, "decide", "approve", "--statement", "Да", "--base", "0", fail=True)
        preview = self.cli("manage", self.n, "preview")
        self.assertIn("flowchart TD", preview)
        self.assertIn("[Lean]", preview)
        self.manage("decide", "revise", "--statement", "Проверить")
        self.manage("propose", path)
        self.manage("decide", "approve", "--statement", "Согласовано")
        self.step("A", "assign", fail=True)
        self.approve_audit()
        self.assertIn("schedule", json.loads(self.cli("plan", self.n, "handoff")))
        status = self.manage("status")
        self.assertEqual(status["critical_path"], ["A", "B"])
        self.assertEqual([status["jobs"][job]["mode"] for job in "ABC"],
                         ["independent", "automatic", "independent"])
        self.assertEqual(status["critical_minutes"], 20)
        self.assertEqual(status["dependency_ready"], ["A", "C"])
        self.step("B", "assign", fail=True)
        self.step("A", "assign")
        self.step("C", "assign", fail=True)
        self.cli("brief", self.n, "--work", "A", fail=True)
        self.step("A", "start")
        self.step("A", "forecast", "--remaining", "16")
        self.assertEqual(self.manage("status")["critical_minutes"], 26)
        self.assertIn("Опишите путь", self.cli("brief", self.n, "--work", "A"))
        self.step("A", "block")
        self.step("A", "assign")
        self.step("A", "start")
        result = self.task / "answer.md"
        result.write_text("200 + 40 + 660 = 840")
        self.step("A", "submit", "--proof", result.name, "--for-review", fail=True)
        result.write_text("200 + 660 = 860")
        self.step("A", "submit", "--proof", result.name, fail=True)
        result.write_text("Первая версия")
        finish = ("qualify", self.n, "finish", "A", "--proof", result.name, "--reason", "Проверено")
        self.cli(*finish, fail=True)
        self.step("A", "submit", "--proof", result.name)
        self.step("A", "accept", "--reviewer", "observer", fail=True)
        result.write_text("Уточнение. 200 + 660 = 860")
        self.step("A", "accept", "--reviewer", "lead", fail=True)
        self.step("A", "revise", "--reviewer", "lead")
        self.step("A", "start")
        draft = json.loads(self.cli("manage", self.n, "step", "A", "submit", "--proof", result.name,
                                    "--base", str(self.version), "--reason", "Проверка", "--for-review"))
        self.assertEqual(draft["figures"]["numbers"], ["200", "660", "860"])
        draft.update(reviewer="checker", decision="confirm", evidence="Сверены обе позиции сметы")
        self.step("A", "submit", "--proof", result.name, "--review", self.file("check-submit.json", draft))
        self.step("A", "accept", "--reviewer", "lead")
        self.assertEqual(json.loads(self.cli(*finish))["verification"]["reviewer"], "checker")
        self.assertEqual(self.manage("status")["dependency_ready"], ["B", "C"])
        self.assertEqual(self.manage("portfolio")["busy"], {})
        self.step("B", "assign")
        self.step("B", "start")
        result.write_text("Подмена")
        self.cli("brief", self.n, "--work", "B", fail=True)
        result.write_text("Уточнение. 200 + 660 = 860")
        sample = {
            "change": "Один контроль",
            "metric": "Время",
            "unit": "мин",
            "direction": "lower",
            "before": 20,
            "after": 12,
            "quality_metric": "Доля без ошибок",
            "quality_before": 98,
            "quality_after": 90,
            "evidence": "cost.md",
            "conditions": "Одна смена",
        }
        self.assertEqual(self.manage("improve", self.file("sample.json", sample))["recommendation"], "review")
        sample.update(before=0.3, after=0.1)
        self.assertEqual(self.manage("improve", self.file("sample.json", sample))["delta"], "-0.2")
        self.manage("suspend", "--reason", "Изменилась цель")
        self.cli("brief", self.n, "--work", "B", fail=True)
        self.manage("propose", path)
        self.manage("decide", "approve", "--statement", "Новая редакция")
        self.assertEqual(self.manage("status")["closed"], 1)
        self.cli("result", self.n, stdin="Рано", fail=True)
        for work in "BC":
            self.step(work, "assign")
            self.step(work, "start")
            evidence = self.file(work + ".json", {"result": work})
            if work == "B":
                self.step(work, "submit", "--proof", "cost.md", fail=True)
            self.step(work, "submit", "--proof", evidence.name)
            if work == "B":
                self.assertEqual(self.manage("status")["jobs"]["B"]["state"], "accepted")
            else:
                self.step(work, "accept", "--reviewer", "executive")
            self.cli("qualify", self.n, "finish", work, "--proof", evidence.name, "--reason", "Принято")
        self.assertEqual(self.manage("status")["critical_minutes"], 0)
        self.cli("result", self.n, stdin="Нет протокола", fail=True)
        method_report(self.case, "lean", "line", self.manage("status")["method_context"], "MANAGE", "STRATEGY")
        for work in ("CHAPTER", "MANAGE", "STRATEGY"):
            self.cli("qualify", self.n, "finish", work, "--proof", "cost.md", "--reason", "Принято")
        for r in json.loads(self.cli("budget", "status"))["active"]:
            self.cli("budget", "close", str(r["id"]), "--reason", "Сверено")
        self.cli("result", self.n, stdin="Принято")
        self.assertEqual(self.manage("portfolio")["projects"], {})
        self.manage("suspend", "--reason", "Завершено", fail=True)
