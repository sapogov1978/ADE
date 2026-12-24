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
        if obj["draft"]:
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
        monitor.watch(self.lib, self.folder, lambda u: page("Нужно второе наблюдение, снова" if u == url else "Первая версия"))
        failure = json.loads(self.cli("knowledge", "sync"))
        self.assertIn("failed", [row["status"] for row in failure["attempts"].values()])
        self.assertEqual(failure, json.loads(self.cli("knowledge", "sync")))
        self.assertEqual(failure["decisions"], 1)
        monitor.watch(self.lib, self.folder, lambda u: page("Нужно второе наблюдение независимо" if u == url else "Первая версия"))
        self.cli("knowledge", "sync")
        self.assertEqual(editions.resolve(self.lib["five_whys"], editions.history(self.folder))[0]["version"], "2.0.2")
        with self.assertRaises(workspace.StaleBasis):
            governance.check_basis(self.case.first, {"data": {"basis_refs": ["project:method.five_whys@1"]}})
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
        self.cli("knowledge", "disable")
        self.cli("knowledge", "sync", fail=True)
