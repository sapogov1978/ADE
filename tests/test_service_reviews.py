"""Проверки служб через установленные пакеты без сетевых запросов."""

import json
import unittest

import test_releases

HR = "jebiga_staffing"
PM = "jebiga_project_manager"


class ServiceReviewTests(unittest.TestCase):
    def setUp(self):
        self.c = c = test_releases.TestReleases()
        self.addCleanup(c.doCleanups)
        c.setUp()
        c.staffed_project("pilot", "Подготовить решения", parts=("procurement", "support"))
        self.folder = c.first
        self.n = c.first.name

    def run_cli(self, cmd, *args, fail=False):
        return self.c.run_cli(self.c.cli, cmd, self.n, *args, fail=fail)

    def file(self, name, obj):
        path = self.folder / name
        path.write_text(obj if isinstance(obj, str) else json.dumps(obj, ensure_ascii=False))
        return path

    def test_services_select_by_capability(self):
        methods = self.folder / "team/methods"
        self.c.staff("policy", "recruitment", "automatic", "--decision", "Учебный подбор")
        cases = [("procurement/selection", "SOURCE", "buyer"), ("support/response", "REPLY", "support")]
        for filename, work, role in cases:
            self.run_cli("qualify", "define", methods / (filename + ".toml"),
                         "--catalog", methods / "qualification/competencies.toml")
            report = json.loads(self.c.staff("match", work, "--issuer", HR))
            self.assertEqual(report["action"], "blocked")
            self.assertEqual(report["works"][work]["roles"], ["jebiga_" + role])
            self.c.employee(role, "jebiga_" + role)
        match = json.loads(self.c.staff("match", "SOURCE", "REPLY", "--issuer", HR))
        self.assertEqual(match["selected"], {"SOURCE": "buyer", "REPLY": "support"})
        self.assertEqual(match["action"], "candidate")
        self.run_cli("brief", "--work", "SOURCE", fail=True)

    def test_recommendation_is_not_an_admission(self):
        self.c.staff("policy", "recruitment", "automatic", "--decision", "Учебный подбор")
        self.c.propose("recruitment", "jebiga_qa", "--employee", "observer")
        self.c.employee("lead", PM)
        self.c.propose("recruitment", PM, "--employee", "lead")
        self.file("result.txt", "В отчёте нет повторов.")
        self.file("lead.txt", "Обнаружены повторы.")
        self.file("hr.txt", "Для сравнения нужен второй пример.")
        call = dict(work="TEST", call="A", agent="observer", outcome="delivered", reason="Проверка",
                    proof="result.txt", tokens=500, milliseconds=None)
        self.run_cli("manage", "record", self.file("event.json", call), "--base", "0")
        proposal = dict(work="TEST", agent="observer", manager="lead", calls=["A"], axis="quality",
                        proposal="retain", proof="lead.txt", quote="Обнаружены повторы.")
        def recommend(data, fail=False):
            return self.run_cli("manage", "recommend", self.file("proposal.json", data), "--base", "0", fail=fail)
        for change in (dict(manager="fake"), dict(manager="observer"), dict(axis="cost"), dict(calls=[]),
                       dict(proof="result.txt", quote="В отчёте нет повторов."), dict(quote="Вывод неверен.")):
            recommend(dict(proposal, **change), fail=True)
        entry = json.loads(recommend(proposal))["event"]
        def impact():
            return json.loads(self.run_cli("manage", "impact"))
        self.assertEqual(impact()["reviews"][0]["status"], "pending")
        review = dict(recommendation=entry["digest"], decision="insufficient", proof="hr.txt",
                      quote="Для сравнения нужен второй пример.")
        def evaluate(data, issuer=HR, version="1", fail=False):
            return self.c.staff("evaluate", self.file("opinion.json", data), "--issuer", issuer, "--base", version,
                                fail=fail)
        evaluate(review, issuer=PM, fail=True)
        evaluate(review, version="0", fail=True)
        evaluate(dict(review, recommendation="other"), fail=True)
        evaluate(dict(review, proof="lead.txt", quote=proposal["quote"]), fail=True)
        evaluate(review)
        evaluate(review, version="2", fail=True)
        report = json.loads(self.c.staff("effectiveness", "--issuer", HR, "--project"))
        self.assertEqual(report["reviews"], impact()["reviews"])
        self.assertEqual(report["reviews"][0]["status"], "insufficient")
        self.assertFalse(report["observations"])
        self.file("hr.txt", "Новая редакция")
        self.assertEqual(impact()["reviews"][0]["status"], "stale")
        self.file("hr.txt", review["quote"])
        self.assertEqual(impact()["reviews"][0]["status"], "insufficient")
        self.run_cli("manage", "record", self.file("event.json", dict(call, call="B")), "--base", "1")
        self.assertEqual(impact()["reviews"][0]["status"], "stale")
        self.assertEqual(impact()["agents"]["observer"]["tokens"], 1000)
        self.assertEqual(impact()["reviews"][0]["stats"]["tokens"], 500)
        self.run_cli("brief", "--work", "TEST", fail=True)
