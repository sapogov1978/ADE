"""Проверка установленной команды, аудита и решения заказчика без сети."""

import json
import unittest

import test_releases

ROLE = "jebiga_project_auditor"
WORK = "PROJECT_AUDIT"
ADAPTER = """
import json, sys
r = json.load(sys.stdin)
out = dict(api=1, model=r['model'])
if r['action']=='describe':
    out.update(available=True, adapter='judge', version='1.0.0', engine='judge1',
               delivery='local', tools=['new_context', 'read_only', 'reasoning_max'])
else:
    assert 'Отчитывайтесь непосредственно перед заказчиком' in r['instructions']
    result = 'Срок не соответствует смете'
    if r['purpose']=='work':
        files = json.loads(r['context'])['files']
        assert set(files)=={'business-plan.json','cost.md'}
        finding = dict(severity='critical', source='cost.md', locator='строка 1', finding='Два дня вместо пяти',
                       impact='Не хватит средств', recommendation='Пересмотреть расчёт')
        result=json.dumps(dict(verdict='stop',summary='Дефицит',findings=[finding]))
    out.update(id=r['id'],result=result,usage={'tokens':4})
print(json.dumps(out))
"""


class TestAudit(unittest.TestCase):
    def setUp(self):
        self.case = case = test_releases.TestReleases()
        self.addCleanup(case.doCleanups)
        case.setUp()
        case.staffed_project("assurance", "Сопоставить план с материалами проверки", test_releases.ANALYST,
                             parts=("interview", "audit"))
        case.prepare_problem()
        self.task = case.first
        self.doc = self.task / "business-plan.json"
        self.doc.write_text('{"days": 5}')
        (self.task / "cost.md").write_text("Два дня")
        self.open = (
            "open",
            "final",
            self.doc.name,
            "--source",
            "cost.md",
            "--auditor",
            "iris",
            "--basis",
            "Испытана",
        )
        self.adapter = case.home / "judge.py"
        self.adapter.write_text(ADAPTER)
        self.cli("runtime", "add", "audit_rt", "--adapter", self.adapter, "--model", "premium")
        self.cli(
            "employee",
            "register",
            "iris",
            ROLE,
            "--runtime",
            "audit_rt",
            "--access",
            "flagship",
            "--cost",
            "5 единиц",
            "--basis",
            "Испытана",
        )
        case.propose("recruitment", ROLE, "--employee", "iris")
        case.staff("approve", "1", "--decision", "Проверить независимо")

    def cli(self, *args, **kwargs):
        return self.case.run_cli(self.case.cli, *args, **kwargs)

    def audit(self, *args, **kwargs):
        value = self.cli("audit", self.task.name, *args, **kwargs)
        if not kwargs.get("fail"):
            return json.loads(value)

    def test_final_audit(self):
        self.check_final_audit(managed=False)

    def test_assembled_plan_needs_permission_to_proceed(self):
        self.doc.unlink()
        self.case.admit_analyst("2")
        self.check_final_audit(managed=True)

    def check_final_audit(self, managed):
        self.audit(*self.open, "--author", "lead", fail=True)
        self.case.record_interview(approval="Все верно", draft_version=1)
        if managed:
            command = ("plan", self.task.name)
            examples = test_releases.ROOT / "examples/plan"
            spec = json.loads((examples / "outline.json").read_text())
            spec["chapters"] = [dict(spec["chapters"][1], depends=[])]
            (self.task / "outline.json").write_text(json.dumps(spec))
            self.cli(*command, "outline", self.task / "outline.json", "--base", "0")
            chapter = (examples / "design.json").read_text().replace("observations.md", "cost.md")
            (self.task / "design.json").write_text(chapter)
            self.cli(*command, "submit", "design", self.task / "design.json", "--base", "0")
            self.audit(*self.open, "--author", "lead", fail=True)
            self.cli(*command, "review", "design", "1", "approve", "--statement", "Согласовано")
            self.cli(*command, "build")
        original = self.doc.read_text()
        self.audit(*self.open, "--author", "IRIS", fail=True)
        self.audit(*self.open, "--author", "lead", "--source", "../private.md", fail=True)
        job = self.audit(*self.open, "--author", "lead")
        self.assertEqual(job["required"], {"project_audit": 3, "fact_checking": 2, "estimate_review": 2})
        task = self.task.name
        self.audit("decide", "1", "proceed", "--statement", "Начать", fail=True)
        self.audit("run", "1", fail=True)
        q = ("qualify", task)
        b = ("budget",)
        self.cli(*q, "admit", WORK, "iris", "--reason", "Рано", fail=True)
        examples = test_releases.ROOT / "examples" / "audit"
        estimate = examples / "review.toml"
        self.cli(*b, "set", "--limit", "credit=20", "--decision", "Лимит")
        trial = ("run", task, "--work", WORK, "--trial", "iris")
        self.case.issue(WORK, "iris", (examples / "trial.txt").read_text())
        self.cli(*trial, stdin="Проба", fail=True)
        h = json.loads(self.cli(*b, "overhead", task, f"trial.{job['candidate']}", examples / "trial.toml"))
        row = json.loads(self.cli(*trial, stdin=(examples / "trial.txt").read_text()))
        self.cli(*b, "close", str(h["id"]), "--reason", "Проба завершена")
        (self.task / "proof.md").write_text("Протокол проверки")
        for skill, level in job["required"].items():
            self.cli(
                *q,
                "record",
                WORK,
                "iris",
                skill,
                str(level),
                "pass",
                "--run-id",
                row["id"],
                "--observed",
                "Нашёл ошибку",
                "--reviewer",
                "jebiga_staffing",
                "--proof",
                "proof.md",
            )
        self.cli(*b, "estimate", task, WORK, "iris", estimate)
        self.cli(*q, "admit", WORK, "iris", "--reason", "Проверено")
        self.audit("run", "1", fail=True)
        reserve = json.loads(self.cli(*b, "reserve", task, WORK))
        self.cli("run", task, "--work", WORK, stdin="Подмена задания", fail=True)
        self.cli(*q, "finish", WORK, "--proof", "proof.md", "--reason", "Обойти проверку", fail=True)
        report = self.audit("run", "1")
        self.assertEqual(report["report"]["verdict"], "stop")
        self.assertEqual(reserve["id"], report["reservation"])
        self.audit("run", "1", fail=True)
        self.audit("decide", "1", "proceed", "--statement", "Согласовано", fail=True)
        self.cli("result", task, stdin="До решения", fail=True)
        self.cli(*b, "close", str(reserve["id"]), "--reason", "Завершено")
        self.audit(
            "decide",
            "1",
            "revise",
            "--statement",
            "Исправить смету",
            "--correction-work",
            "unknown",
            fail=True,
        )
        self.audit("decide", "1", "approve", "--statement", "Утверждаю с рисками", "--accept-risks")
        self.cli("result", task, stdin="Готово", fail=True)
        if managed:
            self.cli(*command, "handoff", fail=True)
        self.audit("decide", "1", "proceed", "--statement", "Принимаю риски. Начинайте", "--accept-risks")
        if managed:
            self.assertEqual(json.loads(self.cli(*command, "handoff"))["tasks"][0]["id"], "ROUTE")
            self.assertIn("analyst_a", self.audit("show")["latest"]["authors"])
        self.assertIsNone(self.audit("show")["blocked"])
        self.assertEqual(len(self.audit("history")[0]["decisions"]), 2)
        self.assertIn("Дефицит", self.cli("context", task))
        self.doc.write_text('{"days":6}')
        self.assertTrue(self.audit("show")["blocked"])
        self.cli("result", task, stdin="Подмена плана", fail=True)
        self.doc.write_text(original)
        receipt = self.task / report["proof"]
        raw = receipt.read_text()
        receipt.write_text("Подмена заключения")
        self.cli("result", task, stdin="Подмена", fail=True)
        receipt.write_text(raw)
        if managed:
            self.cli(*command, "outline", self.task / "outline.json", "--base", "1")
            self.cli(*command, "handoff", fail=True)
            self.cli(*command, "build")
            self.cli(*command, "handoff", fail=True)
        else:
            self.cli("result", task, stdin="Проверка выполнена")

    def test_model_requirements_and_rechecks(self):
        self.case.record_interview(approval="Верно", draft_version=1)
        self.assertIn("итоговый аудит", self.audit("show")["blocked"])
        self.adapter.write_text(ADAPTER.replace("'reasoning_max'", "'other'"))
        self.cli("runtime", "add", "low", "--adapter", self.adapter, "--model", "small")
        self.cli(
            "employee",
            "register",
            "sub",
            ROLE,
            "--runtime",
            "low",
            "--cost",
            "2",
            "--access",
            "flagship",
            "--basis",
            "Кандидат",
        )
        self.case.propose("recruitment", ROLE, "--employee", "sub")
        self.case.staff("approve", "2", "--decision", "Проверить")
        self.audit(
            "open",
            "requested",
            self.doc.name,
            "--source",
            "cost.md",
            "--auditor",
            "sub",
            "--author",
            "lead",
            "--basis",
            "Сравнение",
            fail=True,
        )
        self.assertEqual(self.audit("history"), [])
        job = self.audit(*self.open, "--author", "lead")
        self.cli("run", self.task.name, "--work", WORK, "--trial", "iris", stdin="Проверить", fail=True)
        self.cli("qualify", self.task.name, "candidate", WORK, "sub", "--basis", "Дешевле", fail=True)
        self.assertEqual(job["model"], "premium")
        self.assertEqual(self.audit(*self.open, "--author", "lead")["revision"], 2)
        self.audit("decide", "1", "proceed", "--statement", "Старое поручение", fail=True)
        self.cli("runtime", "add", "audit_rt", "--adapter", self.adapter, "--model", "small", "--replace")
        self.audit(*self.open, "--author", "lead", fail=True)
        self.assertEqual(len(self.audit("history")), 2)


class TestAuditRules(unittest.TestCase):
    def test_independent_adapter_selects_highest_individual_effort(self):
        import importlib.util
        from unittest.mock import patch

        spec = importlib.util.spec_from_file_location(
            "review_adapter", test_releases.ROOT / "examples/audit/codex_review.py"
        )
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        levels = [dict(effort=k) for k in ["max", "ultra", "xhigh", "high"]]
        catalog = json.dumps(dict(models=[dict(slug="premium", supported_reasoning_levels=levels)]))
        reply = (
            '{"type":"item.completed","item":{"type":"agent_message","text":"ok"}}\n{"type":"turn.completed"}'
        )
        with (
            patch.object(module.shutil, "which", return_value="codex"),
            patch.object(module.subprocess, "run") as run,
        ):
            run.side_effect = [type("Reply", (), dict(stdout=t)) for t in (catalog, reply, catalog)]
            result = module.handle(
                dict(action="run", model="premium", instructions="Проверка", context="Материал", id="a")
            )
            self.assertEqual(result["result"], "ok")
            args = run.call_args_list[1].args[0]
            self.assertIn('model_reasoning_effort="max"', args)
            self.assertIn("--ephemeral", args)
            self.assertIn("read-only", args)
            self.assertRaises(ValueError, module.settings, "codex", "other")

    def test_customer_can_limit_rework_and_report_must_point_to_a_source(self):
        import sys
        import tempfile
        from pathlib import Path
        from types import SimpleNamespace
        from unittest.mock import patch

        with patch.object(
            sys, "path", [str(test_releases.ROOT / test_releases.SKILL / "scripts"), *sys.path]
        ):
            from policy import audit
        files = {"cost.md": "Смета"}
        issue = dict(
            severity="major",
            source="other.md",
            locator="стр. 1",
            finding="Ошибка",
            impact="Дефицит",
            recommendation="Сверить цену",
        )
        raw = dict(verdict="revise", summary="Ошибка", findings=[issue])
        with self.assertRaises(ValueError):
            audit.check_report(json.dumps(raw), files)
        issue["source"] = "cost.md"
        self.assertEqual(audit.check_report(json.dumps(raw), files), raw)
        with tempfile.TemporaryDirectory() as name:
            task = Path(name)
            (task / "report.json").write_text(json.dumps(raw))
            (task / "cost.md").write_text("Смета")
            definition = dict(
                work=WORK,
                revision=1,
                id=1,
                action="define",
                audit=dict(
                    kind="interim",
                    document="cost.md",
                    files={"cost.md": audit.proof(task, "cost.md")},
                    handoff="version",
                ),
            )
            finished = dict(
                work=WORK,
                revision=1,
                action="finish",
                report=raw,
                proof="report.json",
                checksum=audit.proof(task, "report.json"),
                reservation=10,
            )
            state = SimpleNamespace(
                task=task,
                log=[definition, finished],
                profiles={WORK: definition, "FIX": dict(id=2, digest="one")},
                event=lambda action, work, **k: dict(action=action, work=work, **k),
            )
            rule = dict(work=WORK, plan="business-plan.json")
            args = SimpleNamespace(
                revision=1,
                outcome="revise",
                statement="Исправить расчёт",
                accept_risks=False,
                correction_work=["FIX"],
            )
            state.log.append(audit.decide(state, rule, audit.reviews(state, rule)[0], args))
            audit.gate(state, rule, "version", "FIX")
            for work in ["OTHER", None]:
                self.assertRaises(ValueError, audit.gate, state, rule, "version", work)
            self.assertRaises(ValueError, audit.gate, state, rule, "changed", "FIX")
            state.profiles["FIX"]["digest"] = "two"
            self.assertRaises(ValueError, audit.gate, state, rule, "version", "FIX")
