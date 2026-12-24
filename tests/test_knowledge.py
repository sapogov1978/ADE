"""Актуализация методик без внешней сети и платных моделей."""

from copy import deepcopy
from datetime import datetime, timedelta, timezone
from hashlib import sha256
import json
from pathlib import Path
import sys
import tempfile
import tomllib
import unittest
from urllib.parse import urlsplit

import test_releases

sys.path.insert(0, str(test_releases.ROOT / "tools"))
import check_methods
from policy import editions, governance, knowledge, monitor, practice
import workspace


def page(value):
    return sha256(value.casefold().encode()).hexdigest(), [value]


def seed(root, library):
    folder = root / "method-watch"
    monitor.watch(library, folder, lambda url: page("Первая версия"))
    monitor.watch(library, folder, lambda url: page("Нужно второе наблюдение"))
    (folder / "catalog.json").write_text(json.dumps(library))
    return folder


def proposal(info):
    key = info["package"]["practice"]["steps"][0]["id"]
    return dict(event=info["event"], action="revise", reason="Изменился минимум наблюдений.",
                evidence="второе наблюдение", changes={"steps." + key + ".check": "Есть два наблюдения.",
                "trial": "Сравните две задержки выдачи.", "practice.pass": "Проверены оба случая."})


def decision(draft, action="approve"):
    return dict(revision=draft["revision"], decision=action, reason="Повторили сравнение.",
                positive="Два наблюдения приняты.", negative="Один случай отклонён.")


class TestChanges(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.lib = check_methods.packages()

    def test_all_packages_roundtrip_and_permissions(self):
        for name, item in self.lib.items():
            with self.subTest(name=name):
                data = proposal(dict(event="a", package=item))
                original = deepcopy(item)
                output = editions.propose("a", item, None, data, {})
                revised = output["candidate"]
                self.assertEqual(tomllib.loads(editions.render(revised)), revised)
                self.assertEqual(item, original)
                practice.bind(profile := {"required": {}}, [item])
                practice.bind(other := {"required": {}}, [revised])
                self.assertNotEqual(profile["conditions"], other["conditions"])
                for key in ("practice.pass", "trial"):
                    invalid = deepcopy(data)
                    del invalid["changes"][key]
                    with self.assertRaises(ValueError):
                        editions.propose("a", item, None, invalid, {})
                data["changes"]["source"] = "https://example.org"
                with self.assertRaises(ValueError):
                    editions.propose("a", item, None, data, {})

    def test_staff_methods_when_opm_is_unavailable(self):
        library = {k: v for k, v in self.lib.items() if v.get("domain") == "staffing"}
        self.assertTrue(library)

        def fetch(url):
            if urlsplit(url).hostname == "www.opm.gov":
                raise OSError("Сайт недоступен")
            return page(url)

        report = monitor.watch(library, self.root, fetch)
        for name, item in library.items():
            with self.subTest(method=name):
                sources = practice.summary(item)["sources"]
                expected = {url for url, row in report.items() if name in row["methods"]}
                self.assertEqual({r["url"] for r in sources}, expected)
                working = {urlsplit(url).hostname for url in expected if report[url]["status"] == "first"}
                self.assertGreaterEqual(len(working), 2)
                self.assertNotIn("www.opm.gov", working)
                guide = editions.guide(item, dict(url=item["source"], draft=dict(proposal=dict(reason="Проба")),
                                                  review=dict(reason="Проверено")))
                self.assertNotIn("Основной источник", guide)
                for ref in sources:
                    self.assertIn(f'[{ref["focus"]}]({ref["url"]})', guide)

    def test_other_sources_remain_visible_during_publisher_outage(self):
        # Повторяем сбой девяти сайтов 24.12.2026 без обращения к сети.
        offline = {"asq.org", "doi.org", "onlinelibrary.wiley.com", "pubmed.ncbi.nlm.nih.gov",
                   "www.gao.gov", "www.lean.org", "www.open.edu", "www.pmi.org", "www.scrum.org"}

        def fetch(url):
            if urlsplit(url).hostname in offline:
                raise OSError("Сайт недоступен")
            return page(url)

        report = monitor.watch(self.lib, self.root, fetch)
        for name in self.lib:
            sources = {url: row["status"] for url, row in report.items() if name in row["methods"]}
            if any(urlsplit(url).hostname in offline for url in sources):
                with self.subTest(method=name):
                    self.assertIn("unavailable", sources.values())
                    available = [urlsplit(url).hostname for url, status in sources.items() if status == "first"]
                    self.assertGreaterEqual(len(available), 3)
                    self.assertGreaterEqual(len(set(available)), 2)

    def test_outage_retry_staleness_and_recovery(self):
        item = self.lib["lean"]
        library = {"lean": item}
        folder = seed(self.root, library)
        def down(url):
            raise OSError("Сеть недоступна")
        now = datetime.now(timezone.utc)
        monitor.watch(library, folder, down, force=False, now=now)
        self.assertIn("второе наблюдение", knowledge.brief(folder, library, "lean")["diff"])
        later = now + timedelta(days=8)
        outage = monitor.watch(library, folder, down, force=False, now=later)
        self.assertTrue(all(v["pending"] for v in outage.values()))
        with self.assertRaises(ValueError):
            knowledge.brief(folder, library, "lean")
        self.assertEqual(outage, monitor.watch(library, folder, lambda _: page("a"), force=False, now=later))
        report = monitor.watch(library, folder, lambda _: page("Первая версия"), force=False, now=later + timedelta(days=1))
        self.assertTrue(all(r["status"] == "same" for r in report.values()))
        self.assertEqual({r["status"] for r in knowledge.pending(folder, library)}, {"expired"})

    def test_shared_url_editorial_no_cross_acknowledgement(self):
        a, b = self.lib["lean"], self.lib["scrum"]
        b["source"] = a["source"]
        library = {"lean": a, "scrum": b}
        folder = seed(self.root, library)
        info = knowledge.brief(folder, library, "lean")
        proposal_data = dict(proposal(info), action="editorial", changes={})
        actors = {knowledge.AUTHOR: {"agent": "a"}, knowledge.CHECK: {"agent": "b"}}
        bad = dict(proposal_data, evidence="Придуманная цитата")
        with self.assertRaises(ValueError):
            knowledge.accept(None, folder, info, actors, bad)
        requested = knowledge.accept(None, folder, info, actors, proposal_data)
        info = knowledge.brief(folder, library, "lean")
        knowledge.accept(None, folder, info, actors, decision(requested))
        self.assertEqual([e["name"] for e in knowledge.pending(folder, library) if e["url"] == a["source"]], ["scrum"])
        self.assertFalse((folder / "editions").exists())
        self.assertEqual(editions.resolve(a, editions.history(folder))[0], a)
        monitor.watch(library, folder, lambda _: page("Первая версия"))
        self.assertEqual([e["name"] for e in knowledge.pending(folder, library)], ["lean"])
        journal = folder / "decisions.json"
        history = json.loads(journal.read_text())
        history[0]["base"] = "tampered"
        journal.write_text(json.dumps(history))
        with self.assertRaises(ValueError):
            editions.history(folder)

    def test_retry_timeout_but_keep_refusal(self):
        library = {"lean": self.lib["lean"]}
        calls = {}

        def fetch(url):
            calls[url] = calls.get(url, 0) + 1
            if url != library["lean"]["source"]:
                raise OSError("Отказ")
            if calls[url] == 1:
                raise TimeoutError()
            return page("Данные")

        rows = monitor.watch(library, self.root, fetch)
        for url, row in rows.items():
            self.assertEqual(calls[url], 2 if row["status"] == "first" else 1)
        self.assertEqual(rows[library["lean"]["source"]]["status"], "first")


class TestService(unittest.TestCase):
    def cli(self, *args, **kw):
        return self.case.run_cli(self.case.cli, *args, **kw)

    def setUp(self):
        self.case = c = test_releases.TestReleases()
        self.addCleanup(c.doCleanups)
        c.setUp()
        self.staff = ("jebiga_methodologist", "jebiga_method_reviewer")
        c.staffed_project("methods", "Проверить процедуры", *self.staff, parts=("methodology",))
        self.root = c.project / ".jebiga"
        self.lib = {"five_whys": check_methods.packages()["five_whys"]}
        self.folder = seed(self.root, self.lib)
        self.file = c.home / "input.json"
        self.kw = ("knowledge", "brief", "five_whys")

    def provision(self, automated=False):
        c = self.case
        if automated:
            adapter = c.home / "reader.py"
            adapter.write_text('''
import json,sys
r = json.load(sys.stdin)
reply = dict(api=1, model=r["model"])
if r["action"] == "describe":
    reply.update(adapter="reader", engine="test", version="1.0.0", available=True, delivery="local", tools=[])
else:
    if r["purpose"] == "trial":
        result = "Установлено изменение критерия"
    else:
        obj = json.loads(r["context"])
        if obj.get("action") == "create_expertise":
            result = dict(request=obj["gap"]["request"], name="ticket_compare", description="Сверка редакций",
                          instructions="Сравните редакции и даты.", limits="Только материалы проекта.",
                          example="Замену пометьте.", counterexample="Без даты оставьте вопрос открытым.")
        elif obj["draft"]:
            result = dict(revision=obj["draft"]["revision"], decision="approve", reason="Проверено",
                          positive="Два источника приняты", negative="Единственный отклонён")
        else:
            key = obj["package"]["practice"]["steps"][0]["id"]
            result = dict(event=obj["event"], action="revise", reason="Нужны два подтверждения",
                          evidence="второе наблюдение", changes={"steps." + key + ".action": "Соберите два факта.",
                          "trial": "Проверьте оба отчёта.", "practice.pass": "Есть два свидетельства."})
            if "независимо" in obj["diff"]:
                result["changes"] = {"steps." + key + ".action": "Проверьте независимость.",
                                     "trial": "Определите общий источник.", "practice.pass": "Источники независимы."}
    reply.update(id=r["id"], usage={}, result=json.dumps(result))
print(json.dumps(reply))
''')
            self.cli("runtime", "add", "local_reader", "--adapter", adapter, "--model", "test")
        q = ("qualify", c.first.name)
        for n, (work, path) in enumerate(knowledge.PROFILES.items()):
            agent = ("author", "checker")[n]
            role = self.staff[n]
            if automated:
                self.cli("employee", "register", agent, role, "--runtime", "local_reader", "--basis", "Проверка")
            else:
                c.employee(agent, role)
            c.propose("recruitment", role, "--employee", agent)
            c.staff("approve", str(n + 1), "--decision", "Согласовано")
            self.cli(*q, "define", c.first / "team" / path, "--catalog",
                     c.first / "team/methods/qualification/competencies.toml")
            self.cli(*q, "candidate", work, agent, "--basis", "Проверяет источники")
            case = "Найдите изменение критерия"
            c.issue(work, agent, case)
            extra = []
            if automated:
                trial = json.loads(self.cli("run", c.first.name, "--work", work, "--trial", agent, stdin=case))
                extra = ["--run-id", trial["id"]]
            (c.first / "check.md").write_text("Найден и проверен критерий")
            self.cli(*q, "record", work, agent, "method_analysis", str(n + 2), "pass", "--reviewer", "jebiga_staffing",
                     "--proof", "check.md", "--observed", "Есть проверка исключения", *extra)
            self.cli(*q, "admit", work, agent, "--reason", "Проверен")

    def submit(self, command, data, fail=False):
        self.file.write_text(json.dumps(data))
        result = self.cli("knowledge", command, self.case.first.name, "five_whys", self.file, fail=fail)
        return result if fail else json.loads(result)

    def gap(self, automated=False):
        self.provision(automated)
        c = self.case
        role = "jebiga_project_manager"
        c.employee("pm", role)
        c.propose("recruitment", role, "--employee", "pm")
        c.staff("approve", "3", "--decision", "Назначен")
        profile = c.home / "work.toml"
        profile.write_text(f'task="SOURCES"\nrole="{role}"\ndecision="R"\nresult="Сверить разные источники"\n'
                           '[required]\nfact_checking=2\n')
        self.cli("qualify", c.first.name, "define", profile, "--catalog",
                 c.first / "team/methods/qualification/competencies.toml")
        gap, = self.match()["development"]
        self.assertEqual((gap["next"], gap["missing"]), ("develop", {"fact_checking": 2}))
        return ("develop", "SOURCES", "pm", "--issuer", "jebiga_staffing", "--service-task", c.first.name)

    def match(self):
        return json.loads(self.case.staff("match", "SOURCES", "--issuer", "jebiga_staffing"))

    def test_new_expertise_requires_review_then_training_then_qualification(self):
        args = self.gap()
        c = self.case
        path = self.root / "extensions/ticket_compare.expertise"
        data = json.loads(c.staff(*args))
        self.assertEqual(data["actor"]["agent"], "author")
        gap = data["context"]["gap"]
        self.assertEqual(gap["missing"], {"fact_checking": 2})
        proposal = dict(request=gap["request"], name="ticket_compare", description="Сверка редакций",
                        instructions="Сопоставьте даты и решения.", limits="Только записи из задания.",
                        example="Уточнение с датой.", counterexample="Источник без даты.")
        self.file.write_text(json.dumps(proposal))
        args += ("--proposal", self.file)
        reply = json.loads(c.staff(*args))
        self.assertEqual(reply["actor"]["agent"], "checker")
        draft = reply["context"]["draft"]
        review = c.home / "review.json"
        args += ("--review", review, "--test", "Сравните две противоречивые записи.")
        review.write_text(json.dumps(decision(draft, "reject")))
        self.assertEqual(json.loads(c.staff(*args))["status"], "rejected")
        self.assertFalse(path.exists())
        review.write_text(json.dumps(decision(draft)))
        self.file.write_text(json.dumps(dict(proposal, instructions="Подмена")))
        c.staff(*args, fail=True)
        self.assertFalse(path.exists())
        self.file.write_text(json.dumps(proposal))
        result = json.loads(c.staff(*args))
        self.assertEqual(result["status"], "pending")
        topic = tomllib.loads(path.read_text())
        self.assertEqual(topic["develops"], ["fact_checking"])
        self.assertEqual(list(topic["instructions"]), ["jebiga_project_manager"])
        self.assertEqual(self.match()["action"], "blocked")
        self.assertEqual(self.match()["development"][0]["next"], "pending")
        number = str(result["training"])
        c.staff("approve", number, "--decision", "Обучение разрешено")
        c.staff("trial", number)
        c.staff("check", number, "pass", "--evidence", "Разобраны даты и независимость источников")
        self.assertEqual(self.match()["selected"], {"SOURCES": "pm"})
        self.cli("brief", c.first.name, "--work", "SOURCES", fail=True)

    def test_automatic_expertise_honours_training_permission(self):
        c = self.case
        args = (*self.gap(True), "--auto", "--test", "Разберите ссылку на редакцию.")
        c.staff("policy", "training", "fixed", "--decision", "Запрет")
        self.assertEqual(self.match()["development"][0]["next"], "fixed")
        c.staff(*args, fail=True)
        self.assertFalse((self.root / "extensions/ticket_compare.expertise").exists())
        c.staff("policy", "training", "automatic", "--decision", "Разрешено испытание")
        result = json.loads(c.staff(*args))
        self.assertEqual(result["status"], "testing")
        self.assertIn("Сравните редакции", c.staff("trial", str(result["training"])))
        self.assertEqual(self.match()["action"], "blocked")
        c.staff("check", str(result["training"]), "fail", "--evidence", "Перепутаны даты")
        self.assertEqual(self.match()["development"][0]["next"], "train")
        c.staff(*args, fail=True)

    def test_manual_reject_revise_and_requalify(self):
        c = self.case
        data = proposal(json.loads(self.cli(*self.kw)))
        self.submit("submit", data, fail=True)
        self.provision()
        self.cli("knowledge", "process", c.first.name, "five_whys", fail=True)
        entry = "jebiga_project_manager"
        self.cli("compose", "inquiry", "--goal", "Изучить причины", "--from", c.components,
                 "--part", "interview", "--entry", entry, "--member", test_releases.ANALYST, "--service", "jebiga_staffing")
        self.cli("new", "--team", "inquiry")
        old = self.root / "tasks/JEBIGA-002"
        definition = old / "team/methods/qualification"
        self.cli("qualify", old.name, "define", definition / "discovery.toml", "--catalog",
                 definition / "competencies.toml", "--method", "five_whys")
        package = "team/methods/interview/analysis/five_whys.expertise"
        old_raw = (old / package).read_text()
        draft = self.submit("submit", data)
        self.submit("review", dict(decision(draft), revision="ошибка"), fail=True)
        self.submit("review", decision(draft, "reject"))
        self.assertFalse((self.folder / "editions").exists())
        draft = self.submit("submit", data)
        self.cli("knowledge", "withdraw", "five_whys", "--revision", draft["revision"], "--reason", "Смена автора")
        revised = self.submit("submit", data)
        self.submit("review", decision(draft), fail=True)
        self.submit("review", decision(revised))
        self.submit("review", decision(draft), fail=True)
        self.assertEqual((old / package).read_text(), old_raw)
        self.assertEqual(len(list((self.folder / "editions").glob("*.md"))), 1)
        self.assertTrue((self.root / "workspace.sqlite").is_file())
        governance.check_basis(old, {"data": {}})
        governance.check_basis(old, {"data": {"basis_refs": ["project:method.five_whys@1"]}})
        self.assertIn("DISCOVERY", self.cli("staff", old.name, "status"))
        self.assertIn("JEBIGA-002", self.cli("knowledge", "status"))
        self.cli("new", "--team", "inquiry")
        new = self.root / "tasks/JEBIGA-003"
        revised = tomllib.loads((new / package).read_text())
        self.assertEqual(revised["trial"], "Сравните две задержки выдачи.")
        q = ("qualify", new.name)
        folder = new / "team/methods/qualification"
        self.cli(*q, "define", folder / "discovery.toml", "--catalog", folder / "competencies.toml", "--method", "five_whys")
        c.employee("analyst", test_releases.ANALYST)
        staff = ("staff", new.name)
        self.cli(*staff, "propose", "recruitment", test_releases.ANALYST, "--employee", "analyst",
                 "--reason", "Проверка", "--stage", "Анализ", "--goal", "Проверка")
        self.cli(*staff, "approve", "1", "--decision", "Одобрено")
        candidate = (*q, "candidate", "DISCOVERY", "analyst", "--basis", "Интервью")
        self.cli(*candidate)
        self.cli(*q, "trial", "DISCOVERY", "analyst", fail=True)
        self.cli(*staff, "policy", "qualification_update", "automatic", "--decision", "Повторять испытания")
        self.cli(*candidate)
        self.assertIn(revised["trial"], self.cli(*q, "trial", "DISCOVERY", "analyst"))
        self.cli(*q, "admit", "DISCOVERY", "analyst", "--reason", "Без результата", fail=True)

    def test_two_local_runs_then_no_repetition(self):
        self.provision(automated=True)
        # В кеше осталась одна правка. Проверка не обращается в сеть.
        url = self.lib["five_whys"]["source"]
        monitor.watch(self.lib, self.folder, lambda u: page("Нужно второе наблюдение" if u == url else "Первая версия"))
        self.cli("knowledge", "enable", "--service", self.case.first.name)
        self.cli("context", self.case.first.name)
        synced = json.loads(self.cli("knowledge", "sync"))
        self.assertEqual(synced["decisions"], 1)
        self.assertEqual(synced["issues"], [])
        result = next(iter(synced["attempts"].values()))["result"]
        self.assertEqual([r["status"] for r in result], ["review", "approve"])
        receipt = editions.history(self.folder)[0]
        self.assertNotEqual(receipt["draft"]["author"]["receipt"], receipt["reviewer"]["receipt"])
        self.assertNotIn(receipt["url"], [r["url"] for r in knowledge.pending(self.folder, self.lib)])
        self.cli("memory", self.case.first.name, "put", "decision", "--author", "owner", "--kind", "decision",
                 "--source", "review", "--depends", "project:method.five_whys@1", stdin="Вывод по предыдущей методике")
        monitor.watch(self.lib, self.folder, lambda u: page("Нужно второе наблюдение, снова" if u == url else "Первая версия"))
        failure = json.loads(self.cli("knowledge", "sync"))
        self.assertIn("failed", [row["status"] for row in failure["attempts"].values()])
        self.assertEqual(failure, json.loads(self.cli("knowledge", "sync")))
        self.assertEqual(failure["decisions"], 1)
        monitor.watch(self.lib, self.folder, lambda u: page("Нужно второе наблюдение независимо" if u == url else "Первая версия"))
        self.cli("knowledge", "sync")
        initial = self.lib["five_whys"]
        expected = test_releases.next_version(test_releases.next_version(initial["version"]))
        self.assertEqual(editions.resolve(initial, editions.history(self.folder))[0]["version"], expected)
        with self.assertRaises(workspace.StaleBasis):
            governance.check_basis(self.case.first, {"data": {"basis_refs": ["project:method.five_whys@1"]}})
        (alert,) = self.inbox(self.case, "jebiga_project_manager")
        (impact,) = json.loads(alert["body"])["changes"]
        self.assertEqual(impact["stale"], [self.case.first.name + ":decision"])
        self.assertFalse(self.inbox(self.case))
        c = self.case
        self.cli("compose", "interviews", "--from", c.components, "--goal", "Изучить причины",
                 "--entry", "jebiga_project_manager", "--member", test_releases.ANALYST,
                 "--part", "interview", "--service", "jebiga_staffing")
        self.cli("new", "--team", "interviews")
        task = self.root / "tasks/JEBIGA-002"
        self.cli("knowledge", "enable", "--trials", task.name, fail=True)
        staff = ("staff", task.name)
        self.cli(*staff, "policy", "qualification_update", "automatic", "--decision", "Проверять обновления")
        self.cli("employee", "register", "expert", test_releases.ANALYST, "--runtime", "local_reader", "--basis", "Опрос")
        self.cli(*staff, "propose", "recruitment", test_releases.ANALYST, "--employee", "expert",
                 "--stage", "Опрос", "--goal", "Изучить причины", "--reason", "Опрос")
        self.cli(*staff, "approve", "2", "--decision", "Согласовано")
        folder = task / "team/methods/qualification"
        q = ("qualify", task.name)
        self.cli(*q, "define", folder / "discovery.toml", "--catalog", folder / "competencies.toml", "--method", "five_whys")
        self.cli(*q, "candidate", "DISCOVERY", "expert", "--basis", "Проверка источников")
        self.cli("knowledge", "enable", "--trials", task.name)
        self.cli("knowledge", "sync")
        results = json.loads(self.cli("knowledge", "sync"))["trials"]
        self.assertEqual(len(results), 1)
        row = next(iter(results.values()))
        self.assertEqual(row["status"], "awaiting_hr", row)
        self.cli(*q, "admit", "DISCOVERY", "expert", "--reason", "Нет оценки", fail=True)
        (task / "report.md").write_text("Найден общий источник.")
        for skill in ("apply_five_whys", "discovery"):
            self.cli(*q, "record", "DISCOVERY", "expert", skill, "2", "pass", "--reviewer", "jebiga_staffing",
                     "--proof", "report.md", "--observed", "Сверены источники", "--run-id", row["receipt"])
        self.cli(*q, "admit", "DISCOVERY", "expert", "--reason", "Испытание пройдено")
        self.assertIn("expert", self.cli("method", task.name, "grant", "five_whys", "DISCOVERY"))
        self.cli(*q, "candidate", "DISCOVERY", "expert", "--basis", "Повторный подбор после согласования")
        self.assertEqual(len(json.loads(self.cli("knowledge", "sync"))["trials"]), 1)
        history = json.loads(self.cli(*q, "history", "DISCOVERY"))
        self.assertEqual(sum(r["action"] == "issue" for r in history), 1)
        self.cli(*q, "admit", "DISCOVERY", "expert", "--reason", "Прежняя оценка достаточна")
        self.cli("knowledge", "disable")
        self.cli("knowledge", "sync", fail=True)

    def project(self, label, with_staff=True):
        peer = test_releases.TestReleases()
        self.addCleanup(peer.doCleanups)
        peer.setUp()
        if with_staff:
            peer.staffed_project("analysis", "Разобрать задержки", test_releases.ANALYST, parts=("interview",))
        else:
            peer.run_cli(test_releases.ROOT / "install.py", "--core", "--module", peer.module, ".")
            peer.run_cli(peer.cli, "install-roles", peer.package)
            part = peer.components / "comparison"
            (part / "methods").mkdir(parents=True)
            (part / "component.toml").write_text(
                'name="comparison"\ndescription="Проверка"\nmethods=["methods/five_whys.expertise"]\n'
                'instructions="Сравните причины."')
            source = peer.components / "interview/methods/interview/analysis/five_whys.expertise"
            (part / "methods/five_whys.expertise").write_bytes(source.read_bytes())
            peer.run_cli(peer.cli, "compose", "compare", "--from", peer.components, "--part", "comparison",
                         "--goal", "Исследовать задержки", "--entry", "jebiga_technical_writer")
            peer.run_cli(peer.cli, "new", "--team", "compare")
        if label:
            peer.run_cli(peer.cli, "knowledge", "subscribe", self.case.project, "--name", label)
        return peer

    def inbox(self, peer, recipient="jebiga_staffing", task="JEBIGA-001", *, all_rows=False):
        args = ["--all"] if all_rows else []
        return json.loads(peer.run_cli(peer.cli, "message", task, "inbox", recipient, *args))

    def test_publisher_and_two_independent_projects(self):
        self.provision()
        active = self.project("exhibition")
        active.admit_analyst(method="five_whys")
        remote = self.project("spacecraft", with_staff=False)
        writer = "jebiga_technical_writer"
        active.run_cli(active.cli, "new", "--team", "analysis")
        (active.first.parent / "JEBIGA-002" / "result.md").write_text("Завершено")
        files = [active.first / "qualifications.json", active.first / "staffing.json",
                 active.first / "team/methods/interview/analysis/five_whys.expertise"]
        previous = [file.read_bytes() for file in files]
        self.cli("knowledge", "enable")
        self.assertEqual(self.inbox(active), [])
        report = json.loads(self.cli("knowledge", "sync"))
        self.assertEqual(report["projects"]["exhibition"]["active"], 1)
        self.assertEqual(report["projects"]["exhibition"]["delivered"], 2, report["projects"])
        self.assertEqual(report["projects"]["spacecraft"]["delivered"], 1)
        self.assertEqual(self.inbox(active, task="JEBIGA-002"), [])
        self.assertTrue(self.inbox(remote, writer))
        self.assertNotIn("analyst_a", json.dumps(report))
        (row,) = self.inbox(active)
        self.assertEqual(row["sender"], "!management")
        (notice,) = json.loads(row["body"])["changes"]
        self.assertEqual(notice["employees"], {"DISCOVERY": "analyst_a"})
        self.assertEqual(notice["current"], notice["available"])
        active.run_cli(active.cli, "message", active.first.name, "ack", "jebiga_staffing", str(row["id"]))
        active.run_cli(active.cli, "message", active.first.name, "send", "--from", "!management",
                       "--to", "jebiga_staffing", "--key", "fake", fail=True, stdin="Тест")
        self.cli("knowledge", "sync")
        self.assertEqual(self.inbox(active), [])
        self.assertEqual(len(self.inbox(active, all_rows=True)), 1)
        proposal_data = proposal(json.loads(self.cli(*self.kw)))
        draft = self.submit("submit", proposal_data)
        verdict = self.submit("review", decision(draft))
        self.assertEqual(verdict["projects"]["exhibition"]["delivered"], 2)
        self.assertEqual(verdict["projects"]["spacecraft"]["delivered"], 1)
        (update,) = self.inbox(active)
        change = json.loads(update["body"])["changes"][0]
        initial = self.lib["five_whys"]["version"]
        revised = test_releases.next_version(initial)
        self.assertEqual(change["available"], revised)
        self.assertEqual(change["current"], initial)
        self.assertEqual(change["mode"], "approval")
        self.assertIn("согласование", change["action"])
        self.assertEqual(len(self.inbox(active, "jebiga_project_manager")), 2)
        self.assertEqual(len(self.inbox(remote, writer)), 2)
        self.assertEqual(previous, [file.read_bytes() for file in files])
        (status,) = json.loads(active.run_cli(active.cli, "knowledge", "qualifications", active.first.name))
        self.assertEqual(status["admission"], "admitted")
        self.assertEqual(status["assigned"], initial)
        self.assertEqual(status["shared"], revised)
        self.assertTrue(status["recheck_for_new_edition"])
        self.assertIn(revised, active.staff("status"))
        self.assertEqual(json.loads(self.cli("knowledge", "status"))["platform"]["five_whys"]["version"], revised)
        self.assertFalse((active.project / ".jebiga/method-watch/decisions.json").exists())
        active.run_cli(active.cli, "method", active.first.name, "grant", "five_whys", "DISCOVERY")
        (active.first / "check.md").write_text("Материалы изменились.")
        (status,) = json.loads(active.run_cli(active.cli, "knowledge", "qualifications", active.first.name))
        self.assertEqual(status["admission"], "blocked")
        self.assertEqual(status["employee"], "analyst_a")
        self.assertEqual(status["shared"], revised)
        active.run_cli(active.cli, "knowledge", "unsubscribe")
        self.assertNotIn("exhibition", json.loads(self.cli("knowledge", "dispatch"))["projects"])

    def test_subscription_closed_busy_and_recovered(self):
        first = self.project("one")
        other = self.project(None, with_staff=False)
        other.run_cli(other.cli, "knowledge", "subscribe", self.case.project, "--name", "one", fail=True)
        self.cli("knowledge", "subscribe", self.case.project, "--name", "self", fail=True)
        self.assertTrue(json.loads(self.cli("knowledge", "status"))["projects"]["one"]["affected"])
        self.assertFalse(self.inbox(first))
        lock = first.first / "assignment.lock"
        lock.mkdir()
        error = json.loads(self.cli("knowledge", "dispatch"))["projects"]["one"]
        self.assertTrue(error["errors"])
        self.assertEqual(error["delivered"], 0)
        lock.rmdir()
        self.assertEqual(json.loads(self.cli("knowledge", "dispatch"))["projects"]["one"]["delivered"], 2)
        self.assertFalse(self.inbox(other, "jebiga_technical_writer"))
        monitor.watch(self.lib, self.folder, lambda _: page("Первая версия"))
        self.cli("knowledge", "dispatch")
        self.assertEqual(json.loads(self.inbox(first)[-1]["body"])["status"], "no_open_changes")
        monitor.watch(self.lib, self.folder, lambda _: page("Нужно второе наблюдение"))
        self.cli("knowledge", "dispatch")
        self.assertEqual(len(self.inbox(first)), 3)
        def offline(url):
            raise OSError("Нет доступа к источнику")

        monitor.watch(self.lib, self.folder, offline)
        self.cli("knowledge", "dispatch")
        self.cli("knowledge", "dispatch")
        self.assertEqual(len(self.inbox(first)), 4)
        change = json.loads(self.inbox(first)[-1]["body"])["changes"][0]
        self.assertEqual({s["status"] for s in change["sources"]}, {"unavailable"})
        self.assertEqual(change["available"], change["current"])
        marker = first.project / ".jebiga/method-watch/subscription.json"
        marker.write_text("{}")
        monitor.watch(self.lib, self.folder, lambda _: page("Первая версия"))
        self.assertTrue(json.loads(self.cli("knowledge", "dispatch"))["projects"]["one"]["errors"])
        self.assertEqual(len(self.inbox(first)), 4)
