"""Проверки пакетов на подходящих и неподходящих условиях без доступа к сети."""

import copy
from pathlib import Path
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "tools"))
import check_methods
from check_methods import governance, practice, techniques


class PackageTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.library = check_methods.packages()

    def test_published_guide_and_templates(self):
        self.assertEqual(check_methods.GUIDE.read_text(encoding="utf-8"), check_methods.render(self.library))
        self.assertGreaterEqual(len(self.library), 50)
        for name, row in self.library.items():
            with self.subTest(method=name):
                data = row["practice"]
                self.assertGreaterEqual(len(data["references"]), 2)
                self.assertGreaterEqual(len(data["steps"]), 3)
                self.assertNotEqual(data["example"], data["counterexample"])
                self.assertEqual([step["id"] for step in data["steps"]],
                                 [step["id"] for step in practice.template(row)["steps"]])
                broken = copy.deepcopy(row)
                broken["practice"]["steps"][-1] = data["steps"][0]
                with self.assertRaises(ValueError):
                    practice.validate(broken)
                profile = {"required": {}}
                practice.bind(profile, [row])
                self.assertIn(data["skill"], profile["required"])
                self.assertIn(row["trial"], profile["reasons"][data["skill"]])
                self.assertNotEqual(profile["conditions"][data["skill"]], practice.digest(broken))

    def test_each_required_condition_and_each_exclusion(self):
        for name, row in self.library.items():
            if "when" not in row:
                continue
            def options(facts):
                return governance.assess({name: row}, {"topic": {"facts": facts}})["topic"]["options"]

            def fact(status):
                return dict(status=status, source="evidence.md", quote="Наблюдение за сменой")

            with self.subTest(method=name):
                good = {key: fact("confirmed") for key in row["when"]}
                if row.get("domain") == "staffing":
                    good.update({key: fact("absent") for key in row["exclude"]})
                    for key in row["exclude"]:
                        self.assertNotIn(name, options({k: v for k, v in good.items() if k != key}))
                self.assertIn(name, options(good))
                for key in row["when"]:
                    for state in ["absent", "unknown", "conflict"]:
                        self.assertNotIn(name, options({**good, key: fact(state)}))
                    self.assertNotIn(name, options({**good, key: "Данных нет"}))
                    decision = dict(object="заказ", version="v1", source="approval.md", quote="Согласую заказ v1")
                    self.assertNotIn(name, options({**good, key: decision}))
                for key in row["exclude"]:
                    self.assertIn(name, options({**good, key: fact("absent")}))
                    for state in ["confirmed", "unknown", "conflict"]:
                        self.assertNotIn(name, options({**good, key: fact(state)}))

    def test_signal_alone_does_not_authorize_an_interview(self):
        for name, item in techniques.catalog().items():
            with self.subTest(method=name):
                review = dict(signal=item["signal"], focus="result", checked=item["trial"], gap=item["use"],
                              authority="intent", neutral=True, plain=True, applicable=True, blocked=False,
                              applicability=item["practice"]["inputs"], step=item["practice"]["steps"][0]["id"],
                              alternatives=[dict(answer="Да", effect="Оставить"), dict(answer="Нет", effect="Исключить")])

                def check(**changes):
                    return techniques.check({"nodes": {}}, {"question": item["example"]},
                                            dict(review, **changes), {name: item})

                self.assertEqual(check()["technique"], name)
                for invalid in [dict(blocked=True), dict(applicable=False), dict(blocked=None),
                                dict(applicability=" "), dict(step="missing")]:
                    with self.assertRaises(ValueError):
                        check(**invalid)

    def test_source_monitor_preserves_original_when_changed_or_unavailable(self):
        def unavailable(url):
            raise OSError("Нет связи")

        with tempfile.TemporaryDirectory() as tmp:
            def snapshot(fetch):
                report = check_methods.watch(self.library, Path(tmp), fetch)
                return {item["status"] for item in report.values()}
            self.assertEqual(snapshot(lambda url: "initial"), {"first"})
            self.assertEqual(snapshot(lambda url: "new"), {"changed"})
            self.assertEqual(snapshot(unavailable), {"unavailable"})
            self.assertEqual(snapshot(lambda url: "initial"), {"same"})
