"""Испытания автономного Core и двух выпусков ролей без Git."""

import json
import os
import re
from pathlib import Path
import shlex
import shutil
import subprocess
import sys
import tempfile
import tomllib
import unittest
import fact_fixture
from management_fixture import method_report, reviewed
from zipfile import ZipFile


ROOT = Path(__file__).resolve().parents[1]
SKILL = Path(".agents/skills/jebiga")
ANALYST = "jebiga_business_analyst"


def next_version(version):
    base, patch = version.rsplit(".", 1)
    return f"{base}.{int(patch) + 1}"


class TestReleases(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.home = Path(temp.name)
        self.project = self.home / "target project"
        self.project.mkdir()
        self.out = self.home / "dist"
        self.cli = self.project / SKILL / "scripts/jebiga.py"
        self.first = self.project / ".jebiga/tasks/JEBIGA-001"
        self.build = ROOT / "tools/build_release.py"
        self.run_cli(self.build, "--core", "--module", "management", "--roles", "0.29.0", "--components", "0.25.1",
                     "--agent", ANALYST, "--agent", "jebiga_project_manager", "--agent", "jebiga_staffing", "--output", self.out)
        self.module = self.out / "jebiga-management-0.35.0.zip"
        with ZipFile(self.out / "jebiga-components-0.25.1.zip") as pack:
            pack.extractall(self.home)
        self.components = self.home / "components"
        self.package = self.out / "jebiga-roles-0.29.0.json"

    def run_cli(self, *args, fail=False, stdin=None, settings=None):
        env = dict(os.environ, PATH=str(self.home / "empty"), JEBIGA_HOME=str(self.home / "absent"))
        if settings is not None:
            for key in ("LANG", "LANGUAGE", "LC_MESSAGES", "LC_ALL"):
                env.pop(key, None)
            env.update(settings)
        if not fail and args[0] == self.cli:
            args = (self.cli, *reviewed(self.project, self.cli, args[1:], env))
        result = subprocess.run([sys.executable, *args], cwd=self.project, env=env,
                                capture_output=True, text=True, input=stdin)
        if fail:
            self.assertNotEqual(result.returncode, 0)
            self.assertNotIn("Traceback", result.stderr)
            return result.stdout + result.stderr
        else:
            self.assertEqual(result.returncode, 0, result.stderr)
        return result.stdout

    def test_language_prompt_uses_environment_without_saving_a_choice(self):
        self.run_cli(ROOT / "install.py", "--core", "--chat", ".")
        english = "What language would you like to work in?"
        cases = [
            ({}, english),
            ({"LANG": "C.UTF-8"}, english),
            ({"LANG": "ru_RU", "LC_ALL": "POSIX"}, english),
            ({"LANG": "zz_ZZ.UTF-8"}, english),
            ({"LANG": "ru; echo unexpected"}, english),
            ({"LANG": "ru_RU.UTF-8", "LC_MESSAGES": ""}, "На каком языке будем работать?"),
            ({"LC_ALL": "fr_CA.UTF-8", "LC_MESSAGES": "ru", "LANG": "de"},
             "Dans quelle langue souhaitez-vous travailler ?"),
            ({"LC_MESSAGES": "de-DE", "LANG": "fr"}, "In welcher Sprache möchten Sie arbeiten?"),
            ({"LANGUAGE": "xx:es_MX:pt", "LANG": "en"}, "¿En qué idioma quiere trabajar?"),
            ({"LANG": "sr_RS.UTF-8@latin"}, "Na kom jeziku želite da radimo?"),
            ({"LANG": "sr-Latn-RS"}, "Na kom jeziku želite da radimo?"),
            ({"LANG": "sr_Cyrl_RS"}, "На ком језику желите да радимо?"),
            ({"LANG": "zh_TW"}, "您希望使用哪種語言工作？"),
            ({"LANG": "zh-Hans-TW"}, "您希望使用哪种语言工作？"),
        ]
        for settings, prompt in cases:
            with self.subTest(settings=settings):
                result = self.run_cli(self.cli, "language", "--prompt", settings=settings)
                self.assertEqual(json.loads(result), {"language": None, "prompt": prompt})
        self.run_cli(self.cli, "language", "de", "--prompt", fail=True)
        self.assertFalse((self.project / ".jebiga/language").exists())
        self.assertFalse(self.first.parent.exists())

    def test_first_interactive_question_precedes_task_creation(self):
        self.run_cli(ROOT / "install.py", "--core", "--chat", ".")
        self.assertIsNone(json.loads(self.run_cli(self.cli, "language"))["language"])
        self.assertFalse(self.first.parent.exists())
        terminal = """import runpy, sys
from pathlib import Path
sys.argv = sys.argv[1:]
sys.path.insert(0, str(Path(sys.argv[0]).parent))
sys.stdin.isatty = sys.stdout.isatty = lambda: True
runpy.run_path(sys.argv[0], run_name="__main__")
"""
        settings = {"LANG": "ru_RU.UTF-8"}
        prompt = "На каком языке будем работать? Укажите код языка"
        launch = ("-c", terminal, self.cli, "new")
        self.assertTrue(self.run_cli(*launch, stdin="", fail=True, settings=settings).startswith(prompt))
        cancelled = self.run_cli(*launch, stdin="wrong code\n", fail=True, settings={})
        self.assertTrue(cancelled.startswith("What language would you like to work in? Enter a language code"))
        self.assertFalse(self.first.parent.exists())
        self.assertFalse((self.project / ".jebiga/language").exists())
        self.assertTrue(self.run_cli(*launch, stdin="fr\n", settings=settings).startswith(prompt))
        self.assertEqual(json.loads(self.run_cli(self.cli, "language")), {"language": "fr"})
        status = self.run_cli(self.cli, "language", "--prompt", settings={"LANG": "ja"})
        self.assertEqual(json.loads(status), {"language": "fr", "prompt": None})
        self.assertNotIn(prompt, self.run_cli(*launch, stdin="", settings=settings))
        self.assertIn("Язык заказчика — fr.", self.run_cli(self.cli, "context", "JEBIGA-002"))

    def team_archive(self, name, goal, *options):
        # Независимый отправитель передаёт в тестовый проект только собранный архив.
        source = self.home / "author"
        source.mkdir()
        cli = source / SKILL / "scripts/jebiga.py"
        self.run_cli(ROOT / "install.py", "--core", "--module", self.module, source)
        self.run_cli(cli, "install-roles", self.package)
        target = self.out / (name + ".zip")
        self.run_cli(cli, "compose", name, "--goal", goal, "--from", self.components, *options, "--archive", target)
        return target

    def test_core_archive_runs_without_source_and_keeps_project_settings(self):
        team = self.team_archive("review", "Сверить текст", "--entry", "jebiga_technical_writer")
        archive = next(self.out.glob("jebiga-core-*.zip"))
        with ZipFile(archive) as bundle:
            assets = {Path(path).name for path in bundle.namelist() if "/assets/adapters/" in path}
            self.assertEqual(assets, {file.name for file in (ROOT / "adapters").glob("*.py")})
            for path in bundle.namelist():
                self.assertNotIn("/scripts/policy/", path)
                self.assertNotIn(Path(path).name, {"SKILL.md", "openai.yaml"})
                self.assertNotIn(Path(path).name, {"employees.py", "employees.md", "staffing.py", "budget.py", "qualification.py",
                                                   "management.md", "staffing.md", "budget.md", "qualification.md"})
                self.assertNotIn(Path(path).suffix, {".toml", ".team", ".agent", ".workflow", ".expertise"})
                for name in (ANALYST, "jebiga_project_manager", "jebiga_staffing", "interview.py", "interview.sqlite"):
                    self.assertNotIn(name, path)
                    self.assertNotIn(name.encode(), bundle.read(path))
            bundle.extractall(self.home)
        unpacked = self.home / archive.stem
        instructions = self.project / "AGENTS.md"
        instructions.write_text("LOCAL")
        self.run_cli(unpacked / "install.py", ".")
        self.run_cli(unpacked / "install.py", ".")
        shutil.rmtree(unpacked)
        knowledge = json.loads(self.run_cli(self.cli, "runtime", "knowledge"))
        self.assertFalse(knowledge["organization"]["available"])
        for source in ("aider", "vectara", "finbench", "openrouter", "litellm", "aipm", "ceo",
                       "magister", "pm_agi", "reqelicit", "process", "dii"):
            self.assertEqual(knowledge["public"][source]["origin"], "bundle")
            self.assertGreater(knowledge["public"][source]["count"], 0)
        analysis = json.loads(self.run_cli(self.cli, "runtime", "knowledge", "--domain", "business_analysis",
                                            "--public-only"))
        self.assertEqual(set(analysis["public"]), {"reqelicit", "process", "dii"})
        self.assertNotIn("organization", analysis)
        self.assertFalse((self.project / ".jebiga/resources.json").exists())
        self.assertEqual(instructions.read_text(), "LOCAL")
        self.assertFalse((self.project / ".jebiga/source").exists())
        self.assertFalse((self.project / ".githooks").exists())
        start = self.run_cli(self.cli, "new")
        self.assertIn("Каталог пуст.", start)
        self.assertFalse((self.first / "team").exists())
        self.run_cli(self.cli, "add", "JEBIGA-001", ANALYST, fail=True)
        self.run_cli(self.cli, "install-team", team, fail=True)
        self.run_cli(self.cli, "install-roles", self.package)
        self.assertNotIn("jebiga_qa", self.run_cli(self.cli, "list", "JEBIGA-001"))
        self.run_cli(self.cli, "extend", "JEBIGA-001")
        self.run_cli(self.cli, "add", "JEBIGA-001", ANALYST, "jebiga_qa")
        self.assertEqual({p.stem for p in (self.first / "roles").iterdir()}, {ANALYST, "jebiga_qa"})
        self.assertFalse((self.first / "interview.sqlite").exists())

    def test_legacy_workspace_is_separate_and_read_only(self):
        old = self.project / ".ade/tasks/ADE-001"
        old.mkdir(parents=True)
        (old / "task.md").write_text("Карточка ADE-001")
        (old / "revision").write_text("local")
        (old / "result.md").write_text("Итог")
        self.run_cli(ROOT / "install.py", "--core", ".")
        self.run_cli(self.cli, "new")
        self.assertEqual(self.first.name, "JEBIGA-001")
        self.assertIn(".ade/tasks/ADE-001/result.md", self.run_cli(self.cli, "context", "ADE-001"))
        self.assertIn(".jebiga/tasks/JEBIGA-001/task.md", self.run_cli(self.cli, "context", self.first.name))
        self.run_cli(self.cli, "result", "ADE-001", stdin="Другое решение", fail=True)
        self.run_cli(self.cli, "context", "ADE-001/../../", fail=True)
        (old / "task.md").rename(old / "original")
        (old / "task.md").symlink_to(old / "original")
        self.run_cli(self.cli, "context", "ADE-001", fail=True)
        self.assertEqual((old / "result.md").read_text(), "Итог")

    def editing(self):
        guide = (self.project / SKILL / "references/extensions.md").read_text()
        folder = self.project / ".jebiga/extensions"
        files = re.findall(r"```toml\n(.*?)```", guide, re.S)
        self.assertEqual(len(files), 4)
        for filename, text in zip(("jebiga_editor.agent", "units.expertise", "review.workflow", "editing.team"), files):
            (folder / filename).write_text(text)
        return folder

    def test_adr_0001_four_states_on_one_offline_core(self):
        team = self.team_archive("research", "Выяснить причину задержки", "--entry", "jebiga_project_manager",
                                 "--member", ANALYST, "--service", "jebiga_staffing", "--part", "interview")
        self.run_cli(ROOT / "install.py", "--core", ".")
        original = self.cli.read_bytes()
        self.assertIn("Каталог пуст.", self.run_cli(self.cli, "list"))
        local = self.editing()
        self.run_cli(self.cli, "use", "editing")
        self.run_cli(self.cli, "new")
        context = self.run_cli(self.cli, "context", "JEBIGA-001")
        self.assertIn("Найдите числа", context)
        self.assertIn("Прочитайте указанный документ", context)
        self.assertNotIn("интервью", context.lower())
        self.assertEqual([p.stem for p in (self.first / "roles").iterdir()], ["jebiga_editor"])
        self.assertFalse((self.first / "interview.sqlite").exists())
        self.run_cli(self.cli, "result", "JEBIGA-001", stdin="Единицы указаны.")
        self.run_cli(self.cli, "result", "JEBIGA-001", stdin="Повтор.", fail=True)
        self.assertEqual((self.first / "result.md").read_text().strip(), "Единицы указаны.")
        for agent in self.out.glob("*.agent"):
            shutil.copyfile(agent, local / agent.name)
        self.run_cli(self.cli, "install-team", team, fail=True)
        self.run_cli(ROOT / "install.py", "--core", "--module", self.module, ".")
        self.run_cli(self.cli, "install-team", team)
        self.run_cli(self.cli, "install-team", team)
        self.run_cli(self.cli, "use", "research")
        self.run_cli(self.cli, "new")
        task = self.first.parent / "JEBIGA-002"
        context = self.run_cli(self.cli, "context", task.name)
        self.assertIn("Основной чат — jebiga_project_manager", context)
        self.assertIn("Не просите заказчика выбирать профиль или методику интервью", context)
        brief = self.run_cli(self.cli, "brief", task.name, ANALYST)
        self.assertIn("интервью", brief)
        self.assertIn("requirements_interview", brief)
        self.assertIn("Сами выбирайте профиль и методику интервью", brief)
        self.assertNotIn("requirements_interview", self.run_cli(self.cli, "list"))
        self.assertNotIn("интервью", (task / "roles" / (ANALYST + ".toml")).read_text())
        self.assertNotIn("после каждых 12", self.run_cli(self.cli, "brief", task.name, "jebiga_project_manager").lower())
        script = task / "team/tools/interview.py"
        self.assertIn("process", json.loads(self.run_cli(script, "profiles")))
        initial = json.loads(self.run_cli(script))
        batch = dict(version=0, method=initial["method"], changes=[dict(op="profile", name="process")])
        saved = self.run_cli(script, "record", stdin=json.dumps(batch))
        self.run_cli(self.cli, "use", "--none")
        for folder in (local, self.project / ".jebiga/teams"):
            folder.rename(self.home / folder.name)
        self.assertIn("Каталог пуст.", self.run_cli(self.cli, "list"))
        self.assertIn("Каталог пуст.", self.run_cli(self.cli, "new"))
        self.assertEqual(self.run_cli(script), saved)
        old_db = (task / "interview.sqlite").read_bytes()
        legacy = ROOT / "components/interview/tools/interview.py"
        self.assertEqual(self.run_cli(legacy, "--task", task.name, "show"), saved)
        self.run_cli(legacy, "--task", task.name, "record", stdin=json.dumps(batch), fail=True)
        old = self.project / ".ade/tasks/ADE-002"
        old.mkdir(parents=True)
        for name in ("revision", "interview.sqlite"):
            shutil.copyfile(task / name, old / name)
        self.assertEqual(self.run_cli(legacy, "--task", old.name, "show"), saved)
        self.run_cli(legacy, "--task", old.name, "record", stdin=json.dumps(batch), fail=True)
        self.assertEqual((old / "interview.sqlite").read_bytes(), old_db)
        self.assertEqual((task / "interview.sqlite").read_bytes(), old_db)
        self.assertIn("Найдите числа", self.run_cli(self.cli, "context", "JEBIGA-001"))
        self.assertEqual(self.cli.read_bytes(), original)
        self.run_cli(self.cli, "install-roles", self.package)
        self.run_cli(self.cli, "install-team", team)
        self.run_cli(self.cli, "new", "--team", "research")
        self.assertEqual(self.run_cli(script), saved)

    def test_incomplete_team_leaves_no_task_and_rejects_unsafe_paths(self):
        team = self.team_archive("check", "Проверить комплект", "--entry", "jebiga_qa")
        self.run_cli(ROOT / "install.py", "--core", ".")
        folder = self.editing()
        config = folder / "editing.team"
        original = config.read_text()
        for invalid in [original.replace("jebiga_editor", "jebiga_missing"), original.replace("units", "missing"),
                        original.replace("review", "../escape")]:
            config.write_text(invalid)
            self.run_cli(self.cli, "new", "--team", "editing", fail=True)
        config.write_text(original)
        flow = folder / "review.workflow"
        flow.write_text(flow.read_text() + '\ntools = ["tools/../escape.py"]\n')
        self.run_cli(self.cli, "use", "editing", fail=True)
        self.assertFalse(self.first.exists())
        with ZipFile(team, "a") as z:
            z.writestr("../escape", "текст")
        self.run_cli(self.cli, "install-roles", self.package)
        self.run_cli(self.cli, "install-team", team, fail=True)
        self.assertFalse((self.project / ".jebiga/teams").exists())

    def test_upgrade_adds_roles_without_replacing_existing_task_profiles(self):
        self.run_cli(ROOT / "install.py", "--core", ".")
        self.run_cli(self.cli, "install-roles", self.package)
        self.run_cli(self.cli, "install-roles", self.package)
        self.run_cli(self.cli, "new")
        origin = json.loads(self.package.read_text())
        old = origin["roles"]["jebiga_python"]
        origin["version"] = next_version(origin["version"])
        origin["roles"]["jebiga_python"] = old + "\n# Новая редакция\n"
        origin["roles"]["jebiga_extra"] = old.replace("jebiga_python", "jebiga_extra")
        self.package.write_text(json.dumps(origin))
        self.run_cli(self.cli, "install-roles", self.package)
        self.assertNotIn("jebiga_extra", self.run_cli(self.cli, "list", "JEBIGA-001"))
        self.assertIn("jebiga_extra", self.run_cli(self.cli, "new"))
        self.run_cli(self.cli, "extend", "JEBIGA-001")
        for number in ("JEBIGA-001", "JEBIGA-002"):
            self.run_cli(self.cli, "add", number, "jebiga_extra", "jebiga_python")
        self.assertEqual((self.first / "roles/jebiga_python.toml").read_text(), old)
        self.assertEqual((self.first.parent / "JEBIGA-002/roles/jebiga_python.toml").read_text(),
                         origin["roles"]["jebiga_python"])
        self.run_cli(self.cli, "new", "--local-roles", fail=True)
        self.run_cli(ROOT / "install.py", ".", fail=True)

    def build_expertise(self):
        self.run_cli(self.build, "--expertise", "0.1.0", "--output", self.out)
        return self.out / "jebiga-expertise-0.1.0.json"

    def staff(self, *args, **kwargs):
        if args[0] in ("trial", "check"):
            args = (*args, "--issuer", "jebiga_staffing")
        return self.run_cli(self.cli, "staff", "JEBIGA-001", *args, **kwargs)

    def issue(self, work, agent, case="Проверить критерии на контрольном примере"):
        name = f"case-{work}-{agent}.md"
        (self.first / name).write_text(case)
        self.staff("issue", work, agent, "--issuer", "jebiga_staffing", "--case", name)

    def propose(self, *args, **kwargs):
        return self.staff("propose", *args, "--stage", "Проверка", "--reason", "Два канала заказа",
                          "--goal", "Проверить остаток", **kwargs)

    def employee(self, agent, role):
        self.run_cli(self.cli, "employee", "register", agent, role, "--manual", "--basis", "Ручная выдача")

    def staffed_project(self, name, goal, *members, parts=(), formats=(), picks=()):
        self.run_cli(ROOT / "install.py", "--core", "--module", self.module, ".")
        package = self.build_expertise()
        self.run_cli(self.cli, "install-roles", self.package)
        self.run_cli(self.cli, "install-expertise", package)
        options = []
        for key, values in (("--member", members), ("--part", parts), ("--publication", formats), ("--pick", picks)):
            for value in values:
                options.extend((key, value))
        self.run_cli(self.cli, "compose", name, "--goal", goal, "--entry", "jebiga_project_manager",
                     "--service", "jebiga_staffing", "--from", self.components, *options)
        self.run_cli(self.cli, "new", "--team", name)
        self.employee("observer", "jebiga_qa")
        return package

    def train_analyst(self, name, goal, named=False, parts=()):
        package = self.staffed_project(name, goal, ANALYST, parts=parts)
        if named:
            self.employee("ba", ANALYST)
            self.propose("recruitment", ANALYST, "--employee", "ba")
            self.staff("approve", "1", "--decision", "Согласовано")
        self.staff("policy", "training", "automatic", "--decision", "Обучать в этой задаче")
        self.propose("training", ANALYST, "stock_reservation", "--test", "Два заказа. Один резерв")
        number = "3" if named else "2"
        self.staff("trial", number)
        self.staff("check", number, "pass", "--evidence", "Один резерв")
        return package

    def update_reservation(self, package, version, original, updated):
        data = json.loads(package.read_text())
        data["version"] = version
        topic = data["expertise"]["stock_reservation"]
        self.assertIn(original, topic)
        data["expertise"]["stock_reservation"] = topic.replace(original, updated)
        package.write_text(json.dumps(data))
        self.run_cli(self.cli, "install-expertise", package)

    def test_staffing_review_respects_decisions_and_only_repeats_a_verified_test(self):
        package = self.train_analyst("training", "Проверить обновление экспертизы")
        review = ("review", "--stage", "Приёмка")
        journal = self.first / "staffing.json"
        before = journal.read_bytes()
        self.assertIn("Новых заявок нет", self.staff(*review))
        self.update_reservation(package, "0.2.0", "Проследите", "Проверьте")
        self.staff("status")
        self.assertEqual(before, journal.read_bytes())
        self.assertIn("#3 pending", self.staff(*review))
        record = json.loads(journal.read_text())[-1]
        self.assertEqual(record["previous_version"], "0.1.0")
        self.assertEqual(record["test"], "Два заказа. Один резерв")
        self.assertEqual(record["stage"], "Приёмка")
        self.assertIn("Новых заявок нет", self.staff(*review))
        self.staff("trial", "3", fail=True)
        self.staff("reject", "3", "--decision", "Отклонено")
        self.assertIn("уже рассмотрена", self.staff(*review))
        self.staff("policy", "qualification_update", "automatic", "--decision", "Проверять обновления")
        self.update_reservation(package, "0.3.0", "Проверьте судьбу", "Опишите судьбу")
        self.assertIn("#5 testing", self.staff(*review))
        self.assertIn("Опишите судьбу", self.staff("trial", "5"))
        self.staff("check", "5", "fail", "--evidence", "Два резерва")
        self.assertIn("уже рассмотрена", self.staff(*review))
        self.staff("policy", "qualification_update", "fixed", "--decision", "Заморозить")
        self.update_reservation(package, "0.4.0", "Опишите судьбу", "Сверьте судьбу")
        self.assertIn("обновление запрещено", self.staff(*review))
        self.assertIn("Проследите судьбу", self.run_cli(self.cli, "brief", "JEBIGA-001", ANALYST))

    def test_staffing_rollback_needs_previous_pass_and_another_trial(self):
        package = self.train_analyst("rollback", "Восстановить проверенную методику")
        brief = (self.cli, "brief", "JEBIGA-001", ANALYST)
        original = self.run_cli(*brief)
        rollback = ("rollback", ANALYST, "stock_reservation", "--test", "Один резерв на два заказа")
        self.propose(*rollback, fail=True)
        self.update_reservation(package, "0.2.0", "Проследите", "Проверьте")
        self.staff("review", "--stage", "Разработка")
        self.staff("approve", "3", "--decision", "Проверить обновление")
        self.staff("trial", "3")
        self.staff("check", "3", "pass", "--evidence", "Один резерв")
        self.assertIn("#4 pending", self.propose(*rollback))
        self.staff("approve", "4", "--decision", "Проверить прежний метод")
        self.staff("check", "4", "pass", "--evidence", "Без задания", fail=True)
        self.assertIn("Проследите судьбу", self.staff("trial", "4"))
        self.assertIn("Проверьте судьбу", self.run_cli(*brief))
        self.staff("check", "4", "pass", "--evidence", "Один резерв, повтор отмены безопасен")
        self.assertEqual(original, self.run_cli(*brief))
        self.assertIn("уже рассмотрена", self.staff("review", "--stage", "Контроль"))
        self.propose(*rollback, fail=True)

    def test_staffing_retire_does_not_grant_permission_to_update(self):
        package = self.train_analyst("retire", "Снять дополнительное назначение", parts=("interview",))
        method = (ANALYST, "stock_reservation")
        self.propose("retire", ANALYST, "requirements_interview", fail=True)
        self.staff("policy", "training", "approval", "--decision", "Согласовать снятие")
        self.assertIn("#4 pending", self.propose("retire", *method))
        self.assertIn("stock_reservation", self.run_cli(self.cli, "brief", "JEBIGA-001", ANALYST))
        self.staff("approve", "4", "--decision", "Завершить назначение")
        brief = self.run_cli(self.cli, "brief", "JEBIGA-001", ANALYST)
        self.assertIn("requirements_interview", brief)
        self.assertNotIn("stock_reservation", brief)
        self.run_cli(self.cli, "equip", "JEBIGA-001", *method, fail=True)
        self.propose("retire", *method, fail=True)
        self.staff("policy", "training", "automatic", "--decision", "Разрешить обучение")
        self.update_reservation(package, "0.2.0", "Проследите", "Проверьте")
        learn = ("training", *method, "--test", "Один резерв на два заказа")
        self.assertIn("#6 pending", self.propose(*learn))
        self.staff("policy", "qualification_update", "fixed", "--decision", "Запретить обновления")
        self.staff("approve", "6", "--decision", "Закрытая заявка", fail=True)
        self.propose(*learn, fail=True)
        self.assertEqual(brief, self.run_cli(self.cli, "brief", "JEBIGA-001", ANALYST))

    def test_budget_guide_runs_from_offline_core_zip(self):
        with ZipFile(next(self.out.glob("jebiga-core-*.zip"))) as archive:
            archive.extractall(self.home / "core")
        self.run_cli(next((self.home / "core").glob("*/install.py")), "--module", self.module, ".")
        self.editing()
        refs = self.project / SKILL / "references"
        qualification = (refs / "qualification.md").read_text()
        catalog, profile = re.findall(r"```toml\n(.*?)```", qualification, re.S)
        (self.project / "competencies.toml").write_text(catalog)
        (self.project / "work.toml").write_text(profile)
        guide = (refs / "budget.md").read_text()
        plan, = re.findall(r"```toml\n(.*?)```", guide, re.S)
        (self.project / "review.toml").write_text(plan)
        request = None
        for line in guide.splitlines():
            if not line.startswith('python3 "$jebiga" '):
                continue
            if " record " in line:
                (self.first / "check.md").write_text("Пропуск только у числа 25")
            if " finish " in line:
                (self.first / "review.md").write_text("Замечания приняты")
            if " decide N " in line:
                self.assertIsNotNone(request, "До решения нужна заявка на бюджет")
                line = line.replace(" decide N ", f" decide {request} ")
            args = shlex.split(line)[2:]
            if args[0] == "budget" and args[1] not in ("status", "history"):
                self.assertEqual(args[-4:-1], ["--prepared-by", "writer", "--review"])
                self.assertRegex(args[-1], r"^check-[a-z-]+[.]json$")
                # Подставляем учебный протокол для текущей редакции временного проекта.
                args = args[:-4]
            result = self.run_cli(self.cli, *args)
            if " request " in line:
                request = json.loads(result)["id"]
            if " budget status" in line:
                remaining = json.loads(result)["resources"]
        self.assertEqual(remaining["credit"]["available"], "7.5")
        self.assertEqual(remaining["slot"]["available"], "1")
        status = json.loads(self.run_cli(self.cli, "budget", "status"))
        self.assertEqual(status["resources"]["credit"]["limit"], "30")

    def test_budget_gates_automatic_training_in_installed_team(self):
        self.staffed_project("training_cost", "Оценить затраты на обучение", ANALYST)
        self.assertIn("jebiga_financial_analyst", self.run_cli(self.cli, "list", "JEBIGA-001"))
        budget = (self.cli, "budget")
        self.run_cli(*budget, "set", "--limit", "rusk=50", "--capacity", "slot=1", "--decision", "Лимиты")
        self.staff("policy", "training", "automatic", "--decision", "Обучать участников")
        self.propose("training", ANALYST, "stock_reservation", "--test", "Два канала")
        self.staff("trial", "2", fail=True)
        self.staff("check", "2", "pass", "--evidence", "Без испытания", fail=True)
        result = self.run_cli(*budget, "overhead", "JEBIGA-001", "staff.2", ROOT / "examples/budget/inspection.toml")
        self.assertIn("Два канала", self.staff("trial", "2"))
        self.staff("check", "2", "pass", "--evidence", "Один резерв")
        self.run_cli(*budget, "close", str(json.loads(result)["id"]), "--reason", "Без расходов")
        self.assertIn("Бюджет проекта", self.run_cli(self.cli, "context", "JEBIGA-001"))

    def test_qualification_tracks_approved_changes_to_method_scope(self):
        package = self.train_analyst("methods", "Проверить влияние экспертизы на допуск", named=True, parts=("interview",))
        q = (self.cli, "qualify", "JEBIGA-001")
        folder = self.first / "team/methods/qualification"
        self.run_cli(*q, "define", folder / "discovery.toml", "--catalog", folder / "competencies.toml")
        self.run_cli(*q, "candidate", "DISCOVERY", "ba", ANALYST, "--basis", "Ведёт интервью")
        grant = (*q, "admit", "DISCOVERY", "ba", "--reason", "Проверено")
        self.run_cli(*grant, fail=True)
        self.issue("DISCOVERY", "ba")
        (self.first / "check.md").write_text("Варианты уточнения цели")
        self.run_cli(*q, "record", "DISCOVERY", "ba", "discovery", "2", "pass", "--reviewer", "jebiga_staffing",
                     "--proof", "check.md", "--observed", "Цель уточнена", "--method", "requirements_interview")
        self.run_cli(*grant)
        self.update_reservation(package, "0.2.0", "[instructions]", 'develops = ["discovery"]\n[instructions]')
        self.assertIn("#4 pending", self.staff("review", "--stage", "Проверка"))
        self.staff("approve", "4", "--decision", "Проверить новую область применения")
        self.staff("trial", "4")
        self.assertIn("admitted", self.run_cli(*q, "status"))
        self.staff("check", "4", "pass", "--evidence", "Проверен метод")
        self.assertIn("blocked", self.run_cli(*q, "status"))
        self.assertIn("методика изменилась", self.run_cli(*q, "compare", "DISCOVERY"))
        self.run_cli(*grant, fail=True)

    def test_editor_guide_keeps_role_and_optional_method_separate(self):
        self.run_cli(ROOT / "install.py", "--core", "--module", self.module, ".")
        guide = (ROOT / "docs/usage.md").read_text().split("### Как создать агента", 1)[1]
        guide = guide.split("### Как определить и проверить компетенцию", 1)[0]
        role, method = re.findall(r"```toml\n(.*?)```", guide, re.S)
        _, start, equip = re.findall(r"```sh\n(.*?)```", guide, re.S)
        folder = self.project / ".jebiga/extensions"

        def commands(block):
            for line in block.splitlines():
                if line.startswith('python3 "$jebiga" '):
                    yield self.run_cli(self.cli, *shlex.split(line)[2:])

        editor = tomllib.loads(role)["name"]
        instructions = tomllib.loads(method)["instructions"][editor].strip()
        (folder / f"{editor}.agent").write_text(role)
        *_, before = commands(start)
        self.assertIn(tomllib.loads(role)["developer_instructions"].strip(), before)
        self.assertNotIn(instructions, before)

        (folder / "time_limits.expertise").write_text(method)
        steps = commands(equip)
        next(steps)  # extend добавляет методику в каталог задачи.
        self.assertEqual(self.run_cli(self.cli, "brief", "JEBIGA-001", editor), before)
        _, after = steps
        self.assertIn(before.strip(), after)
        self.assertIn(instructions, after)
        self.run_cli(self.cli, "new", "--no-team")
        self.run_cli(self.cli, "add", "JEBIGA-002", editor)
        self.assertEqual(self.run_cli(self.cli, "brief", "JEBIGA-002", editor), before)

    def qualification_guide(self):
        self.run_cli(ROOT / "install.py", "--core", "--module", self.module, ".")
        self.editing()
        self.run_cli(self.cli, "new", "--team", "editing")
        guide = (self.project / SKILL / "references/qualification.md").read_text()
        catalog, profile = re.findall(r"```toml\n(.*?)```", guide, re.S)
        (self.project / "competencies.toml").write_text(catalog)
        (self.project / "work.toml").write_text(profile)
        (self.first / "check.md").write_text("Раздел 3. Замечание только к длине 25.")
        (self.first / "review.md").write_text("Результат принят.")
        manual, _ = guide.split("## Испытание и допуск")
        common, variants = manual.split("## 3. Выберите исполнителя")
        ordinary, permission = variants.split("### Как привязать разрешение к допуску")
        for line in common.splitlines():
            if line.startswith('python3 "$jebiga" '):
                self.run_cli(self.cli, *shlex.split(line)[2:])
        return ordinary, permission

    def test_qualification_guide_works_offline(self):
        ordinary, _ = self.qualification_guide()
        for line in ordinary.splitlines():
            if line.startswith('python3 "$jebiga" '):
                self.run_cli(self.cli, *shlex.split(line)[2:])
        self.assertIn("finished", self.run_cli(self.cli, "qualify", "JEBIGA-001", "status"))

    def test_permission_guide_works_offline(self):
        _, permission = self.qualification_guide()
        source = {"decision.md": "Разрешаю работу.", "stop.md": "Отзываю разрешение.",
                  "cancel.md": "Снимаю работу с плана."}
        for line in permission.splitlines():
            if line.startswith('python3 "$jebiga" '):
                command, _, file = line.partition(" < ")
                args = shlex.split(command)[2:]
                result = self.run_cli(self.cli, *args, stdin=source[file] if file else None)
                if args[-1] == "status":
                    self.assertEqual(json.loads(result)[0]["status"], "blocked")
        self.assertIn("withdrawn", self.run_cli(self.cli, "qualify", "JEBIGA-001", "status"))

    def test_qualification_runtime_guide_works_offline(self):
        self.staffed_project("discovery", "Проверить допуск аналитика", ANALYST, parts=("interview",))
        self.admit_analyst()

    def admit_analyst(self, request="1", method=None):
        adapter = self.home / "reader.py"
        adapter.write_text("""
import json, sys
r = json.load(sys.stdin)
reply = dict(api=1, model=r["model"])
if r["action"] == "describe":
    reply.update(adapter="reader", engine="test", version="1.0.0", available=True, delivery="local", tools=[])
else:
    assert "requirements_interview" in r["instructions"]
    reply.update(id=r["id"], usage={}, result=r["purpose"] + " " + r["context"])
print(json.dumps(reply))
""")
        self.run_cli(self.cli, "runtime", "add", "local_reader", "--adapter", adapter, "--model", "test")
        folder = self.first / "team/methods/qualification"
        self.run_cli(self.cli, "qualify", "JEBIGA-001", "define", folder / "discovery.toml",
                     "--catalog", folder / "competencies.toml", *(("--method", method) if method else ()))
        guide = (self.project / SKILL / "references/qualification.md").read_text()
        _, example = guide.split("## Испытание и допуск")
        (self.first / "check.md").write_text("Протокол демонстрационной проверки.")
        trial, body = "", None
        for line in example.splitlines():
            if line.startswith("echo "):
                body = shlex.split(line)[1]
                if " > .jebiga/tasks/" in line:
                    (self.first / "case.md").write_text(body)
            if line.strip().startswith('python3 "$jebiga" '):
                args = shlex.split(line.replace("RUN_ID", trial))[2:]
                if "--trial" in args:
                    self.assertEqual(args[-2], "<")
                    body = (self.project / args[-1]).read_text()
                    args = args[:-2]
                if args[:3] == ["staff", "JEBIGA-001", "approve"]:
                    args[3] = request
                output = self.run_cli(self.cli, *args, stdin=body)
                if method and args[2] == "record":
                    args[5] = "apply_" + method
                    del args[args.index("--method"):args.index("--method") + 2]
                    self.run_cli(self.cli, *args)
                if args[0] == "staff":
                    continue
                report = json.loads(output)
                body = None
                if "--trial" in args:
                    trial = report["id"]
        self.assertTrue(trial)
        self.assertEqual(report["binding"]["agent"], "analyst_a")
        self.assertIn("work Запрос заказчика", report["result"])

    def record_interview(self, fail=False, **batch):
        script = self.first / "team/tools/interview.py"
        state = json.loads(self.run_cli(script))
        batch.update(version=state["version"], method=state["method"])
        result = self.run_cli(script, "record", stdin=json.dumps(batch), fail=fail)
        if not fail:
            return json.loads(result)

    def prepare_problem(self):
        areas = ["intent", "outcome", "scope", "authority", "success", "assumption"]
        self.record_interview(changes=[
            dict(op="open", id="Q", question="Зачем нужна проверка?", decision="Цель", impact="Критерии",
                 risk="Не учтём посетителей", owner="customer", when="сейчас", areas=areas),
            dict(op="answer", id="Q", source="customer", answer="Найти очередь", result="Выявить задержку"),
            dict(op="domain", id="D", depends=["Q"], topic="Цель", need="Сверить запрос",
                 sufficient=True, kind="intent", basis="Заказчик уточнил цель")])
        self.record_interview(draft=dict(title="Посещение выставки", problem="Группа ждёт у входа.",
                                         impact="Экскурсия задерживается.", outcome="Выявить причину задержки.",
                                         scope="Вход на выставку", details="Сравнить время прихода и входа.",
                                         flow=["Приход группы", "Ожидание", "Вход"]))

    def test_interview_staffing_and_expert_review_on_installed_team(self):
        self.staffed_project("exhibition", "Выяснить причину очереди", ANALYST, parts=("interview",))
        script = self.first / "team/tools/interview.py"
        goal = dict(op="open", id="Q", question="Что проверить?", decision="Цель", impact="Сценарий",
                    risk="Пропустить очередь", owner="customer", when="сейчас",
                    areas=["intent", "outcome", "scope", "authority", "success", "assumption"])
        gap = dict(op="domain", id="D", topic="Вход на выставку", depends=["Q"], sufficient=False,
                   kind="claim", statement="Все посетители входят через главный вход.",
                   need="Выявить пропуски в наблюдениях", basis="Нет примера входа группы")
        self.record_interview(changes=[goal, dict(op="answer", id="Q", source="customer",
                              answer="Очередь на входе", result="Выявить задержки"), gap])
        request = json.loads(self.run_cli(script, "staffing"))
        self.assertIn("jebiga_qa", request["catalog"])
        self.assertIn("Кадров", request["service"])
        self.assertEqual(request["requests"]["D"]["need"], gap["need"])
        self.assertNotIn("nodes", request)
        choice = dict(op="staffing", id="D", route="recruitment", agent="observer", skill="observation_planning",
                      estimate="Два часа", when="После получения схемы и журнала",
                      search="Проверены сотрудники и каталог", reason="Нет действующего наблюдателя")
        self.record_interview(changes=[choice])
        evidence = self.first / "evidence/plan.md"
        expert = dict(op="expert", id="D", revision=1, fact_ref="JEBIGA-001:fact.entry@3")
        clear = dict(expert, no_gaps="Оба входа учтены")
        self.record_interview(changes=[clear], fail=True)
        self.propose("recruitment", "jebiga_qa", "--employee", "observer")
        self.staff("approve", "1", "--decision", "Проверить полноту")
        folder = ROOT / "examples/qualification"
        work = self.first / "facts.toml"
        decision = request["requests"]["D"]["decision"]
        work.write_text((folder / "exhibition.toml").read_text().replace('"E1"', '"CHECK_FACTS"')
                        .replace('"R1"', f'"{decision}"'))
        q = (self.cli, "qualify", self.first.name)
        self.run_cli(*q, "define", work, "--catalog", folder / "competencies.toml")
        self.run_cli(*q, "candidate", "CHECK_FACTS", "observer", "--basis", "Проверить полноту")
        self.record_interview(changes=[clear], fail=True)
        self.issue("CHECK_FACTS", "observer")
        (self.first / "trial.md").write_text("Проверил вход двух групп")
        for skill in ("group_activity_design", "observation_planning"):
            self.run_cli(*q, "record", "CHECK_FACTS", "observer", skill, "2", "pass",
                         "--observed", "Выполнено", "--reviewer", "jebiga_staffing", "--proof", "trial.md")
        self.run_cli(*q, "admit", "CHECK_FACTS", "observer", "--reason", "Испытание пройдено")
        self.run_cli(self.cli, "brief", self.first.name, "--work", "CHECK_FACTS")
        self.record_interview(changes=[clear], fail=True)
        catalog = self.first / "combined.toml"
        checks = self.first / "team/methods/qualification/competencies.toml"
        catalog.write_text((folder / "competencies.toml").read_text() + "\n" + checks.read_text())
        work.write_text(work.read_text().replace("[required]", "[required]\nfact_checking = 2\napply_example_mapping = 3"))
        self.run_cli(*q, "define", work, "--catalog", catalog, "--method", "example_mapping", "--method", "counterevidence")
        self.run_cli(*q, "candidate", "CHECK_FACTS", "observer", "--basis", "Сверить источники")
        self.run_cli(*q, "admit", "CHECK_FACTS", "observer", "--reason", "Нет испытания", fail=True)
        (self.first / "methods.md").write_text("Новая проверка источников и критериев")
        issue = json.loads(self.staff("issue", "CHECK_FACTS", "observer", "--issuer", "jebiga_staffing",
                                      "--case", "methods.md"))
        self.assertEqual(set(issue["skills"]), {"fact_checking", "apply_example_mapping", "apply_counterevidence"})
        for skill, level in (("fact_checking", "2"), ("apply_example_mapping", "3"), ("apply_counterevidence", "2")):
            self.run_cli(*q, "record", "CHECK_FACTS", "observer", skill, level, "pass",
                         "--observed", "Выявил расхождения", "--reviewer", "jebiga_staffing", "--proof", "trial.md")
        self.run_cli(*q, "admit", "CHECK_FACTS", "observer", "--reason", "Проверены источники")
        expert.update(revision=2)
        clear.update(revision=2)
        fact_fixture.admit(self, decision, review=True, request=2)
        fact_fixture.fact(self, "open", fact_fixture.claim(decision), 0)
        submitted = fact_fixture.fact(self, "submit", fact_fixture.finding(self), 1)
        self.record_interview(changes=[dict(clear, fact_ref=submitted["ref"])], fail=True)
        reviewed_entry = fact_fixture.fact(self, "review", fact_fixture.review(submitted), 2)
        self.assertEqual(reviewed_entry["ref"], expert["fact_ref"])
        for invalid in (dict(choice, agent="other"), dict(choice, skill="exhibition_layout")):
            self.record_interview(changes=[invalid, clear], fail=True)
        for invalid in (dict(clear, revision=1), expert, dict(expert, questions=["missing"]),
                        dict(clear, sources=[]), dict(clear, verdict="refuted")):
            self.record_interview(changes=[invalid], fail=True)
        followup = dict(goal, id="Q2", depends=["Q"], areas=["groups"], question="Учитываем вход групп?")
        state = self.record_interview(changes=[
            dict(op="area", name="groups", description="Групповой вход"), followup,
            dict(expert, questions=["Q2"], followup="Q2")])
        self.assertEqual(state["domains"]["D"]["report"]["agent"], "observer")
        self.assertEqual(state["blockers"], ["Q2"])
        self.assertFalse(state["ready_for_draft"])
        self.assertIn("d_D -.-> n_Q2", self.run_cli(script, "diagram"))
        reply = dict(op="answer", id="Q2", source="customer", answer="Да", result="Включить группы")
        self.record_interview(changes=[reply], fail=True)
        ask = dict(op="ask", id="Q2", branch="Входы", review=dict(
            focus="groups", signal="ambiguity", authority="decision", gap="Группы входят отдельно",
            applicable=True, blocked=False, applicability="Неясно, включать ли группы в наблюдение", step="examples",
            checked="Обнаружен второй вход", neutral=True, plain=True, alternatives=[
                dict(answer="Да", effect="Учесть оба входа"), dict(answer="Нет", effect="Оставить основной вход")]))
        self.record_interview(changes=[ask], fail=True)
        self.admit_analyst(request="3", method="example_mapping")
        self.record_interview(changes=[ask])
        self.record_interview(changes=[reply, dict(op="wrap", id="W2")])
        state = self.record_interview(changes=[dict(op="answer", id="W2", source="customer", answer="Нет", more=False)])
        self.assertEqual(state["unassessed"], ["Q2"])
        self.assertFalse(state["ready_for_draft"])
        state = self.record_interview(changes=[dict(gap, id="D2", depends=["Q2"], topic="Группы",
                                                     sufficient=True, kind="intent", basis="Включить обе очереди")])
        self.assertTrue(state["ready_for_draft"])
        self.run_cli(script, "staffing", fail=True)
        doc = dict(title="Посещение выставки", problem="Очередь", impact="Задержки", outcome="Найти причину",
                   scope="Оба входа", details="Измерить ожидание", flow=["Приход", "Ожидание"])
        self.record_interview(draft=doc, fail=True)
        # В ходе интервью та же сотрудница освоила дополнительную методику.
        # Её прежний отчёт утрачивает силу, но вопросы сохраняются.
        method_report(self, "example_mapping", "interview", state["method_context"], "DISCOVERY", "CHECK_FACTS")
        folder = self.first / "team/methods/qualification"
        self.run_cli(*q, "define", folder / "discovery.toml", "--catalog", folder / "competencies.toml",
                     "--method", "example_mapping", "--method", "five_whys")
        self.run_cli(*q, "candidate", "DISCOVERY", "analyst_a", "--basis", "Дополнительный приём")
        case = "Проверьте разные объяснения одной задержки."
        self.issue("DISCOVERY", "analyst_a", case)
        trial = json.loads(self.run_cli(self.cli, "run", self.first.name, "--work", "DISCOVERY", "--trial",
                                        "analyst_a", stdin=case))
        history = json.loads(self.run_cli(*q, "history", "DISCOVERY"))
        self.assertEqual(history[-1]["skills"], ["apply_five_whys"])
        original = next(row for row in history if row["action"] == "admit")
        (self.first / "why.md").write_text("Сравнила две причины задержки.")
        record = json.loads(self.run_cli(
            *q, "record", "DISCOVERY", "analyst_a", "apply_five_whys", "2", "pass", "--run-id", trial["id"],
            "--reviewer", "jebiga_staffing", "--proof", "why.md", "--observed", "Сопоставила объяснения"))
        renewed = json.loads(self.run_cli(*q, "admit", "DISCOVERY", "analyst_a", "--reason", "Подтверждены обе методики"))
        self.assertEqual(renewed["evidence"], {**original["evidence"], "apply_five_whys": record["id"]})
        self.record_interview(draft=doc, fail=True)
        _, conclusion = method_report(self, "example_mapping", "interview", state["method_context"],
                                      "DISCOVERY", "CHECK_FACTS")
        self.record_interview(draft=doc)
        text = (self.first / "problem-v1.md").read_text()
        for expected in ("Опровергнуто", "Включить группы", "Проверить оба входа", "evidence/plan.md",
                         "https://records.example.edu/visits", "Таблица 1", "2025-01-02", "fact_checking.md",
                         "counterevidence.methodology", "Обозначение входа не доказывает проход.", "2099-01-01"):
            self.assertIn(expected, text)
        self.record_interview(approval="Согласовано", draft_version=1)
        self.assertEqual(self.run_cli(script, "handoff"), text)
        accepted = conclusion.read_bytes()
        conclusion.write_text("{}")
        self.run_cli(script, "handoff", fail=True)
        conclusion.write_bytes(accepted)
        evidence.write_text("Схема изменилась")
        self.run_cli(script, "handoff", fail=True)
        self.run_cli(*q, "define", folder / "exhibition.toml", "--catalog", folder / "competencies.toml", fail=True)
        evidence.write_text("Вход B предназначен для групп.")
        self.assertEqual(self.run_cli(script, "handoff"), text)
        fact_fixture.fact(self, "open", fact_fixture.claim(decision), 3)
        self.run_cli(script, "handoff", fail=True)
        state = self.record_interview(changes=[gap, choice])
        self.assertNotEqual(state["domains"]["D"]["decision"], decision)
        self.record_interview(changes=[clear], fail=True)

    def test_recruitment_does_not_replace_admission_or_restore_it_after_release(self):
        self.staffed_project("observation", "Согласовать порядок наблюдения", ANALYST, parts=("interview",))
        q = (self.cli, "qualify", "JEBIGA-001")
        folder = ROOT / "examples/qualification"
        define = (*q, "define", folder / "exhibition.toml", "--catalog", folder / "competencies.toml")
        self.run_cli(*define, fail=True)
        self.prepare_problem()
        self.run_cli(*define, fail=True)
        self.record_interview(approval="Согласую первую редакцию.", draft_version=1)
        self.run_cli(*define)
        self.run_cli(*q, "candidate", "E1", "observer", "jebiga_qa", "--basis", "Проверка сценария")
        (self.first / "trial.md").write_text("Протокол испытания")
        self.staff("issue", "E1", "observer", "--issuer", "jebiga_staffing", "--case", "trial.md", fail=True)
        def verify():
            self.issue("E1", "observer")
            for skill in ("group_activity_design", "observation_planning"):
                self.run_cli(*q, "record", "E1", "observer", skill, "2", "pass",
                             "--observed", "Выполнено", "--reviewer", "jebiga_staffing", "--proof", "trial.md")
        grant = (*q, "admit", "E1", "observer", "--reason", "Уровни подтверждены")
        brief = (self.cli, "brief", "JEBIGA-001", "jebiga_qa", "--work", "E1")
        self.propose("recruitment", "jebiga_qa", "--employee", "observer")
        self.run_cli(*grant, fail=True)
        self.staff("approve", "1", "--decision", "Подключить")
        self.run_cli(*brief, fail=True)
        self.run_cli(*grant, fail=True)
        verify()
        self.run_cli(*grant)
        self.assertIn("observer", self.run_cli(*brief))
        document = self.first / "problem-v1.md"
        original = document.read_bytes()
        document.write_text("Изменили без согласования")
        self.run_cli(*brief, fail=True)
        document.write_bytes(original)
        self.staff("policy", "recruitment", "automatic", "--decision", "Разрешаю подбор")
        self.propose("release", "jebiga_qa")
        self.run_cli(*brief, fail=True)
        self.propose("recruitment", "jebiga_qa", "--employee", "observer")
        self.run_cli(*brief, fail=True)
        self.run_cli(*grant, fail=True)
        verify()
        self.run_cli(*grant)
        self.assertIn("observer", self.run_cli(*brief))
        self.record_interview(feedback="Уточните состав группы.", draft_version=1)
        self.run_cli(*brief, fail=True)
        self.run_cli(self.cli, "result", "JEBIGA-001", stdin="Итог", fail=True)
        self.record_interview(draft=dict(title="Посещение выставки", problem="Сборная группа ждёт у входа.",
                                         impact="Задержка", outcome="Найти причину", scope="Вход",
                                         details="Измерить время.", flow=["Ожидание", "Вход"],
                                         revision_note="Уточнили состав группы."))
        self.run_cli(*brief, fail=True)
        self.record_interview(approval="Согласую вторую редакцию.", draft_version=2)
        self.assertIn("observer", self.run_cli(*brief))
        self.run_cli(self.cli, "result", "JEBIGA-001", stdin="Рано", fail=True)
        (self.first / "visit.md").write_text("Сценарий проверен.")
        self.run_cli(*q, "finish", "E1", "--proof", "visit.md", "--reason", "Сценарий принят")
        self.run_cli(self.cli, "result", "JEBIGA-001", stdin="Итог")

    def test_message_addresses_follow_staffing_and_do_not_grant_access(self):
        self.staffed_project("messages", "Проверить доставку поручений", ANALYST)
        send = (self.cli, "message", "JEBIGA-001", "send", "--from", ANALYST, "--to", "jebiga_qa", "--key", "review")
        self.propose("recruitment", "jebiga_qa", "--employee", "observer")
        self.run_cli(*send, stdin="Проверка", fail=True)
        self.staff("approve", "1", "--decision", "Включить в состав")
        self.run_cli(*send, stdin="Проверка")
        self.run_cli(self.cli, "brief", "JEBIGA-001", "jebiga_qa", "--work", "review", fail=True)
        self.propose("release", "jebiga_qa")
        self.staff("approve", "2", "--decision", "Работа закончена")
        self.run_cli(*send, stdin="Проверка", fail=True)
        self.run_cli(self.cli, "message", "JEBIGA-001", "inbox", "jebiga_qa", fail=True)

    def test_staffing_approval_release_and_separate_permissions(self):
        self.staffed_project("permissions", "Подобрать сотрудника для проверки", ANALYST)
        service = self.staff("service")
        self.assertIn("Сначала сравните", service)
        self.assertIn(f"Совместимые экспертизы для {ANALYST}", service)
        self.assertIn("recruitment=approval", self.staff("status"))
        self.run_cli(self.cli, "add", "JEBIGA-001", "jebiga_qa", fail=True)
        self.run_cli(self.cli, "equip", "JEBIGA-001", ANALYST, "stock_reservation", fail=True)
        self.propose("recruitment", "jebiga_unknown", fail=True)
        self.propose("recruitment", "jebiga_staffing", fail=True)
        self.propose("release", ANALYST, fail=True)
        self.propose("recruitment", ANALYST, fail=True)
        self.propose("recruitment", "jebiga_qa", fail=True)
        self.assertIn("#1 pending", self.propose("recruitment", "jebiga_qa", "--employee", "observer"))
        self.propose("recruitment", "jebiga_qa", "--employee", "observer", fail=True)
        self.staff("approve", "1", "--decision", " ", fail=True)
        self.run_cli(self.cli, "brief", "JEBIGA-001", "jebiga_qa", fail=True)
        self.staff("reject", "1", "--decision", "Пока достаточно требований")
        self.staff("approve", "1", "--decision", "Поздно", fail=True)
        self.assertFalse((self.first / "roles/jebiga_qa.toml").exists())
        self.propose("recruitment", "jebiga_qa", "--employee", "observer")
        self.staff("approve", "2", "--decision", "Нужна независимая проверка")
        self.run_cli(self.cli, "brief", "JEBIGA-001", "jebiga_qa")
        self.staff("policy", "training", "fixed", "--decision", "Без новых методов")
        self.propose("training", "jebiga_qa", "stock_reservation", "--test", "Проверка", fail=True)
        self.assertIn("pending", self.propose("release", "jebiga_qa"))
        self.staff("approve", "4", "--decision", "Работа принята")
        self.run_cli(self.cli, "brief", "JEBIGA-001", "jebiga_qa", fail=True)
        self.run_cli(self.cli, "add", "JEBIGA-001", "jebiga_qa", fail=True)
        self.assertNotIn("Участник jebiga_qa", self.staff("status"))
        self.assertIn("Пока достаточно требований", self.staff("status"))
        self.run_cli(self.cli, "new", "--team", "permissions")
        self.assertIn("training=approval", self.run_cli(self.cli, "staff", "JEBIGA-002", "status"))

    def test_staffing_automatic_training_and_independent_package_update(self):
        package = self.staffed_project("updates", "Обновить методику резервирования", ANALYST)
        brief = (self.cli, "brief", "JEBIGA-001", ANALYST)
        base = self.run_cli(*brief)
        self.staff("policy", "training", "automatic", "--decision", "Разрешаю обучение")
        method = (ANALYST, "stock_reservation", "--test", "Два заказа. Остаток неотрицательный")
        self.propose("qualification_update", *method, fail=True)
        self.propose("training", ANALYST, "stock_reservation", fail=True)
        self.propose("training", "jebiga_project_manager", *method[1:], fail=True)
        self.assertIn("#2 testing", self.propose("training", *method))
        self.staff("check", "2", "pass", "--evidence", "Пропуск", fail=True)
        self.assertIn("Проследите судьбу", self.staff("trial", "2"))
        self.assertEqual(self.run_cli(*brief), base)
        self.staff("check", "2", "pass", "--evidence", "Из двух заказов выдан один")
        old = self.run_cli(*brief)
        self.assertIn("stock_reservation (0.1.0)", old)
        self.propose("training", *method, fail=True)
        self.propose("qualification_update", *method, fail=True)
        data = json.loads(package.read_text())
        data["version"] = "0.2.0"
        topic = data["expertise"]["stock_reservation"]
        data["expertise"]["stock_reservation"] = topic.replace("Проследите", "Проверьте")
        package.write_text(json.dumps(data))
        self.run_cli(self.cli, "install-expertise", package)
        self.assertIn("Проверьте обновление stock_reservation", self.run_cli(self.cli, "context", "JEBIGA-001"))
        self.assertIn("#3 pending", self.propose("qualification_update", *method))
        self.staff("trial", "3", fail=True)
        self.staff("approve", "3", "--decision", "Проверить обновление")
        self.assertIn("Проверьте судьбу", self.staff("trial", "3"))
        self.staff("check", "3", "fail", "--evidence", "Не проверена отмена")
        self.assertEqual(self.run_cli(*brief), old)
        self.staff("policy", "qualification_update", "automatic", "--decision", "Обновлять после проверки")
        self.propose("qualification_update", *method)
        self.staff("trial", "5")
        self.staff("check", "5", "pass", "--evidence", " ", fail=True)
        self.staff("check", "5", "pass", "--evidence", "Проверена отмена. Остаток равен одному")
        current = self.run_cli(*brief)
        self.assertIn("stock_reservation (0.2.0)", current)
        self.assertNotIn("Проследите судьбу", current)
        self.assertNotIn("Проверьте обновление", self.staff("status"))
        self.assertEqual((self.first / "expertise-revision").read_text().strip(), "0.1.0")
        self.assertIn("pending", self.propose("recruitment", "jebiga_qa", "--employee", "observer"))

    def test_staffing_custom_team_limits_and_fixed_rule(self):
        self.run_cli(ROOT / "install.py", "--core", "--module", self.module, ".")
        folder = self.editing()
        self.run_cli(self.cli, "install-roles", self.package)
        config = folder / "editing.team"
        original = config.read_text()
        section = '\n[staffing]\nservice = "jebiga_resources"\n'
        for invalid in ['max_members = true', 'max_members = 0', 'training = "yes"', 'other = 1']:
            config.write_text(original + section + invalid)
            self.run_cli(self.cli, "new", "--team", "editing", fail=True)
        config.write_text(original + section.replace("jebiga_resources", "jebiga_missing"))
        self.run_cli(self.cli, "new", "--team", "editing", fail=True)
        self.assertFalse(self.first.exists())
        config.write_text(original + section + 'max_members = 2\ntraining = "fixed"\nrecruitment = "automatic"')
        self.run_cli(self.cli, "new", "--team", "editing")
        self.staff("policy", "training", "automatic", "--decision", "Смена", fail=True)
        self.assertIn("applied", self.propose("recruitment", "jebiga_qa"))
        self.propose("recruitment", "jebiga_python", fail=True)
        self.assertIn("applied", self.propose("release", "jebiga_qa"))
        self.assertIn("applied", self.propose("recruitment", "jebiga_python"))
        self.assertIn("Участник jebiga_python", self.staff("status"))

    def test_core_examples_work_offline_and_send_distinct_instructions(self):
        archive = next(self.out.glob("jebiga-core-*.zip"))
        with ZipFile(archive) as bundle:
            bundle.extractall(self.home)
        unpacked = self.home / archive.stem
        self.run_cli(unpacked / "install.py", ".")
        shutil.rmtree(unpacked)
        examples = ROOT / "examples"
        self.run_cli(self.cli, "install-roles", self.package)
        folder = self.project / ".jebiga/extensions"
        self.assertEqual(list(folder.iterdir()), [])
        topic = folder / "order_pickup.expertise"
        agent = folder / "jebiga_logistics.agent"
        shutil.copyfile(examples / topic.name, topic)
        self.assertIn("order_pickup", self.run_cli(self.cli, "list"))
        self.assertNotIn(agent.stem, self.run_cli(self.cli, "new"))
        self.run_cli(self.cli, "add", "JEBIGA-001", ANALYST)
        original = self.run_cli(self.cli, "equip", "JEBIGA-001", ANALYST, topic.stem)
        self.assertIn("Разберите один заказ", original)
        shutil.copyfile(examples / agent.name, agent)
        topic.write_text(topic.read_text().replace("Разберите", "Проверьте") +
                         '\njebiga_logistics = "Проверьте возврат со склада."\n')
        self.run_cli(self.cli, "extend", "JEBIGA-001")
        self.run_cli(self.cli, "add", "JEBIGA-001", agent.stem)
        self.run_cli(self.cli, "equip", "JEBIGA-001", agent.stem, topic.stem, fail=True)
        self.assertEqual(self.run_cli(self.cli, "brief", "JEBIGA-001", ANALYST), original)
        self.assertIn("jebiga_business_analyst, jebiga_logistics", self.run_cli(self.cli, "new"))
        agent.unlink()
        topic.unlink()
        self.assertNotIn("order_pickup", self.run_cli(self.cli, "list"))
        self.run_cli(self.cli, "extend", "JEBIGA-002")
        self.run_cli(self.cli, "add", "JEBIGA-002", ANALYST, agent.stem)
        analyst = self.run_cli(self.cli, "equip", "JEBIGA-002", ANALYST, topic.stem)
        logistics = self.run_cli(self.cli, "equip", "JEBIGA-002", agent.stem, topic.stem)
        self.assertIn("Проверьте один заказ", analyst)
        self.assertNotIn("возврат со склада", analyst)
        self.assertIn("Проследите путь", logistics)
        self.assertIn("возврат со склада", logistics)
        self.assertNotIn("Проверьте один заказ", logistics)

    def test_invalid_extensions_cannot_change_an_open_task(self):
        self.run_cli(ROOT / "install.py", "--core", ".")
        folder = self.project / ".jebiga/extensions"
        self.run_cli(self.cli, "new")
        self.run_cli(self.cli, "install-roles", self.package)
        self.run_cli(self.cli, "install-expertise", self.build_expertise())
        role = 'name = "{}"\ndescription = "Описание"\ndeveloper_instructions = "Метод"'
        method = 'name = "{}"\ndescription = "Описание"\n[instructions]\n{} = "Метод"'
        for filename, content in [
                ("jebiga_business_analyst.agent", role.format(ANALYST)),
                ("jebiga_python.agent", role.format("jebiga_python")),
                ("jebiga_other.agent", role.format("jebiga_typo")),
                ("bad.agent", role.format("bad")),
                ("broken.expertise", "name ="),
                ("unknown.expertise", method.format("unknown", "jebiga_typo")),
                ("stock_reservation.expertise", method.format("stock_reservation", ANALYST))]:
            with self.subTest(filename=filename):
                path = folder / filename
                path.write_text(content)
                self.run_cli(self.cli, "list", fail=True)
                self.run_cli(self.cli, "new", fail=True)
                self.run_cli(self.cli, "extend", "JEBIGA-001", fail=True)
                path.unlink()
        link = folder / "jebiga_other.agent"
        external = self.home / "outside"
        external.write_text(role.format("jebiga_other"))
        link.symlink_to(external)
        self.run_cli(self.cli, "new", fail=True)
        self.assertNotIn("jebiga_qa", self.run_cli(self.cli, "list", "JEBIGA-001"))
        self.assertFalse((self.first / "expertise-revision").exists())
        self.assertFalse((self.first / "extensions.json").exists())
        self.assertFalse((self.first.parent / "JEBIGA-002").exists())

    def test_local_profiles_and_packages_do_not_shadow_each_other(self):
        self.run_cli(ROOT / "install.py", "--core", ".")
        folder = self.project / ".jebiga/extensions"
        local = folder / "jebiga_python.agent"
        local.write_text(json.loads(self.package.read_text())["roles"]["jebiga_python"])
        self.run_cli(self.cli, "new")
        self.run_cli(self.cli, "install-roles", self.package, fail=True)
        self.assertFalse((self.project / ".jebiga/catalogs").exists())
        local.unlink()
        self.run_cli(self.cli, "install-roles", self.package)
        self.run_cli(self.cli, "extend", "JEBIGA-001", fail=True)
        self.assertIn("проект ", self.run_cli(self.cli, "list", "JEBIGA-001"))
        self.assertNotIn("проект ", self.run_cli(self.cli, "list"))
        example = ROOT / "examples/order_pickup.expertise"
        shutil.copyfile(example, folder / example.name)
        self.run_cli(self.cli, "install-expertise", self.build_expertise())
        self.run_cli(self.cli, "new")
        self.run_cli(self.cli, "add", "JEBIGA-002", ANALYST)
        both = self.run_cli(self.cli, "equip", "JEBIGA-002", ANALYST, "order_pickup", "stock_reservation")
        self.assertIn("order_pickup (проект ", both)
        self.assertIn("stock_reservation (0.1.0)", both)

    def test_optional_expertise_is_scoped_to_each_agent_and_task(self):
        self.run_cli(ROOT / "install.py", "--core", ".")
        self.run_cli(self.cli, "install-roles", self.package)
        package = self.build_expertise()
        self.assertNotIn("stock_reservation", self.run_cli(self.cli, "new"))
        self.run_cli(self.cli, "install-expertise", package)
        self.run_cli(self.cli, "add", "JEBIGA-001", ANALYST)
        base = (self.first / "roles" / (ANALYST + ".toml")).read_bytes()
        equip = [self.cli, "equip", "JEBIGA-001"]
        self.run_cli(*equip, ANALYST, "stock_reservation", fail=True)
        self.run_cli(self.cli, "extend", "JEBIGA-001")
        self.run_cli(*equip, "jebiga_qa", "stock_reservation", fail=True)
        self.run_cli(*equip, ANALYST, "stock_reservation", "missing", fail=True)
        self.assertFalse((self.first / "expertise").exists())
        self.run_cli(*equip, ANALYST, "stock_reservation")
        brief = self.run_cli(*equip, ANALYST, "state_transitions", "stock_reservation")
        self.assertEqual(brief.count("Экспертиза stock_reservation"), 1)
        self.assertIn("Экспертиза state_transitions", brief)
        self.assertIn("Проследите судьбу", brief)
        self.assertNotIn("Одновременно оформите", brief)
        self.run_cli(self.cli, "install-roles", self.package)
        self.run_cli(self.cli, "extend", "JEBIGA-001")
        self.run_cli(self.cli, "add", "JEBIGA-001", "jebiga_qa", "jebiga_backend")
        qa = self.run_cli(*equip, "jebiga_qa", "stock_reservation")
        self.assertIn("Одновременно оформите", qa)
        self.assertNotIn("Проследите судьбу", qa)
        self.run_cli(*equip, "jebiga_backend", "stock_reservation", fail=True)
        self.run_cli(*equip, "../invalid", "stock_reservation", fail=True)
        self.assertEqual((self.first / "roles" / (ANALYST + ".toml")).read_bytes(), base)
        self.assertEqual(self.run_cli(self.cli, "brief", "JEBIGA-001", ANALYST), brief)
        self.run_cli(self.cli, "new")
        self.run_cli(self.cli, "add", "JEBIGA-002", ANALYST)
        self.assertNotIn("Экспертиза stock_reservation", self.run_cli(self.cli, "brief", "JEBIGA-002", ANALYST))

    def test_expertise_release_is_pinned_and_validated(self):
        self.run_cli(ROOT / "install.py", "--core", ".")
        self.run_cli(self.cli, "install-roles", self.package)
        package = self.build_expertise()
        self.run_cli(self.cli, "install-roles", package, fail=True)
        self.run_cli(self.cli, "install-expertise", self.package, fail=True)
        self.run_cli(self.cli, "install-expertise", package)
        self.run_cli(self.cli, "new")
        data = json.loads(package.read_text())
        topics = data["expertise"]
        topics["stock_reservation"] = topics["stock_reservation"].replace("Проследите", "НОВАЯ ВЕРСИЯ")
        package.write_text(json.dumps(data))
        self.run_cli(self.cli, "install-expertise", package, fail=True)
        data["version"] = "0.2.0"
        topics["extra"] = topics["state_transitions"].replace("state_transitions", "extra")
        package.write_text(json.dumps(data))
        self.run_cli(self.cli, "install-expertise", package)
        self.run_cli(self.cli, "extend", "JEBIGA-001")
        self.run_cli(self.cli, "new")
        for task, expected in [("JEBIGA-001", "Проследите судьбу"), ("JEBIGA-002", "НОВАЯ ВЕРСИЯ")]:
            self.run_cli(self.cli, "add", task, ANALYST)
            brief = self.run_cli(self.cli, "equip", task, ANALYST, "stock_reservation", "extra")
            self.assertIn(expected, brief)
            self.assertIn("Экспертиза extra (0.2.0)", brief)

    def test_rejected_packages_leave_active_catalog_intact(self):
        self.run_cli(ROOT / "install.py", "--core", ".")
        self.run_cli(self.cli, "install-roles", self.package)
        expected = self.run_cli(self.cli, "list")
        package = json.loads(self.package.read_text())
        roles = package["roles"]
        newer = next_version(package["version"])
        changed = dict(roles, jebiga_qa=roles["jebiga_qa"] + "\n# Изменение\n")
        for edits in (dict(format="jebiga-roles/2"), dict(version="../unsafe"), dict(version="0.0.1"),
                      dict(roles=changed), dict(version=newer, roles=dict(roles, jebiga_qa="invalid")),
                      dict(version=newer, roles={"jebiga_qa": roles["jebiga_qa"]}),
                      dict(version=newer, roles=dict(roles, jebiga_business_analyst="invalid"))):
            self.package.write_text(json.dumps({**package, **edits}))
            self.run_cli(self.cli, "install-roles", self.package, fail=True)
        self.assertEqual(self.run_cli(self.cli, "list"), expected)
        self.assertEqual([p.name for p in (self.project / ".jebiga/catalogs").iterdir()], [package["version"] + ".json"])
