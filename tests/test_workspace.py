"""Сквозные проверки Core без поставленных ролей, Git и модуля управления."""

from concurrent.futures import ThreadPoolExecutor
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from zipfile import ZipFile
from management_fixture import reviewed


ROOT = Path(__file__).resolve().parents[1]
TASK = "JEBIGA-001"
SECOND = "JEBIGA-002"


class TestWorkspace(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.project = Path(temporary.name)
        self.state = self.project / ".jebiga"
        self.skill = self.project / ".agents/skills/jebiga"
        self.cli = self.skill / "scripts/jebiga.py"
        self.env = dict(os.environ, PATH="", JEBIGA_HOME="")
        self.run_cli("--core", ".", script=ROOT / "install.py")
        self.run_cli("new")
        self.db = self.state / "workspace.sqlite"

    def run_cli(self, *args, script=None, fail=False, stdin=None):
        r = subprocess.run([sys.executable, script or self.cli, *args], cwd=self.project,
                           text=True, env=self.env, input=stdin, capture_output=True)
        self.assertNotIn("Traceback", r.stderr)
        self.assertEqual(bool(r.returncode), fail, r.stderr or r.stdout)
        return r.stderr if fail else r.stdout

    def data(self, *args, **kwargs):
        return json.loads(self.run_cli(*args, **kwargs))

    def test_one_project_language_survives_new_tasks_and_can_change(self):
        self.assertEqual(self.data("language"), {"language": None})
        self.assertEqual(self.data("language", "sR-lATn-rs"), {"language": "sr-Latn-RS"})
        self.assertIn("Язык заказчика — sr-Latn-RS.", self.run_cli("context", TASK))
        self.run_cli("new")
        self.assertIn("Язык заказчика — sr-Latn-RS.", self.run_cli("context", SECOND))
        self.assertEqual(self.data("language", "es-419"), {"language": "es-419"})
        for task in (TASK, SECOND):
            text = self.run_cli("context", task)
            self.assertIn("Язык заказчика — es-419.", text)
            self.assertNotIn("sr-Latn-RS", text)
        self.assertEqual(self.data("language")["language"], "es-419")

    def test_language_rejects_program_text_and_symlinks(self):
        self.run_cli("language", "ar")
        for value in ("", "../en", "en ru", "en\nru", "en\n", "ru;echo", "АБ", "en---US"):
            self.run_cli("language", value, fail=True)
        self.assertEqual(self.data("language")["language"], "ar")
        setting = self.state / "language"
        setting.write_text("ar\nother instructions")
        self.run_cli("context", TASK, fail=True)
        target = self.project / "existing"
        target.write_text("de")
        setting.unlink()
        setting.symlink_to(target)
        self.run_cli("language", fail=True)
        self.run_cli("language", "fr", fail=True)
        self.assertEqual(target.read_text(), "de")

    def put(self, scope, key, body, *args, fail=False):
        return self.run_cli("memory", scope, "put", key, "--kind", "decision", "--author", "owner",
                            "--source", "Карточка", *args, stdin=body, fail=fail)

    def roles(self):
        for name in ("jebiga_writer", "jebiga_reader", "jebiga_other"):
            (self.state / "extensions" / (name + ".agent")).write_text(
                f'name="{name}"\ndescription="Участник"\ndeveloper_instructions="Работа {name}"')
        self.run_cli("extend", TASK)
        self.run_cli("add", TASK, "jebiga_writer", "jebiga_reader", "jebiga_other")

    def test_empty_core_and_explicit_policy_install(self):
        self.assertFalse((self.skill / "scripts/policy").exists())
        for cmd in ("budget", "staff", "qualify"):
            self.run_cli(cmd, "--help", fail=True)
        self.assertIn("Каталог пуст", self.run_cli("list"))
        self.assertFalse(self.db.exists())
        self.put("project", "purpose", "Хочу построить космолёт")
        self.run_cli("--core", "--module", "management", ".", script=ROOT / "install.py")
        self.assertFalse(self.data("budget", "status")["enabled"])
        self.assertEqual(self.data("memory", "project", "get", "purpose")["version"], 1)
        command = ("budget", "set", "--limit", "slot=3", "--decision", "Решение владельца")
        self.run_cli(*reviewed(self.project, self.cli, command, self.env))
        self.run_cli("result", TASK, stdin="Без допуска", fail=True)
        folder = self.skill / "scripts/policy"
        folder.rename(self.project / "absent")
        self.assertIn("модуль", self.run_cli("result", TASK, stdin="Обход", fail=True))
        self.assertFalse((self.state / "tasks" / TASK / "result.md").exists())
        self.run_cli("--core", "--module", "management", ".", script=ROOT / "install.py")
        self.assertEqual(self.data("budget", "status")["resources"]["slot"]["limit"], "3")

    def test_custom_policy_controls_only_its_own_rules(self):
        self.roles()
        archive = self.project / "editing.zip"
        code = """NAME, API, TEAM_FIELDS = 'editing', 1, set()
GUIDE = '.agents/skills/jebiga/references/editing.md'
def connect(core): pass
def commands(parser, brief): return set()
def run(repo, args): pass
def validate_team(config, entry, members): pass
def services(team): return []
def roster(task, team): return None
def requires_work(task, team): return False
def before_brief(repo, task, rev, args):
    if args.role == 'jebiga_writer':
        raise ValueError('Рукопись уже передана на чтение.')
def before_result(repo, task, rev): pass
def context(repo, task, rev, team): print('Проверка рукописи')
"""
        paths = ["scripts/policy/__init__.py", "references/editing.md"]
        with ZipFile(archive, "w") as package:
            package.writestr("scripts/policy/module.json", json.dumps(
                dict(name="editing", version="1.0.0", api=1, files=paths)))
            package.writestr(paths[0], code)
            package.writestr(paths[1], "Проверка рукописи")
        for _ in range(2):
            self.run_cli("--core", "--module", archive, ".", script=ROOT / "install.py")
        self.assertIn("Проверка рукописи", self.run_cli("context", TASK))
        self.assertIn("Рукопись уже", self.run_cli("brief", TASK, "jebiga_writer", fail=True))
        self.assertIn("Работа jebiga_reader", self.run_cli("brief", TASK, "jebiga_reader"))
        self.run_cli("budget", "status", fail=True)
        self.put(TASK, "review", "Проверить подписи")
        self.assertIn(TASK + ":review", self.data("graph", TASK))
        self.run_cli("--core", "--module", "management", ".", script=ROOT / "install.py", fail=True)
        self.assertIn("Проверка рукописи", self.run_cli("context", TASK))

    def test_policy_on_clone_and_legacy_upgrade(self):
        self.run_cli("--core", "--module", "management", ".", script=ROOT / "install.py")
        self.state.rename(self.project / "original-state")
        self.run_cli("new")
        marker = self.state / "required-policy"
        self.assertEqual(marker.read_text().strip(), "management")
        command = ("budget", "set", "--limit", "slot=3", "--decision", "Решение")
        self.run_cli(*reviewed(self.project, self.cli, command, self.env))
        self.skill.rename(self.project / "previous-skill")
        marker.unlink()
        self.assertIn("management", self.run_cli("--core", ".", script=ROOT / "install.py", fail=True))
        self.run_cli("--core", "--module", "management", ".", script=ROOT / "install.py")
        self.assertEqual(self.data("budget", "status")["resources"]["slot"]["limit"], "3")

    def test_versioned_decisions_and_transitive_impact(self):
        self.put("project", "goal", "Посетители выставки выполняют задание")
        self.put(TASK, "plan", "Сценарий", "--depends", "project:goal@1")
        self.put(TASK, "check", "Наблюдение", "--depends", TASK + ":plan@1")
        self.run_cli("new")
        self.put(SECOND, "review", "Проверить единицы")
        check = ("memory", TASK, "check", TASK + ":check@1")
        self.assertTrue(self.data(*check, "project:goal@1")["current"])
        self.run_cli(*check, TASK + ":check@1", fail=True)
        self.run_cli(*check, SECOND + ":review@1", fail=True)
        self.run_cli(*check, "project:unknown@1", fail=True)
        self.put("project", "goal", "Оценка доставки груза", "--base", "1")
        self.assertIn(TASK + ":plan", self.run_cli(*check, fail=True))
        self.assertFalse(self.data("memory", TASK, "get", "check")["current"])
        self.assertTrue(self.data("memory", SECOND, "check", SECOND + ":review@1")["current"])
        impacted = self.data("graph", "project", "--impact", "project:goal")
        self.assertEqual(set(impacted), {"project:goal", TASK + ":plan", TASK + ":check"})
        self.assertEqual(impacted[TASK + ":check"]["stale"], [TASK + ":plan"])
        self.assertIn("project:goal@2", self.run_cli("graph", TASK, "--mermaid"))
        self.assertIn("JEBIGA-001:check", self.run_cli("context", TASK))
        self.assertNotIn("JEBIGA-001:check", self.run_cli("context", SECOND))
        self.assertEqual(len(self.data("memory", "project", "find", "ДОСТАВКИ")), 1)
        first = self.data("memory", "project", "get", "goal", "--version", "1")
        self.assertFalse(first["current"])
        self.assertIn("Посетители", first["body"])
        self.put(TASK, "check", "Устарело", "--base", "1", fail=True)
        self.put(TASK, "plan", "Оценить источники", "--base", "1", "--depends", "project:goal@2")
        self.run_cli(*check, fail=True)
        self.put(TASK, "check", "Проверить оценку", "--base", "1", "--depends", TASK + ":plan@2")
        self.assertTrue(self.data("memory", TASK, "check", TASK + ":check@2")["current"])
        self.assertFalse(any(n["stale"] for n in self.data("graph", TASK).values()))
        self.assertEqual(len(self.data("memory", TASK, "history", "plan")), 2)

    def test_cycles_cross_task_references_and_failed_writes(self):
        self.run_cli("new")
        self.put(TASK, "a", "Критерий")
        self.put(TASK, "b", "Проверка", "--depends", TASK + ":a@1")
        self.put(TASK, "a", "Цикл", "--base", "1", "--depends", TASK + ":b@1", fail=True)
        self.put(TASK, "a", "Опоздали", fail=True)
        self.put(TASK, "c", "Нет такой версии", "--depends", TASK + ":a@99", fail=True)
        self.put(TASK, "c", "Неизвестная связь", "--depends", TASK + ":missing@1", fail=True)
        for other in ("project", SECOND):
            self.put(other, "d", "Чужая запись", "--depends", TASK + ":a@1", fail=True)
        self.assertEqual(len(self.data("memory", TASK, "history", "a")), 1)
        self.assertEqual(self.data("memory", SECOND, "find"), [])
        self.assertEqual(self.data("graph", SECOND), {})
        self.run_cli("graph", "JEBIGA-404", fail=True)
        self.put(TASK, "b", "Самостоятельное задание", "--base", "1", "--clear-dependencies")
        self.assertFalse(self.data("graph", TASK)[TASK + ":b"]["dependencies"])

    def test_concurrent_revision(self):
        self.put("project", "key", "Первая версия")
        cmd = [sys.executable, self.cli, "memory", "project", "put", "key", "--base", "1",
               "--source", "Карточка", "--kind", "decision", "--author", "owner"]
        jobs = [subprocess.Popen(cmd, stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                                 cwd=self.project, text=True, env=self.env) for _ in range(2)]
        for i, job in enumerate(jobs):
            job.stdin.write(str(i))
            job.stdin.close()
            job.stdin = None
        for job in jobs:
            self.assertNotIn("Traceback", job.communicate(timeout=12)[1])
        self.assertEqual(sorted(p.returncode for p in jobs), [0, 1])
        self.assertEqual(len(self.data("memory", "project", "history", "key")), 2)

    def test_concurrent_delivery_per_task(self):
        self.roles()
        self.run_cli("new")
        self.run_cli("add", SECOND, "jebiga_writer", "jebiga_reader")

        def send(task):
            return self.data("message", task, "send", "--from", "jebiga_writer", "--to", "jebiga_reader",
                             "--key", "transfer", stdin="Проверить текст")

        with ThreadPoolExecutor(max_workers=6) as pool:
            results = list(pool.map(send, [TASK, SECOND] * 6))
        self.assertEqual(len({r["id"] for r in results}), 2)
        self.assertEqual(sum(r["duplicate"] for r in results), 10)
        for task in (TASK, SECOND):
            self.assertEqual(len(self.data("message", task, "inbox", "jebiga_reader")), 1)

    def test_messages_read_reply_and_acknowledge(self):
        self.roles()
        self.put(TASK, "v", "Согласованный текст")
        cmd = ("message", TASK, "send", "--from", "jebiga_writer", "--to", "jebiga_reader",
               "--key", "transfer", "--ref", TASK + ":v@1")
        message = self.data(*cmd, stdin="Проверьте текст")
        self.assertTrue(self.data(*cmd, stdin="Проверьте текст")["duplicate"])
        self.run_cli(*cmd, stdin="Подмена", fail=True)
        self.put(TASK, "v", "Новая редакция", "--base", "1")
        number = str(message["id"])
        inbox = ("message", TASK, "inbox", "jebiga_reader")
        self.assertEqual(self.data(*inbox)[0]["reference"], TASK + ":v@1")
        self.assertNotIn("Проверьте текст", self.run_cli("context", TASK))
        self.assertIn("Неподтверждённые", self.run_cli("brief", TASK, "jebiga_reader"))
        self.assertNotIn("Неподтверждённые", self.run_cli("brief", TASK, "jebiga_other"))
        self.run_cli("message", TASK, "ack", "jebiga_other", number, fail=True)
        reply = ("message", TASK, "send", "--from", "jebiga_reader", "--key", "answer", "--reply-to", number)
        self.run_cli(*reply, "--to", "jebiga_other", stdin="Неверный адрес", fail=True)
        self.run_cli(*reply, "--to", "jebiga_writer", stdin="Готово")
        self.assertEqual(self.data("message", TASK, "inbox", "jebiga_writer")[0]["reply_to"], int(number))
        for _ in range(2):
            self.run_cli("message", TASK, "ack", "jebiga_reader", number)
        self.assertEqual(self.data(*inbox), [])
        self.assertEqual(len(self.data(*inbox, "--all")), 1)
        self.assertTrue(self.data("message", TASK, "sent", "jebiga_writer")[0]["acknowledged"])
        self.run_cli("new")
        self.run_cli("add", SECOND, "jebiga_writer", "jebiga_reader")
        self.assertEqual(self.data("message", SECOND, "inbox", "jebiga_reader", "--all"), [])
        self.run_cli("message", SECOND, "ack", "jebiga_reader", number, fail=True)
        self.run_cli("message", SECOND, "send", "--from", "jebiga_reader", "--to", "jebiga_writer",
                     "--key", "foreign", "--reply-to", number, stdin="Попытка", fail=True)

    def test_invalid_recipients_references_and_storage(self):
        self.roles()
        cmd = ("message", TASK, "send", "--from", "jebiga_writer", "--key", "send")
        for options in (("--to", "jebiga_missing"), ("--to", "jebiga_writer"),
                        ("--to", "jebiga_reader", "--ref", "project:missing@1")):
            self.run_cli(*cmd, *options, stdin="Проверка", fail=True)
        self.assertEqual(self.data("message", TASK, "inbox", "jebiga_reader"), [])
        self.db.unlink(missing_ok=True)
        other = self.project / "external"
        other.write_text("Сохранить")
        self.db.symlink_to(other)
        self.put(TASK, "key", "Запись", fail=True)
        self.assertEqual(other.read_text(), "Сохранить")

    def test_incomplete_policy_or_unsafe_archive_is_rejected(self):
        module = self.project / "broken.zip"
        with ZipFile(module, "w") as bundle:
            bundle.writestr("scripts/policy/module.json", json.dumps(dict(
                name="test", version="1.0.0", api=1, files=["scripts/policy/__init__.py", "../outside"])))
            bundle.writestr("scripts/policy/__init__.py", "")
            bundle.writestr("../outside", "")
        self.run_cli("--core", "--module", module, ".", script=ROOT / "install.py", fail=True)
        self.assertFalse((self.state / "required-policy").exists())
        self.assertFalse((self.skill / "scripts/policy").exists())
        self.run_cli("--core", "--module", "management", ".", script=ROOT / "install.py")
        (self.skill / "scripts/policy/budget.py").unlink()
        self.run_cli("new", fail=True)
