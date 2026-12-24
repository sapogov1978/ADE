import json
import os
from pathlib import Path
import shlex
import shutil
import subprocess
import sys
import tempfile
import tomllib
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
SKILL = Path(".agents/skills/jebiga")


class TestJEBIGA(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.repo = Path(temp.name) / "role catalog"
        self.project = Path(temp.name) / "consumer"
        self.project.mkdir()
        self.runner = self.project / SKILL / "scripts/jebiga.py"
        self.first = self.project / ".jebiga/tasks/JEBIGA-001"
        shutil.copytree(ROOT / SKILL, self.repo / SKILL)
        claude = Path(".claude/skills/jebiga")
        shutil.copytree(ROOT / claude, self.repo / claude)
        shutil.copytree(ROOT / "roles", self.repo / "roles")
        shutil.copyfile(ROOT / "install.py", self.repo / "install.py")
        self.git("init", "-q")
        self.commit()
        self.call("git", "-C", self.project, "init", "-q")

    def call(self, *args, fail=False, stdin=None):
        env = {k: v for k, v in os.environ.items() if k != "JEBIGA_HOME" and not k.startswith("GIT_")}
        result = subprocess.run(args, input=stdin, capture_output=True, text=True, env=env, cwd=self.project)
        if fail:
            self.assertNotEqual(result.returncode, 0)
            self.assertNotIn("Traceback", result.stderr)
        else:
            self.assertEqual(result.returncode, 0, result.stderr)
        return result.stdout

    def git(self, *args):
        return self.call("git", "-C", self.repo, *args)

    def commit(self):
        self.git("add", ".")
        self.git("-c", "user.name=Test", "-c", "user.email=test@example.invalid",
                 "-c", "commit.gpgsign=false", "commit", "-qm", "test")

    def install(self, **kwargs):
        return self.call(sys.executable, self.repo / "install.py", self.project, **kwargs)

    def jebiga(self, *args, **kwargs):
        if args[:1] == ("staff",) and args[2] in ("trial", "check"):
            args = (*args, "--issuer", "jebiga_staffing")
        return self.call(sys.executable, self.runner, *args, **kwargs)

    def test_install_preserves_project_git_settings_and_hooks(self):
        local = self.repo / ".githooks"
        local.mkdir()
        (local / "pre-commit").write_text("JEBIGA")
        for mode in ([], ["--core"]):
            with self.subTest(mode=mode):
                project = self.project / ("core" if mode else "linked")
                self.call("git", "init", "-q", project)
                self.call("git", "-C", project, "config", "--local", "core.hooksPath", "custom-hooks")
                hooks = project / "custom-hooks"
                hooks.mkdir()
                (hooks / "pre-commit").write_text("LOCAL")
                config = project / ".git/config"
                before = config.read_bytes()
                self.call(sys.executable, self.repo / "install.py", *mode, project)
                self.assertEqual(config.read_bytes(), before)
                self.assertEqual((hooks / "pre-commit").read_text(), "LOCAL")
                self.assertFalse((project / ".githooks").exists())

    def test_minimal_install_and_task_isolation(self):
        instructions = self.project / "AGENTS.md"
        instructions.write_text("LOCAL")
        native = self.project / ".codex/agents/local.toml"
        native.parent.mkdir(parents=True)
        native.write_text("LOCAL")
        self.install()
        self.install()
        self.assertFalse(list((self.project / SKILL).rglob("*.toml")))
        self.assertEqual(instructions.read_text(), "LOCAL")
        self.assertEqual(native.read_text(), "LOCAL")
        self.assertIn("jebiga_qa", self.jebiga("new"))
        self.assertFalse(list((self.first / "roles").iterdir()))
        self.jebiga("add", "JEBIGA-001", "jebiga_python", "jebiga_frontend")
        self.jebiga("add", "JEBIGA-001", "jebiga_python")
        self.assertEqual({p.stem for p in (self.first / "roles").iterdir()}, {"jebiga_python", "jebiga_frontend"})
        self.assertIn("JEBIGA-002", self.jebiga("new"))
        self.assertFalse(list((self.first.parent / "JEBIGA-002/roles").iterdir()))
        self.assertNotIn(".jebiga/", self.call("git", "status", "--porcelain", "-uall"))

    def test_project_extensions_do_not_change_git_revision_or_require_a_commit(self):
        self.install()
        self.jebiga("new")
        original = (self.first / "revision").read_text()
        folder = self.project / ".jebiga/extensions"
        examples = ROOT / "examples"
        for name in ("jebiga_logistics.agent", "order_pickup.expertise"):
            shutil.copyfile(examples / name, folder / name)
        (self.repo / "roles/new").mkdir()
        (self.repo / "roles/new/jebiga_next.toml").write_text(
            (examples / "jebiga_logistics.agent").read_text().replace("jebiga_logistics", "jebiga_next"))
        self.commit()
        self.assertIn("jebiga_next", self.jebiga("list"))
        self.assertNotIn("order_pickup", self.jebiga("list", "JEBIGA-001"))
        self.jebiga("extend", "JEBIGA-001")
        self.assertEqual((self.first / "revision").read_text(), original)
        self.assertNotIn("jebiga_next", self.jebiga("list", "JEBIGA-001"))
        self.assertIn("jebiga_logistics", self.jebiga("new", "--local-roles"))
        self.assertIn("order_pickup", self.jebiga("new"))
        self.assertNotIn(".jebiga/", self.call("git", "status", "--porcelain", "-uall"))
        shutil.rmtree(folder)
        for task in ("JEBIGA-001", "JEBIGA-002", "JEBIGA-003"):
            self.jebiga("add", task, "jebiga_logistics", "jebiga_business_analyst")
            self.assertIn("Проследите путь", self.jebiga("brief", task, "jebiga_logistics"))
            self.assertIn("один заказ", self.jebiga("equip", task, "jebiga_business_analyst", "order_pickup"))

    def test_catalog_expansion_and_pinning(self):
        self.install()
        self.jebiga("new")
        original = self.repo / "roles/engineering/jebiga_python.toml"
        previous = original.read_bytes()
        new = self.repo / "roles/new_area/jebiga_example.toml"
        new.parent.mkdir()
        new.write_text(original.read_text().replace("jebiga_python", "jebiga_example"))
        original.write_text(original.read_text().replace("Разработчик Python", "Python 3"))
        self.commit()
        self.assertNotIn("jebiga_example", self.jebiga("list", "JEBIGA-001"))
        self.jebiga("add", "JEBIGA-001", "jebiga_example", fail=True)
        self.jebiga("add", "JEBIGA-001", "jebiga_python")
        self.assertEqual((self.first / "roles/jebiga_python.toml").read_bytes(), previous)
        self.assertIn("jebiga_example", self.jebiga("new"))
        self.jebiga("add", "JEBIGA-002", "jebiga_example")
        self.assertEqual((self.first.parent / "JEBIGA-002/roles/jebiga_example.toml").read_bytes(), new.read_bytes())

    def assemble(self, name, goal, *options):
        shutil.copytree(ROOT / "components", self.repo / "components", ignore=shutil.ignore_patterns("__pycache__"))
        self.commit()
        self.install()
        self.assertIn("Доступные команды — нет", self.jebiga("list"))
        self.jebiga("compose", name, "--entry", "jebiga_project_manager", "--goal", goal,
                    "--service", "jebiga_staffing", *options)
        self.assertIn("Выбор команды — отключён", self.jebiga("list"))
        self.jebiga("use", name)

    def test_employee_examples_use_their_own_providers_from_claude_code(self):
        shutil.copytree(ROOT / "adapters", self.repo / "adapters", ignore=shutil.ignore_patterns("__pycache__"))
        self.assemble("providers", "Подобрать сотрудников для проверки и подготовки текста")
        self.jebiga("new")
        guide = (self.runner.parent.parent / "references/model-setup.md").read_text()
        examples = {
            "Тестировщик на DeepSeek": ("alex", "jebiga_qa", "deepseek_qa", "deepseek"),
            "Технический писатель на Grok": ("vera", "jebiga_technical_writer", "grok_docs", "grok"),
        }
        env = dict(PATH=os.environ["PATH"], HOME=str(self.project), CLAUDECODE="1",
                   DEEPSEEK_API_KEY="offline-example", XAI_API_KEY="offline-example")
        with patch.dict(os.environ, env, clear=True):
            info = json.loads(self.jebiga("runtime", "discover"))
            self.assertEqual(info["environment"]["host"], "claude")
            for title, (agent, role, profile, adapter) in examples.items():
                block = guide.split("## " + title, 1)[1].split("```sh", 1)[1].split("```", 1)[0]
                lines = block.strip().splitlines()
                actions = ["runtime add", "runtime check", "employee register", "employee show"]
                for line, action in zip(lines, actions, strict=True):
                    args = shlex.split(line)[2:]
                    self.assertEqual(args[:2], action.split())
                    result = json.loads(self.jebiga(*args))
                    if action == "runtime check":
                        self.assertFalse(result["access_verified"])
                self.assertEqual((result["agent"], result["role"]), (agent, role))
                self.assertEqual((result["runtime"]["name"], result["runtime"]["adapter"]), (profile, adapter))
            proposals = [line for line in guide.splitlines() if line.startswith('python3 "$jebiga" staff ')]
            self.assertEqual(len(proposals), 2)
            for line in proposals:
                self.assertIn("pending", self.jebiga(*shlex.split(line)[2:]))
        self.assertFalse((self.first / "runs").exists())

    def test_git_team_is_selected_by_configuration_and_frozen_for_open_tasks(self):
        self.assemble("survey", "Согласовать проблему", "--member", "jebiga_business_analyst", "--part", "interview")
        # Проверяем именно пользовательский каталог Git в одноразовой копии.
        folder = self.repo / "teams"
        folder.mkdir()
        (self.project / ".jebiga/teams/survey").rename(folder / "survey")
        self.commit()
        self.assertIn("survey", self.jebiga("list"))
        self.jebiga("new")
        before = self.jebiga("context", "JEBIGA-001")
        self.assertIn("Основной чат — jebiga_project_manager", before)
        self.assertEqual({p.stem for p in (self.first / "roles").iterdir()},
                         {"jebiga_business_analyst", "jebiga_project_manager"})
        guide = self.repo / "teams/survey/methods/interview/interview.md"
        guide.write_text("Обновлённая методика")
        self.commit()
        self.jebiga("new")
        self.assertEqual(self.jebiga("context", "JEBIGA-001"), before)
        self.assertIn("Методика сценария изменилась", self.jebiga("staff", "JEBIGA-001", "status"))
        path = "team/methods/interview/interview.md"
        self.assertNotEqual((self.first / path).read_text(), guide.read_text())
        self.assertEqual((self.first.parent / "JEBIGA-002" / path).read_text(), guide.read_text())
        self.jebiga("use", "--none")
        self.jebiga("new")
        self.assertFalse((self.first.parent / "JEBIGA-003/team").exists())

    def test_discovery_qualification_for_initial_member(self):
        self.assemble("admission", "Проверить допуск к интервью", "--member", "jebiga_business_analyst", "--part", "interview")
        self.jebiga("new")
        folder = self.first / "team/methods/qualification"
        q = ("qualify", "JEBIGA-001")
        role = "jebiga_business_analyst"
        brief = ("brief", "JEBIGA-001", role)
        self.assertIn("Только просмотр", self.jebiga(*brief))
        self.jebiga("result", "JEBIGA-001", stdin="Без профиля", fail=True)
        self.jebiga(*q, "define", folder / "discovery.toml", "--catalog", folder / "competencies.toml")
        self.jebiga(*q, "candidate", "DISCOVERY", "ba1", role, "--basis", "Ведёт интервью", fail=True)
        self.jebiga("employee", "register", "ba1", role, "--manual", "--basis", "Ведёт интервью")
        self.jebiga("staff", "JEBIGA-001", "propose", "recruitment", role, "--employee", "ba1",
                 "--stage", "Интервью", "--reason", "Доступен", "--goal", "Требования")
        self.jebiga("staff", "JEBIGA-001", "approve", "1", "--decision", "Согласовано")
        self.jebiga(*q, "candidate", "DISCOVERY", "ba1", "--basis", "Ведёт интервью")
        (self.first / "case.md").write_text("Проведите интервью.")
        self.jebiga("staff", "JEBIGA-001", "issue", "DISCOVERY", "ba1",
                    "--issuer", "jebiga_staffing", "--case", "case.md")
        trial = self.jebiga(*q, "trial", "DISCOVERY", "ba1")
        self.assertIn("два разных ответа", trial)
        self.assertIn("requirements_interview", trial)
        self.jebiga(*brief, fail=True)
        grant = (*q, "admit", "DISCOVERY", "ba1", "--reason", "Проверены два варианта")
        self.jebiga(*grant, fail=True)
        (self.first / "trial.md").write_text("Выделена очередь. Вопрос о цели. Разобраны два ответа.")
        self.jebiga(*q, "record", "DISCOVERY", "ba1", "discovery", "2", "pass", "--reviewer", "jebiga_staffing",
                 "--proof", "trial.md", "--observed", "Два действия", "--method", "requirements_interview")
        self.jebiga(*grant)
        self.assertIn("ba1", self.jebiga(*brief, "--work", "DISCOVERY"))
        self.jebiga("result", "JEBIGA-001", stdin="Допуск не заменяет согласование", fail=True)

    def test_local_role_trial_and_installed_interview(self):
        self.assemble("prototype", "Проверить замысел игры", "--member", "jebiga_business_analyst", "--part", "interview")
        analyst = self.repo / "roles/product/jebiga_business_analyst.toml"
        analyst.write_text(analyst.read_text() + "\n# Проверяем локальный профиль.\n")
        snapshot = analyst.read_bytes()
        self.jebiga("new", "--local-roles")
        analyst.write_text(analyst.read_text() + "\n# Вторая редакция.\n")
        self.jebiga("add", "JEBIGA-001", analyst.stem)
        self.assertEqual((self.first / "roles" / analyst.name).read_bytes(), snapshot)
        script = self.first / "team/tools/interview.py"
        cmd = [sys.executable, script]
        state = json.loads(self.call(*cmd))
        data = dict(method=state["method"], version=0, changes=[{"op": "profile", "name": "game"}])
        self.call(*cmd, "record", stdin=json.dumps(data))
        self.assertIn("control", json.loads(self.call(*cmd))["missing"])
        method = self.first / "team/methods/interview/requirements_interview.expertise"
        old = method.read_text()
        method.write_text(old.replace("Начните с интервью", "НОВАЯ МЕТОДИКА"))
        self.assertTrue(json.loads(self.call(*cmd))["method_changed"])
        self.assertIn("НОВАЯ МЕТОДИКА", self.jebiga("brief", "JEBIGA-001", analyst.stem))
        method.write_text(old)
        self.assertNotIn("method_changed", json.loads(self.call(*cmd)))
        guide = self.first / "team/methods/interview/interview.md"
        guide.write_text(guide.read_text() + "\nИзменение методики.\n")
        self.assertTrue(json.loads(self.call(*cmd))["method_changed"])
        self.assertNotIn("interview.sqlite", self.call("git", "status", "--porcelain", "-uall"))
        self.jebiga("new")
        self.assertEqual(json.loads(self.call(sys.executable, self.first.parent / "JEBIGA-002/team/tools/interview.py"))["version"], 0)

    def test_extend_profile_catalog_after_install(self):
        self.assemble("museum", "Исследовать передачу экспонатов", "--member", "jebiga_business_analyst", "--part", "interview")
        self.jebiga("new")
        cmd = [sys.executable, self.first / "team/tools/interview.py"]
        profiles = self.first / "team/methods/interview/profiles"
        custom = profiles / "museum.json"
        profile = {"use": "Передача экспонатов", "guidance": "Проверьте акт передачи.",
                   "areas": {"custody": "Кто отвечает за сохранность экспоната"}}
        custom.write_text(json.dumps(profile))
        self.assertEqual(json.loads(self.call(*cmd, "profiles"))["museum"], profile["use"])
        state = json.loads(self.call(*cmd))
        self.assertNotIn("custody", state["missing"])
        batch = dict(version=0, method=state["method"], changes=[dict(op="profile", name="museum")])
        active = json.loads(self.call(*cmd, "record", stdin=json.dumps(batch)))
        self.assertIn("custody", active["missing"])
        self.assertEqual(active["guidance"], {"museum": profile["guidance"]})
        game = profiles / "game.json"
        game.write_text(json.dumps(dict(json.loads(game.read_text()), guidance="Проверьте правила.")))
        self.assertEqual(json.loads(self.call(*cmd)), active)
        custom.write_text(json.dumps(dict(profile, guidance="Проверьте дату передачи.")))
        self.assertTrue(json.loads(self.call(*cmd))["method_changed"])

    def test_conflicts_and_invalid_input(self):
        self.install()
        self.jebiga("new")
        self.jebiga("add", "JEBIGA-001", "jebiga_qa", "../unknown", fail=True)
        self.jebiga("add", "../JEBIGA-001", "jebiga_qa", fail=True)
        self.assertFalse(list((self.first / "roles").iterdir()))
        local = self.first / "roles/jebiga_qa.toml"
        local.write_text("LOCAL")
        self.jebiga("add", "JEBIGA-001", "jebiga_qa", fail=True)
        self.assertEqual(local.read_text(), "LOCAL")
        self.runner.write_text("LOCAL")
        self.install(fail=True)
        self.assertEqual(self.runner.read_text(), "LOCAL")

    def test_reject_redirects(self):
        external = self.project.parent / "external"
        external.mkdir()
        link = self.project / ".jebiga"
        link.symlink_to(external, target_is_directory=True)
        self.install(fail=True)
        link.unlink()
        self.install()
        self.jebiga("new")
        folder = self.first / "roles"
        folder.rmdir()
        folder.symlink_to(external, target_is_directory=True)
        self.jebiga("add", "JEBIGA-001", "jebiga_security", fail=True)
        self.assertFalse(list(external.iterdir()))

    def test_staffing_review_compares_only_instructions_for_each_role(self):
        shutil.copytree(ROOT / "expertise", self.repo / "expertise")
        self.assemble("reservation", "Сверить компетенции по работе с бронью",
                      "--member", "jebiga_business_analyst", "--member", "jebiga_qa",
                      "--expertise", "jebiga_qa=stock_reservation")
        self.jebiga("new")
        staff = ("staff", "JEBIGA-001")
        review = (*staff, "review", "--stage", "Приёмка")
        analyst = "jebiga_business_analyst"
        qa = ("brief", "JEBIGA-001", "jebiga_qa")
        before = self.jebiga(*qa)
        self.jebiga(*staff, "propose", "training", analyst, "stock_reservation", "--stage", "Анализ",
                 "--reason", "Два канала", "--goal", "Уточнить резерв", "--test", "Кому достанется товар")
        self.jebiga(*staff, "approve", "1", "--decision", "Согласовано")
        self.jebiga(*staff, "trial", "1")
        self.jebiga(*staff, "check", "1", "pass", "--evidence", "Определён приоритет")
        topic = self.repo / "expertise/stock_reservation.toml"
        topic.write_text(topic.read_text().replace("Проследите судьбу", "Опишите путь"))
        self.commit()
        result = self.jebiga(*review)
        self.assertIn("#2 pending", result)
        self.assertIn(analyst, result)
        self.assertNotIn("jebiga_qa", result)
        self.jebiga(*staff, "approve", "2", "--decision", "Согласовано")
        self.assertIn("Опишите путь", self.jebiga(*staff, "trial", "2"))
        self.jebiga(*staff, "check", "2", "pass", "--evidence", "Указан ровно один покупатель")
        topic.write_text(topic.read_text().replace("Начните с одного", "Начните с учёта одного"))
        self.commit()
        result = self.jebiga(*review)
        self.assertIn("jebiga_qa", result)
        self.assertIn("служба должна предложить контрольное задание", result)
        self.assertNotIn(analyst, result)
        self.assertIn("Новых заявок нет", result)
        self.assertEqual(before, self.jebiga(*qa))

    def test_staffing_stale_trial_revocation_and_project_isolation(self):
        self.assemble("pickup", "Проверить порядок выдачи", "--member", "jebiga_business_analyst")
        source = self.project / ".jebiga/extensions/order_pickup.expertise"
        original = (ROOT / "examples" / source.name).read_text()
        source.write_text(original)
        self.jebiga("new")
        task = "JEBIGA-001"
        role = "jebiga_business_analyst"
        staff = ("staff", task)
        brief = ("brief", task, role)
        before = self.jebiga(*brief)
        train = (*staff, "propose", "training", role, "order_pickup", "--stage", "Интервью",
                 "--reason", "Частичная выдача", "--goal", "Описать остаток", "--test", "Выдан один из двух")
        self.jebiga(*train)
        self.jebiga(*staff, "approve", "1", "--decision", "Согласовано")
        self.assertIn("один заказ", self.jebiga(*staff, "trial", "1"))
        source.write_text(original.replace("один заказ", "один пример"))
        self.jebiga(*staff, "check", "1", "pass", "--evidence", "Старая версия", fail=True)
        self.assertEqual(before, self.jebiga(*brief))
        self.jebiga(*staff, "reject", "1", "--decision", "Редакция устарела")
        self.jebiga(*train)
        self.jebiga(*staff, "policy", "training", "automatic", "--decision", "Обучать в этой задаче")
        self.jebiga(*staff, "approve", "2", "--decision", "Устарело", fail=True)
        self.jebiga(*train)
        self.jebiga(*staff, "trial", "4")
        self.jebiga(*staff, "check", "4", "pass", "--evidence", "Указана судьба второго товара")
        self.assertIn("один пример", self.jebiga(*brief))
        source.unlink()
        self.assertIn("Недоступен источник", self.jebiga(*staff, "status"))
        self.assertIn("Недоступен источник", self.jebiga(*staff, "review", "--stage", "Проверка"))
        self.assertIn("один пример", self.jebiga(*brief))
        self.jebiga("new")
        self.assertEqual(before, self.jebiga("brief", "JEBIGA-002", role))
        self.jebiga("new", "--no-team")
        self.jebiga("staff", "JEBIGA-003", "status", fail=True)

    def test_all_profiles(self):
        self.install()
        self.jebiga("new")
        files = list((self.repo / "roles").rglob("*.toml"))
        self.jebiga("add", "JEBIGA-001", *(path.stem for path in files))
        for path in files:
            data = tomllib.loads(path.read_text())
            self.assertEqual(path.stem, data["name"])
            self.assertEqual((self.first / "roles" / path.name).read_bytes(), path.read_bytes())

    def test_expertise_uses_task_commit_and_local_trial_snapshot(self):
        self.install()
        self.jebiga("new")
        shutil.copytree(ROOT / "expertise", self.repo / "expertise")
        self.commit()
        self.assertNotIn("stock_reservation", self.jebiga("list", "JEBIGA-001"))
        self.assertIn("stock_reservation", self.jebiga("new"))
        topic = self.repo / "expertise/stock_reservation.toml"
        topic.write_text(topic.read_text().replace("Проследите", "ЛОКАЛЬНО проследите"))
        self.jebiga("new", "--local-roles")
        topic.write_text(topic.read_text().replace("ЛОКАЛЬНО", "ПОЗЖЕ"))
        self.commit()
        self.jebiga("new")
        for task, marker in [("JEBIGA-002", "Проследите"), ("JEBIGA-003", "ЛОКАЛЬНО"), ("JEBIGA-004", "ПОЗЖЕ")]:
            self.jebiga("add", task, "jebiga_business_analyst")
            instructions = self.jebiga("equip", task, "jebiga_business_analyst", "stock_reservation")
            self.assertIn(marker, instructions.split("Экспертиза stock_reservation")[1])
            self.assertEqual(instructions, self.jebiga("brief", task, "jebiga_business_analyst"))

    def test_duplicate_role(self):
        self.install()
        shutil.copy(self.repo / "roles/quality/jebiga_qa.toml", self.repo / "roles/services")
        self.commit()
        self.jebiga("new", fail=True)
        self.assertFalse(self.first.exists())


if __name__ == "__main__":
    unittest.main()
