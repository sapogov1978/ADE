import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import tomllib
import unittest

ROOT = Path(__file__).resolve().parents[1]
SKILL = Path(".agents/skills/ade")


class TestADE(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.repo = Path(temp.name) / "role catalog"
        self.project = Path(temp.name) / "consumer"
        self.project.mkdir()
        self.runner = self.project / SKILL / "scripts/ade.py"
        self.first = self.project / ".ade/tasks/ADE-001"
        shutil.copytree(ROOT / SKILL, self.repo / SKILL)
        shutil.copytree(ROOT / "roles", self.repo / "roles")
        shutil.copyfile(ROOT / "install.py", self.repo / "install.py")
        self.git("init", "-q")
        self.commit()
        self.call("git", "-C", self.project, "init", "-q")

    def call(self, *args, fail=False, stdin=None):
        env = {k: v for k, v in os.environ.items() if k != "ADE_HOME" and not k.startswith("GIT_")}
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

    def ade(self, *args, **kwargs):
        return self.call(sys.executable, self.runner, *args, **kwargs)

    def test_install_preserves_project_git_settings_and_hooks(self):
        local = self.repo / ".githooks"
        local.mkdir()
        (local / "pre-commit").write_text("ADE")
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
        self.assertIn("ade_qa", self.ade("new"))
        self.assertFalse(list((self.first / "roles").iterdir()))
        self.ade("add", "ADE-001", "ade_python", "ade_frontend")
        self.ade("add", "ADE-001", "ade_python")
        self.assertEqual({p.stem for p in (self.first / "roles").iterdir()}, {"ade_python", "ade_frontend"})
        self.assertIn("ADE-002", self.ade("new"))
        self.assertFalse(list((self.first.parent / "ADE-002/roles").iterdir()))
        self.assertNotIn(".ade/", self.call("git", "status", "--porcelain", "-uall"))

    def test_project_extensions_do_not_change_git_revision_or_require_a_commit(self):
        self.install()
        self.ade("new")
        original = (self.first / "revision").read_text()
        folder = self.project / ".ade/extensions"
        examples = ROOT / "examples"
        for name in ("ade_logistics.agent", "order_pickup.expertise"):
            shutil.copyfile(examples / name, folder / name)
        (self.repo / "roles/new").mkdir()
        (self.repo / "roles/new/ade_next.toml").write_text(
            (examples / "ade_logistics.agent").read_text().replace("ade_logistics", "ade_next"))
        self.commit()
        self.assertIn("ade_next", self.ade("list"))
        self.assertNotIn("order_pickup", self.ade("list", "ADE-001"))
        self.ade("extend", "ADE-001")
        self.assertEqual((self.first / "revision").read_text(), original)
        self.assertNotIn("ade_next", self.ade("list", "ADE-001"))
        self.assertIn("ade_logistics", self.ade("new", "--local-roles"))
        self.assertIn("order_pickup", self.ade("new"))
        self.assertNotIn(".ade/", self.call("git", "status", "--porcelain", "-uall"))
        shutil.rmtree(folder)
        for task in ("ADE-001", "ADE-002", "ADE-003"):
            self.ade("add", task, "ade_logistics", "ade_business_analyst")
            self.assertIn("Проследите путь", self.ade("brief", task, "ade_logistics"))
            self.assertIn("один заказ", self.ade("equip", task, "ade_business_analyst", "order_pickup"))

    def test_catalog_expansion_and_pinning(self):
        self.install()
        self.ade("new")
        original = self.repo / "roles/engineering/ade_python.toml"
        previous = original.read_bytes()
        new = self.repo / "roles/new_area/ade_example.toml"
        new.parent.mkdir()
        new.write_text(original.read_text().replace("ade_python", "ade_example"))
        original.write_text(original.read_text().replace("Разработчик Python", "Python 3"))
        self.commit()
        self.assertNotIn("ade_example", self.ade("list", "ADE-001"))
        self.ade("add", "ADE-001", "ade_example", fail=True)
        self.ade("add", "ADE-001", "ade_python")
        self.assertEqual((self.first / "roles/ade_python.toml").read_bytes(), previous)
        self.assertIn("ade_example", self.ade("new"))
        self.ade("add", "ADE-002", "ade_example")
        self.assertEqual((self.first.parent / "ADE-002/roles/ade_example.toml").read_bytes(), new.read_bytes())

    def add_development_team(self):
        shutil.copytree(ROOT / "teams", self.repo / "teams", ignore=shutil.ignore_patterns("__pycache__"))
        self.commit()

    def test_git_team_is_selected_by_configuration_and_frozen_for_open_tasks(self):
        self.add_development_team()
        self.install()
        self.assertIn("development", self.ade("list"))
        self.ade("new")
        before = self.ade("context", "ADE-001")
        self.assertIn("Основной чат — ade_project_manager", before)
        self.assertEqual({p.stem for p in (self.first / "roles").iterdir()},
                         {"ade_business_analyst", "ade_project_manager"})
        guide = self.repo / "teams/development/methods/interview/interview.md"
        guide.write_text("Обновлённая методика")
        self.commit()
        self.ade("new")
        self.assertEqual(self.ade("context", "ADE-001"), before)
        self.assertIn("Методика сценария изменилась", self.ade("staff", "ADE-001", "status"))
        path = "team/methods/interview/interview.md"
        self.assertNotEqual((self.first / path).read_text(), guide.read_text())
        self.assertEqual((self.first.parent / "ADE-002" / path).read_text(), guide.read_text())
        self.ade("use", "--none")
        self.ade("new")
        self.assertFalse((self.first.parent / "ADE-003/team").exists())

    def test_discovery_qualification_for_initial_member(self):
        self.add_development_team()
        self.install()
        self.ade("new")
        folder = self.first / "team/methods/qualification"
        q = ("qualify", "ADE-001")
        role = "ade_business_analyst"
        brief = ("brief", "ADE-001", role)
        self.assertIn("Только просмотр", self.ade(*brief))
        self.ade("result", "ADE-001", stdin="Без профиля", fail=True)
        self.ade(*q, "define", folder / "discovery.toml", "--catalog", folder / "competencies.toml")
        self.ade(*q, "candidate", "DISCOVERY", "ba1", role, "--basis", "Ведёт интервью", fail=True)
        self.ade("employee", "register", "ba1", role, "--manual", "--basis", "Ведёт интервью")
        self.ade("staff", "ADE-001", "propose", "recruitment", role, "--employee", "ba1",
                 "--stage", "Интервью", "--reason", "Доступен", "--goal", "Требования")
        self.ade("staff", "ADE-001", "approve", "1", "--decision", "Согласовано")
        self.ade(*q, "candidate", "DISCOVERY", "ba1", "--basis", "Ведёт интервью")
        trial = self.ade(*q, "trial", "DISCOVERY", "ba1")
        self.assertIn("два разных ответа", trial)
        self.assertIn("requirements_interview", trial)
        self.ade(*brief, fail=True)
        grant = (*q, "admit", "DISCOVERY", "ba1", "--reason", "Проверены два варианта")
        self.ade(*grant, fail=True)
        (self.first / "trial.md").write_text("Выделена очередь. Вопрос о цели. Разобраны два ответа.")
        self.ade(*q, "record", "DISCOVERY", "ba1", "discovery", "2", "pass", "--reviewer", "lead",
                 "--proof", "trial.md", "--observed", "Два действия", "--method", "requirements_interview")
        self.ade(*grant)
        self.assertIn("ba1", self.ade(*brief, "--work", "DISCOVERY"))
        self.ade("result", "ADE-001", stdin="Проверенный результат")

    def test_local_role_trial_and_installed_interview(self):
        self.add_development_team()
        self.install()
        analyst = self.repo / "roles/product/ade_business_analyst.toml"
        analyst.write_text(analyst.read_text() + "\n# Проверяем локальный профиль.\n")
        snapshot = analyst.read_bytes()
        self.ade("new", "--local-roles")
        analyst.write_text(analyst.read_text() + "\n# Вторая редакция.\n")
        self.ade("add", "ADE-001", analyst.stem)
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
        self.assertIn("НОВАЯ МЕТОДИКА", self.ade("brief", "ADE-001", analyst.stem))
        method.write_text(old)
        self.assertNotIn("method_changed", json.loads(self.call(*cmd)))
        guide = self.first / "team/methods/interview/interview.md"
        guide.write_text(guide.read_text() + "\nИзменение методики.\n")
        self.assertTrue(json.loads(self.call(*cmd))["method_changed"])
        self.assertNotIn("interview.sqlite", self.call("git", "status", "--porcelain", "-uall"))
        self.ade("new")
        self.assertEqual(json.loads(self.call(sys.executable, self.first.parent / "ADE-002/team/tools/interview.py"))["version"], 0)

    def test_extend_profile_catalog_after_install(self):
        self.add_development_team()
        self.install()
        self.ade("new")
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
        self.ade("new")
        self.ade("add", "ADE-001", "ade_qa", "../unknown", fail=True)
        self.ade("add", "../ADE-001", "ade_qa", fail=True)
        self.assertFalse(list((self.first / "roles").iterdir()))
        local = self.first / "roles/ade_qa.toml"
        local.write_text("LOCAL")
        self.ade("add", "ADE-001", "ade_qa", fail=True)
        self.assertEqual(local.read_text(), "LOCAL")
        self.runner.write_text("LOCAL")
        self.install(fail=True)
        self.assertEqual(self.runner.read_text(), "LOCAL")

    def test_reject_redirects(self):
        external = self.project.parent / "external"
        external.mkdir()
        link = self.project / ".ade"
        link.symlink_to(external, target_is_directory=True)
        self.install(fail=True)
        link.unlink()
        self.install()
        self.ade("new")
        folder = self.first / "roles"
        folder.rmdir()
        folder.symlink_to(external, target_is_directory=True)
        self.ade("add", "ADE-001", "ade_security", fail=True)
        self.assertFalse(list(external.iterdir()))

    def test_staffing_review_compares_only_instructions_for_each_role(self):
        shutil.copytree(ROOT / "expertise", self.repo / "expertise")
        self.add_development_team()
        config = self.repo / "teams/development/development.team"
        config.write_text(config.read_text().replace('members = ["ade_business_analyst"]',
                          'members = ["ade_business_analyst", "ade_qa"]').replace(
                          '[expertise]', '[expertise]\nade_qa = ["stock_reservation"]'))
        self.commit()
        self.install()
        self.ade("new")
        staff = ("staff", "ADE-001")
        review = (*staff, "review", "--stage", "Приёмка")
        analyst = "ade_business_analyst"
        qa = ("brief", "ADE-001", "ade_qa")
        before = self.ade(*qa)
        self.ade(*staff, "propose", "training", analyst, "stock_reservation", "--stage", "Анализ",
                 "--reason", "Два канала", "--goal", "Уточнить резерв", "--test", "Кому достанется товар")
        self.ade(*staff, "approve", "1", "--decision", "Согласовано")
        self.ade(*staff, "trial", "1")
        self.ade(*staff, "check", "1", "pass", "--evidence", "Определён приоритет")
        topic = self.repo / "expertise/stock_reservation.toml"
        topic.write_text(topic.read_text().replace("Проследите судьбу", "Опишите путь"))
        self.commit()
        result = self.ade(*review)
        self.assertIn("#2 pending", result)
        self.assertIn(analyst, result)
        self.assertNotIn("ade_qa", result)
        self.ade(*staff, "approve", "2", "--decision", "Согласовано")
        self.assertIn("Опишите путь", self.ade(*staff, "trial", "2"))
        self.ade(*staff, "check", "2", "pass", "--evidence", "Указан ровно один покупатель")
        topic.write_text(topic.read_text().replace("Начните с одного", "Начните с учёта одного"))
        self.commit()
        result = self.ade(*review)
        self.assertIn("ade_qa", result)
        self.assertIn("служба должна предложить контрольное задание", result)
        self.assertNotIn(analyst, result)
        self.assertIn("Новых заявок нет", result)
        self.assertEqual(before, self.ade(*qa))

    def test_staffing_stale_trial_revocation_and_project_isolation(self):
        self.add_development_team()
        self.install()
        source = self.project / ".ade/extensions/order_pickup.expertise"
        original = (ROOT / "examples" / source.name).read_text()
        source.write_text(original)
        self.ade("new")
        task = "ADE-001"
        role = "ade_business_analyst"
        staff = ("staff", task)
        brief = ("brief", task, role)
        before = self.ade(*brief)
        train = (*staff, "propose", "training", role, "order_pickup", "--stage", "Интервью",
                 "--reason", "Частичная выдача", "--goal", "Описать остаток", "--test", "Выдан один из двух")
        self.ade(*train)
        self.ade(*staff, "approve", "1", "--decision", "Согласовано")
        self.assertIn("один заказ", self.ade(*staff, "trial", "1"))
        source.write_text(original.replace("один заказ", "один пример"))
        self.ade(*staff, "check", "1", "pass", "--evidence", "Старая версия", fail=True)
        self.assertEqual(before, self.ade(*brief))
        self.ade(*staff, "reject", "1", "--decision", "Редакция устарела")
        self.ade(*train)
        self.ade(*staff, "policy", "training", "automatic", "--decision", "Обучать в этой задаче")
        self.ade(*staff, "approve", "2", "--decision", "Устарело", fail=True)
        self.ade(*train)
        self.ade(*staff, "trial", "4")
        self.ade(*staff, "check", "4", "pass", "--evidence", "Указана судьба второго товара")
        self.assertIn("один пример", self.ade(*brief))
        source.unlink()
        self.assertIn("Недоступен источник", self.ade(*staff, "status"))
        self.assertIn("Недоступен источник", self.ade(*staff, "review", "--stage", "Проверка"))
        self.assertIn("один пример", self.ade(*brief))
        self.ade("new")
        self.assertEqual(before, self.ade("brief", "ADE-002", role))
        self.ade("new", "--no-team")
        self.ade("staff", "ADE-003", "status", fail=True)

    def test_all_profiles(self):
        self.install()
        self.ade("new")
        files = list((self.repo / "roles").rglob("*.toml"))
        self.ade("add", "ADE-001", *(path.stem for path in files))
        for path in files:
            data = tomllib.loads(path.read_text())
            self.assertEqual(path.stem, data["name"])
            self.assertEqual((self.first / "roles" / path.name).read_bytes(), path.read_bytes())

    def test_expertise_uses_task_commit_and_local_trial_snapshot(self):
        self.install()
        self.ade("new")
        shutil.copytree(ROOT / "expertise", self.repo / "expertise")
        self.commit()
        self.assertNotIn("stock_reservation", self.ade("list", "ADE-001"))
        self.assertIn("stock_reservation", self.ade("new"))
        topic = self.repo / "expertise/stock_reservation.toml"
        topic.write_text(topic.read_text().replace("Проследите", "ЛОКАЛЬНО проследите"))
        self.ade("new", "--local-roles")
        topic.write_text(topic.read_text().replace("ЛОКАЛЬНО", "ПОЗЖЕ"))
        self.commit()
        self.ade("new")
        for task, marker in [("ADE-002", "Проследите"), ("ADE-003", "ЛОКАЛЬНО"), ("ADE-004", "ПОЗЖЕ")]:
            self.ade("add", task, "ade_business_analyst")
            instructions = self.ade("equip", task, "ade_business_analyst", "stock_reservation")
            self.assertIn(marker, instructions.split("Экспертиза stock_reservation")[1])
            self.assertEqual(instructions, self.ade("brief", task, "ade_business_analyst"))

    def test_duplicate_role(self):
        self.install()
        shutil.copy(self.repo / "roles/quality/ade_qa.toml", self.repo / "roles/services")
        self.commit()
        self.ade("new", fail=True)
        self.assertFalse(self.first.exists())


if __name__ == "__main__":
    unittest.main()
