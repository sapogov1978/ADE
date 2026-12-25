"""Изолированный подбор. Вместо моделей работают локальные программы с известными ответами."""

from pathlib import Path
from unittest.mock import patch
import json
import sys
import unittest

import test_releases

ROOT = Path(__file__).resolve().parents[1]
S = ROOT / ".agents/skills/jebiga/scripts"
with patch.object(sys, "path", [str(S), *sys.path]):
    from policy import comparison, metering, workplan

EXAMPLE = ROOT / 'examples/model-selection'
HR = 'jebiga_staffing'
PM = 'jebiga_project_manager'
WORK = ('PREPARE', 'VERIFY')

STUB = """
import json, sys
request = json.load(sys.stdin)
model = request["model"]
reply = dict(api=1, model=model, reasoning=request.get("reasoning"))
if request["action"] == "describe":
    reply.update(adapter=PROVIDER, version="1.0.0", engine="fixture", delivery="local", available=True, tools=[])
else:
    assert "expected" not in request["context"]
    assert request["reasoning"] in ("high","low")
    actual = request["context"].splitlines()[-1]
    valid = actual == "repeat" or request["reasoning"] == "high"
    result = {"repeat":actual=="repeat"} if valid else {"repeat":True}
    reply.update(id=request["id"],result=json.dumps(result),usage=dict(input_tokens=100,cached_input_tokens=50,
        output_tokens=40,reasoning_output_tokens=10))
print(json.dumps(reply))
"""


class TestPricing(unittest.TestCase):
    def test_predecessors_and_stale_result(self):
        from types import SimpleNamespace
        jobs = {"SOURCE": {"after": []}, "CHECK": {"after": ["SOURCE"]},
                "FINISH": {"after": ["CHECK"]}, "OTHER": {"after": []}}
        plan = dict(id=1, kind="plan", order=list(jobs), versions=dict.fromkeys(jobs, "v"), plan=dict(jobs=jobs))
        self.assertEqual(workplan.predecessors(plan, "FINISH"), {"SOURCE", "CHECK"})
        config = dict(model="data")
        details = dict(config=metering.digest(config), role="verifier", tariff=2,
                       expires="2099-01-01", fingerprint="current", runs=[])
        choice = dict(id=3, kind="selection", plan_id=1, selected={"FINISH": "a"},
                      works={"FINISH": dict(candidates={"a": dict(comparison=details)})})
        tariff = dict(id=2, kind="price", config=details["config"],
                      tariff={"from": "2020-01-01", "until": "2099-01-01"})
        statuses = [dict(work="SOURCE", status="blocked"), dict(work="CHECK", status="finished")]
        state = SimpleNamespace(work="FINISH", task=None, profiles={k: dict(digest="v") for k in jobs},
                                directory=SimpleNamespace(check=lambda who: dict(runtime=config, role="verifier")),
                                status=lambda: statuses, select=lambda name: None)
        with (patch.object(metering, "history", return_value=[plan, tariff, choice]),
              patch.object(comparison, "fingerprint", return_value="current")):
            with self.assertRaisesRegex(ValueError, "SOURCE"):
                workplan.gate(state, "a", execution=True)
            statuses[0]["status"] = "finished"
            self.assertEqual(workplan.gate(state, "a", execution=True), jobs["FINISH"])

    def test_billing_buckets_are_disjoint(self):
        expected = dict(input=80, cached=20, write=0, output=25, reasoning=5)
        self.assertEqual(metering.normalize(dict(input_tokens=100, cached_input_tokens=20,
            output_tokens=30, reasoning_output_tokens=5)), expected)
        self.assertEqual(metering.normalize(dict(input_tokens=100, cached_input_tokens=20,
            output_tokens=25, thinking_tokens=5)), expected)
        self.assertEqual(metering.normalize(dict(input_tokens=80, cache_read_input_tokens=20,
            cache_write_input_tokens=7, output_tokens=30)), dict(expected, output=30, reasoning=0, write=7))
        rates = dict(input="1", cached="0.1", write="0", output="3", reasoning="4")
        self.assertEqual(metering.display(metering.charge(expected, dict(per_million=rates, per_call="0"))),
                         "0.000177")
        for use in ({}, dict(input_tokens=0, output_tokens=1, cached_input_tokens=3),
                    dict(input_tokens=1, output_tokens=0, thinking_tokens=1, reasoning_output_tokens=1)):
            with self.assertRaises(ValueError):
                metering.normalize(use)


class TestSelection(unittest.TestCase):
    def setUp(self):
        self.case = c = test_releases.TestReleases()
        self.addCleanup(c.doCleanups)
        c.setUp()
        c.staffed_project("contracts", "Проверить повтор после сбоя", parts=("recruiting",))
        self.t = c.first.name
        self.samples = dict(instructions="Верните JSON.", repeats=1, valid_days=7, cases=[
            dict(id="one", input="repeat", expected={"repeat": True}, critical=True),
            dict(id="two", input="other", expected={"repeat": False}, critical=False)])
        self.plan = dict(goal="Проверить контракт заказа", currency="USD", ceiling="1", priority="cost", jobs={
            w: dict(after=[], acceptance="Проверить повторы", calls=2, min_score=100, risk="critical",
                    min_providers=2, distinct_provider=True) for w in WORK})
        for w in WORK:
            self.cli('qualify', self.t, 'define', EXAMPLE / (w.lower() + '.toml'), '--catalog',
                     c.first / 'team/methods/qualification/competencies.toml')
        c.staff("policy", "recruitment", "automatic", "--decision", "Только локальные программы")
        self.config('alpha', 'provider_a', 'high')
        self.config('beta', 'provider_b', 'high')

    def cli(self, *args, **kwargs):
        return self.case.run_cli(self.case.cli, *args, **kwargs)

    def config(self, name, adapter, reasoning):
        source = self.case.home / (adapter + '.py')
        source.write_text(STUB.replace('PROVIDER', repr(adapter)))
        self.cli('runtime','add',name,'--adapter',source,'--model',adapter+'-one','--reasoning',reasoning)

    def staff(self, *args, issuer=HR, fail=False):
        raw = self.case.staff(*args, '--issuer', issuer, fail=fail)
        return raw if fail else json.loads(raw)

    def file(self, data):
        path = self.case.home / 'data.json'
        path.write_text(json.dumps(data))
        return path

    def set_plan(self, **update):
        return self.staff('plan', self.file(dict(self.plan, **update)), issuer=PM)

    def tariff(self, name, value):
        prices = {key:value for key in metering.UNITS}
        return self.staff("price",self.file({"runtime":name,"currency":"USD","source":"Локальная проверка",
            "from":"2020-01-01","until":"2099-01-01","per_call":"0","per_million":prices}))

    def match(self, *args, **kwargs):
        return self.staff('match', *WORK, *args, **kwargs)

    def setup_comparison(self):
        self.set_plan()
        for work in WORK:
            self.staff('suite', work, self.file(self.samples))
        self.tariff('alpha', '2')
        self.tariff('beta', '1')

    def compare_all(self):
        first = self.match()
        for w in WORK:
            for agent, option in first['works'][w]['excluded'].items():
                if option.get('comparison',{}).get('next') == 'benchmark':
                    args = ('benchmark',w,agent)
                    pending = self.staff(*args)
                    self.assertEqual(pending["calls"], 2)
                    self.staff(*args, '--apply', pending['revision'])

    def test_plan_and_comparisons_before_enrolment(self):
        self.assertEqual(self.match()['action'], 'blocked')
        self.setup_comparison()
        first = self.match()
        self.assertFalse(first['selected'])
        self.assertFalse(first['development'])
        for provider in ("grok", "deepseek"):
            offer = first["proposals"][provider]
            self.assertEqual(offer["jobs"]["PREPARE"]["roles"], ["jebiga_backend"])
            self.assertFalse(offer["access_verified"])
        preview = self.staff("benchmark", WORK[0])
        self.assertEqual(len(preview["pending"]), 2)
        self.assertEqual(preview["calls"], 4)
        self.assertEqual(self.staff('economy')['count'],0)
        self.compare_all()
        choice=self.match()
        self.assertEqual(choice["action"],"candidate",str(choice["reasons"]))
        self.assertEqual(len(set(choice['selected'].values())),2)
        self.assertEqual(choice['forecast']['upper'],'0.00084')
        for profile in choice["profiles"].values():
            self.assertEqual(sum(row["passed"] for row in profile["organization_evidence"]), 4)
        self.assertEqual(len(choice['register_profiles']),2)
        self.assertEqual(len(json.loads(self.cli('employee','list'))),1)
        self.match('--apply',choice['revision'])
        self.assertEqual(len(json.loads(self.cli('employee','list'))),3)
        recruit=self.match()
        self.assertEqual(recruit['action'],'recruitment')
        self.match('--apply',recruit['revision'])
        self.assertEqual(self.match()['action'],'trial')
        explanation = self.staff("explain")
        self.assertEqual(len(explanation["team"]), 2)
        self.assertFalse(explanation["changed_plan"])
        self.assertEqual(choice["forecast"]["expected_tokens"], 560)
        why = explanation["approved"]
        self.assertEqual(why['selected'],choice['selected'])
        economy=self.staff('economy')
        self.assertEqual(economy['count'],8)
        self.assertEqual(economy['known_tokens'],8*140)
        self.assertEqual(economy['unbilled'],8)
        self.assertEqual(economy['totals']['USD']['estimate'],'0.00168')
        bill=dict(run=economy['runs'][0]['run'],source="Документ стенда",currency='USD',amount='0.004')
        self.staff('settle',self.file(bill),issuer=PM)
        self.staff('settle',self.file(bill),issuer=PM,fail=True)
        self.assertEqual(self.staff('economy')['totals']['USD']['billed'],'0.004')
        knowledge = json.loads(self.cli("runtime", "knowledge", "--role", "jebiga_backend"))
        org = knowledge["organization"]
        self.assertTrue(org["complete"])
        self.assertEqual(sum(r["count"] for r in org["groups"]), 8)
        self.assertEqual(sum(r["known_tokens"] for r in org["groups"]), 1120)
        self.assertEqual([r["totals"]["USD"]["billed"] for r in org["groups"]
                          if "billed" in r["totals"]["USD"]], ["0.004"])
        self.assertNotIn("Документ стенда", json.dumps(org, ensure_ascii=False))
        self.set_plan(ceiling='0.0001')
        self.assertEqual(self.match()['action'],'blocked')
        self.assertEqual(self.staff('economy')['count'],8)
        self.plan["jobs"]["VERIFY"]["acceptance"] = "Проверить также пропущенные записи"
        self.set_plan()
        self.assertEqual(self.staff("benchmark", "PREPARE")["calls"], 0)
        self.assertGreater(self.staff("benchmark", "VERIFY")["calls"], 0)
        self.assertTrue(self.staff("explain")["changed_plan"])

    def test_two_efforts_cost_and_critical_gate(self):
        self.config('small','provider_a','low')
        self.setup_comparison()
        self.tariff('small','0.1')
        for job in self.plan['jobs'].values():
            job.update(risk='normal', min_score=50)
        self.set_plan()
        self.compare_all()
        report=self.match()
        def chosen(report):
            return {report['works'][w]['candidates'][k]['comparison']['runtime']
                    for w,k in report['selected'].items()}
        self.assertEqual(chosen(report),{'small','beta'})
        self.assertEqual(report['forecast']['expected'],'0.000308')
        self.set_plan(priority='quality')
        self.assertEqual(chosen(self.match()),{'alpha','beta'})
        self.staff('match',*WORK,'--apply',report['revision'],fail=True)
        self.samples['cases'][1]['critical']=True
        for w in WORK:
            self.staff('suite',w,self.file(self.samples))
        self.assertFalse(self.match()['selected'])
        self.compare_all()
        self.set_plan(priority='cost')
        current=self.match()
        self.assertEqual(chosen(current),{'alpha','beta'})
        for w in WORK:
            bad=[r['comparison'] for r in current['works'][w]['excluded'].values()
                 if r.get('comparison',{}).get('runtime')=='small']
            self.assertEqual(bad[0]['critical_errors'],['two'])

    def test_missing_prices_permissions_and_changed_evidence(self):
        self.staff('plan',self.file(self.plan),fail=True)
        self.plan['jobs']['PREPARE']['after']=['VERIFY']
        self.staff('plan',self.file(self.plan),issuer=PM,fail=True)
        self.plan['jobs']['PREPARE']['after']=[]
        self.set_plan()
        for w in WORK:
            self.staff('suite',w,self.file(self.samples),issuer=PM,fail=True)
            self.staff('suite',w,self.file(self.samples))
        self.assertEqual(self.match()['action'],'blocked')
        self.tariff('alpha','0')
        self.compare_all()
        self.assertEqual(self.match()['action'],'blocked')
        self.tariff('beta','1')
        self.compare_all()
        choice=self.match()
        self.assertEqual(choice['action'],'candidate')
        self.tariff('alpha','11')
        self.match('--apply',choice['revision'],fail=True)
        self.assertNotEqual(choice['forecast'],self.match()['forecast'])
        record=next((self.case.first/'runs').glob('*.json'))
        changed=json.loads(record.read_text())
        changed['usage']['input_tokens']+=1
        record.write_text(json.dumps(changed))
        self.assertIn('квитанция',self.match(fail=True))

    def test_actual_runtime_is_bound_to_selection(self):
        self.setup_comparison()
        self.compare_all()
        for _ in range(2):
            choice=self.match()
            self.match('--apply',choice['revision'])
        who=choice['selected']['PREPARE']
        self.case.issue('PREPARE',who,'repeat')
        def invoke(*args, fail=False):
            return self.cli('run',self.t,'--work','PREPARE',*args,stdin='repeat',fail=fail)
        trial=json.loads(invoke('--trial',who))
        self.assertEqual(trial['runtime']['reasoning'],'high')
        (self.case.first/'answer.md').write_text(trial['result'])
        self.cli('qualify',self.t,'record','PREPARE',who,'api_contract','2','pass','--proof','answer.md',
                 '--run-id',trial['id'],'--reviewer',HR,'--observed','Локальный случай совпал')
        self.cli('qualify',self.t,'admit','PREPARE',who,'--reason','Контрольная проверка на стенде')
        expected=choice['works']['PREPARE']['candidates'][who]['comparison']['runtime']
        self.assertEqual(json.loads(invoke())['runtime']['name'],expected)
        invoke('--runtime', 'beta' if expected=='alpha' else 'alpha', fail=True)
        self.assertEqual(self.match()["selected"], choice["selected"])
        report = self.staff("economy")
        self.assertEqual({r["purpose"] for r in report["breakdown"]}, {"benchmark", "trial", "work"})
        self.assertEqual(report["last_forecast"]["jobs"]["PREPARE"]["runtime"], expected)
        self.tariff(expected, '8')
        self.assertIn('staff match',invoke(fail=True))

    def test_plan_dependencies_and_permissions(self):
        self.staff("plan", self.file(self.plan), fail=True)
        self.plan["jobs"]["VERIFY"]["after"] = ["PREPARE"]
        self.staff("plan", self.file(self.plan), issuer=PM, fail=True)
        self.plan["jobs"]["VERIFY"]["after"] = ["UNKNOWN"]
        self.staff("plan", self.file(self.plan), issuer=PM, fail=True)
        self.plan["jobs"]["VERIFY"]["after"] = ["VERIFY"]
        self.assertIn("Цикл", self.staff("plan", self.file(self.plan), issuer=PM, fail=True))
        self.assertIsNone(self.staff("explain")["approved"])

    def test_no_model_for_required_role(self):
        self.setup_comparison()
        self.case.staff("policy", "recruitment", "fixed", "--decision", "Найм закрыт")
        self.assertEqual(self.staff("benchmark", "PREPARE")["pending"], [])
        self.assertFalse(self.match()["selected"])
        self.assertFalse(self.match()["proposals"])
        self.assertEqual(self.staff("economy")["count"], 0)
