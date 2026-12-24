"""Проверки ADR-0003 через установленный Core без Git и без встроенных ролей."""

import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


ROOT = Path(__file__).resolve().parents[1]
EXAMPLES = ROOT / "examples/qualification"
CATALOG = EXAMPLES / "competencies.toml"
SHOW = EXAMPLES / "exhibition.toml"
API = EXAMPLES / "reservation.toml"


class TestQualification(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.project = Path(temp.name)
        self.task = self.project / ".jebiga/tasks/JEBIGA-001"
        self.catalog = self.project / "catalog.toml"
        self.profile = self.project / "work.toml"
        self.cli = self.project / ".agents/skills/jebiga/scripts/jebiga.py"
        self.command("--core", "--module", "management", ".", script=ROOT / "install.py")
        self.extensions = self.project / ".jebiga/extensions"
        for role in ("jebiga_author", "jebiga_observer", "jebiga_other"):
            (self.extensions / f"{role}.agent").write_text(
                f'name="{role}"\ndescription="Исполнитель"\ndeveloper_instructions="Инструкция {role}"')
        self.command("new")
        self.file = self.task / "proof.md"
        self.file.write_text("Протокол испытаний с контрольными примерами.")
        self.journal = self.task / "qualifications.json"

    def command(self, *args, script=None, fail=False, stdin=None):
        result = subprocess.run([sys.executable, script or self.cli, *args], cwd=self.project,
                                env=dict(os.environ, PATH="", JEBIGA_HOME=""), capture_output=True,
                                text=True, input=stdin)
        self.assertNotIn("Traceback", result.stderr)
        self.assertEqual(result.returncode != 0, fail, result.stderr or result.stdout)
        return result.stderr if fail else result.stdout

    def q(self, *args, fail=False):
        result = self.command("qualify", "JEBIGA-001", *args, fail=fail)
        return result if fail else json.loads(result)

    def define(self, profile=SHOW, catalog=CATALOG, fail=False):
        return self.q("define", profile, "--catalog", catalog, fail=fail)

    def nominate(self, name, role="jebiga_author", work="E1", extra=()):
        return self.q("candidate", work, name, role, "--basis", "Проверены обязанности", *extra)

    def record(self, name, skill, level=2, work="E1", outcome="pass", path="proof.md", fail=False):
        return self.q("record", work, name, skill, str(level), outcome, "--reviewer", "judge",
                      "--observed", "Контрольный результат", "--proof", path, fail=fail)

    def admit(self, name, work="E1", fail=False):
        return self.q("admit", work, name, "--reason", "Критерии проверены", fail=fail)

    def test_late_consent_revocation_and_renewal_keep_trial(self):
        self.command("add", "JEBIGA-001", "jebiga_author")
        self.define()
        self.nominate("alice")
        self.record("alice", "exhibition_layout", 3)
        self.record("alice", "group_activity_design")
        self.record("alice", "observation_planning")
        first = self.admit("alice")
        brief = ("brief", "JEBIGA-001", "jebiga_author", "--work", "E1")
        def put(key, base=0, kind="authorization", *args):
            self.command("memory", "JEBIGA-001", "put", key, "--kind", kind, "--author", "owner",
                         "--source", "R", "--base", str(base), *args, stdin="Решение по работе.")
        def renew(version, fail=False):
            return self.q("admit", "E1", "alice", "--reason", "Проверены границы",
                          "--basis-ref", f"JEBIGA-001:scope.E1@{version}", fail=fail)
        put("scope.OTHER")
        self.command(*brief)
        put("goal")
        put("scope.E1", 0, "authorization", "--depends", "JEBIGA-001:goal@1")
        self.assertIn("--basis-ref", self.command(*brief, fail=True))
        self.admit("alice", fail=True)
        renew(1)
        self.command(*brief)
        put("scope.E1", 1, "revocation")
        self.command(*brief, fail=True)
        renew(1, fail=True)
        renew(2, fail=True)
        put("scope.E1", 2)
        self.assertEqual(renew(3)["evidence"], first["evidence"])
        self.command(*brief)
        put("goal", 1)
        self.command(*brief, fail=True)
        self.assertEqual(self.q("status")[0]["status"], "blocked")

    def test_profile_before_role_and_no_automatic_qualification(self):
        self.command("add", "JEBIGA-001", "jebiga_author")
        self.assertIn("Инструкция", self.command("brief", "JEBIGA-001", "jebiga_author"))
        self.assertEqual(self.define()["revision"], 1)
        self.assertEqual(self.define()["revision"], 1)
        self.assertEqual(self.q("compare", "E1")["recommended"], [])
        self.nominate("alice")
        self.admit("alice", fail=True)
        self.record("alice", "exhibition_layout", 3)
        self.record("alice", "group_activity_design")
        self.record("alice", "observation_planning", 1)
        self.assertIn("ниже", self.admit("alice", fail=True))
        self.command("brief", "JEBIGA-001", "jebiga_author", fail=True)
        self.command("brief", "JEBIGA-001", "jebiga_author", "--work", "E1", fail=True)
        self.command("result", "JEBIGA-001", stdin="Итог", fail=True)
        self.record("alice", "observation_planning")
        self.admit("alice")
        self.command("brief", "JEBIGA-001", "jebiga_observer", "--work", "E1", fail=True)
        self.assertIn("alice", self.command("brief", "JEBIGA-001", "jebiga_author", "--work", "E1"))
        self.command("new")
        self.assertEqual(json.loads(self.command("qualify", "JEBIGA-002", "status")), [])
        self.assertEqual(self.q("history", "E1")[-1]["action"], "admit")

    def test_changed_basis_blocks_previous_admission(self):
        put = ("memory", "project", "put", "purpose", "--kind", "decision", "--author", "owner", "--source", "R")
        self.command(*put, stdin="Построить космолёт для выставки")
        self.profile.write_text('basis_refs = ["project:purpose@1"]\n' + SHOW.read_text())
        self.define(self.profile)
        self.command("add", "JEBIGA-001", "jebiga_author")
        self.nominate("alice")
        for skill in ("exhibition_layout", "group_activity_design", "observation_planning"):
            self.record("alice", skill, 3 if skill == "exhibition_layout" else 2)
        self.admit("alice")
        self.command(*put, "--base", "1", stdin="Построить космолёт для полёта")
        self.assertEqual(self.q("compare", "E1")["recommended"], [])
        self.assertIn("project:purpose@2", self.q("status")[0]["reason"])
        self.command("brief", "JEBIGA-001", "jebiga_author", "--work", "E1", fail=True)
        self.define(self.profile, fail=True)
        self.assertEqual(self.q("history", "E1")[-1]["action"], "admit")

    def test_untrusted_evidence_and_revocation(self):
        self.define()
        self.command("add", "JEBIGA-001", "jebiga_author")
        self.nominate("judge")
        self.record("judge", "observation_planning", fail=True)
        self.nominate("alice")
        (self.task / "redirect").symlink_to(self.file)
        before = self.journal.read_bytes()
        for file in ("../proof.md", "redirect", "missing.md", "qualifications.json"):
            self.record("alice", "observation_planning", path=file, fail=True)
        self.assertEqual(before, self.journal.read_bytes())
        self.record("alice", "observation_planning")
        self.record("alice", "group_activity_design")
        self.admit("alice")
        self.file.write_text("Другой протокол")
        self.assertEqual(self.q("status")[0]["status"], "blocked")
        self.assertIn("изменился", self.admit("alice", fail=True))
        self.file.write_text("Протокол испытаний с контрольными примерами.")
        self.record("alice", "observation_planning", outcome="fail")
        self.command("brief", "JEBIGA-001", "jebiga_author", "--work", "E1", fail=True)
        self.assertIn("не пройдена", self.admit("alice", fail=True))

    def test_different_goals_and_unavailable_role_do_not_weaken_requirements(self):
        self.define()
        self.profile.write_text(
            'task="E2"\ndecision="R2"\nresult="Оценить исходные данные для доставки груза."\n'
            'role="jebiga_researcher"\n[required]\nsource_analysis=2\n')
        self.catalog.write_text(
            '[competencies.source_analysis]\ncategory="Исследование"\n'
            'description="Проверить полноту исходных данных"\n'
            'levels=["Перечислить источники","Выявить пробелы","Проверить выводы"]\n')
        self.define(self.profile, self.catalog)
        self.nominate("a", work="E2")
        self.record("a", "source_analysis", work="E2")
        self.command("add", "JEBIGA-001", "jebiga_author")
        self.assertIn("jebiga_researcher", self.admit("a", work="E2", fail=True))
        research = self.q("compare", "E2")
        self.assertEqual(research["required"], {"source_analysis": 2})
        self.assertEqual(research["recommended"], [])
        self.nominate("a")
        for skill in ("group_activity_design", "observation_planning"):
            self.record("a", skill)
        self.admit("a")
        self.assertEqual([r["status"] for r in self.q("status")], ["admitted", "blocked"])
        self.assertEqual(research, self.q("compare", "E2"))

    def test_ranking_access_independence_and_optional_skills(self):
        self.profile.write_text('access=["site"]\nindependent_of=["author"]\n' + SHOW.read_text())
        self.define(self.profile)
        self.command("add", "JEBIGA-001", "jebiga_author")
        for agent in ("author", "no_access", "a", "b", "outside"):
            self.nominate(agent, "jebiga_observer" if agent == "outside" else "jebiga_author",
                          extra=() if agent == "no_access" else ("--access", "site"))
            self.record(agent, "observation_planning")
            self.record(agent, "group_activity_design")
        self.record("outside", "exhibition_layout")
        self.assertEqual(self.q("compare", "E1")["recommended"], ["a", "b"])
        self.assertIn("independent", self.admit("author", fail=True))
        self.assertIn("site", self.admit("no_access", fail=True))
        self.admit("outside", fail=True)
        self.record("b", "exhibition_layout")
        self.assertEqual(self.q("compare", "E1")["recommended"], ["b"])
        self.admit("b")
        self.assertIn("admitted", self.command("context", "JEBIGA-001"))

    def test_transitive_dependencies_maximum_optional_and_cycles(self):
        self.profile.write_text(API.read_text().replace("fastapi = 2", "fastapi = 2\npython = 1"))
        data = CATALOG.read_text() + '\n[competencies.python.requires]\n2={postgresql_transactions=3}\n'
        self.catalog.write_text(data + '[competencies.pytest.requires]\n1={missing=2}\n')
        report = self.define(self.profile, self.catalog)
        self.assertEqual(report["required"], dict(python=2, postgresql_transactions=3, fastapi=2))
        self.assertIn("preferred.pytest", report["errors"])
        self.assertEqual(report["paths"]["required.fastapi"]["postgresql_transactions"],
                         "fastapi → python → postgresql_transactions")
        self.nominate("a", work="Z1")
        self.record("a", "fastapi", work="Z1")
        self.record("a", "postgresql_transactions", level=3, work="Z1")
        self.command("add", "JEBIGA-001", "jebiga_author")
        self.assertIn("python", self.admit("a", work="Z1", fail=True))
        self.record("a", "python", work="Z1")
        self.admit("a", work="Z1")
        self.catalog.write_text(data + '[competencies.postgresql_transactions.requires]\n3={fastapi=1}\n')
        self.assertIn("Цикл", self.define(self.profile, self.catalog)["errors"]["required.fastapi"])
        self.nominate("a", work="Z1")
        self.assertIn("Цикл", self.admit("a", work="Z1", fail=True))
        self.catalog.write_text(data.replace("postgresql_transactions=3", "unknown=1"))
        self.assertIn("unknown", self.define(self.profile, self.catalog)["errors"]["required.fastapi"])
        self.assertFalse(self.define()["errors"])

    def test_only_affected_checks_expire_and_explicit_decision_required(self):
        self.define(API)
        self.nominate("a", work="Z1")
        self.command("add", "JEBIGA-001", "jebiga_author")
        for skill in ("fastapi", "python", "postgresql_transactions"):
            self.record("a", skill, work="Z1")
        self.admit("a", work="Z1")
        self.profile.write_text(API.read_text().replace("R1", "R2"))
        self.assertEqual(self.define(self.profile)["revision"], 2)
        self.assertEqual(self.q("status")[0]["status"], "blocked")
        self.nominate("a", work="Z1")
        row = self.q("compare", "Z1")["candidates"][0]
        self.assertEqual(set(row["gaps"]["competencies"]), {"python", "fastapi"})
        self.profile.write_text(API.read_text().replace("fastapi = 2", "fastapi = true"))
        self.define(self.profile, fail=True)
        self.assertEqual(self.q("compare", "Z1")["revision"], 2)
        self.catalog.write_text(CATALOG.read_text().replace("Выполнить преобразование", "Повторить шаг"))
        self.define(API, self.catalog)
        self.nominate("a", work="Z1")
        row = self.q("compare", "Z1")["candidates"][0]
        self.assertEqual(set(row["gaps"]["competencies"]), {"python", "fastapi"})

    def test_combined_cycle_and_damaged_journal(self):
        self.profile.write_text('task="B1"\ndecision="R1"\nresult="Проверка"\n'
                                '[required]\na=2\nb=2\n')
        self.catalog.write_text("".join(
            f'[competencies.{name}]\ncategory="Проверка"\ndescription="Шаг"\n'
            f'levels=["1","2","3"]\n[competencies.{name}.requires]\n2={{{dep}=1}}\n'
            for name, dep in (("a", "b"), ("b", "a"))))
        self.assertIn("Цикл", self.define(self.profile, self.catalog)["errors"]["required.cycle"])
        self.nominate("author", work="B1")
        self.command("qualify", "JEBIGA-001", "trial", "B1", "author", fail=True)
        self.assertFalse(self.define()["errors"])
        self.journal.write_text(self.journal.read_text().replace("author", "other"))
        self.assertIn("запись", self.q("status", fail=True))

    def test_manual_team_method_and_finish(self):
        (self.extensions / "observe.expertise").write_text(
            'name="observe"\ndescription="Наблюдение"\ndevelops=["observation_planning"]\n'
            '[instructions]\njebiga_author="Фиксируйте подсказки."')
        self.command("extend", "JEBIGA-001")
        self.command("add", "JEBIGA-001", "jebiga_author")
        self.define()
        self.nominate("a")
        self.record("a", "group_activity_design")
        self.record("a", "observation_planning")
        self.admit("a")
        result = self.command("equip", "JEBIGA-001", "jebiga_author", "observe")
        self.assertNotIn("Фиксируйте", result)
        self.assertEqual(self.q("status")[0]["status"], "blocked")
        self.record("a", "observation_planning")
        self.admit("a")
        self.assertIn("Фиксируйте", self.command("brief", "JEBIGA-001", "jebiga_author", "--work", "E1"))
        self.q("finish", "E1", "--reason", "Принято", "--proof", "proof.md")
        self.assertEqual(self.q("status")[0]["status"], "finished")
        self.command("brief", "JEBIGA-001", "jebiga_author", "--work", "E1", fail=True)
        self.file.write_text("Подмена")
        self.command("result", "JEBIGA-001", stdin="Итог", fail=True)
