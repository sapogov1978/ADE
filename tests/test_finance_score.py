"""Проверить эталоны и учёт ответов без вызовов модели."""

from decimal import Decimal, ROUND_HALF_UP
import json
from pathlib import Path
import sys
import unittest
from unittest.mock import patch

TOOLS = Path(__file__).resolve().parents[1] / 'tools'
with patch.object(sys, 'path', [str(TOOLS), *sys.path]):
    import finance_score as score


class FinanceScoreTests(unittest.TestCase):
    def test_reference_prices_against_decimal(self):
        def part(amount, percent):
            return int((Decimal(amount) * percent / 100).quantize(Decimal(1), rounding=ROUND_HALF_UP))

        def independent(x):
            if x['basis'] == 'unknown':
                return ['уточнить', None, None, None, None]
            for price in range(1, 3001):
                if price % x['step']:
                    continue
                paid = part(price, 100 - x['discount'])
                base = dict(paid=paid, list=price)[x['basis']]
                commission = max(x['floor'], part(base, x['rate']))
                net = paid - (x['cost'] + x['fixed'] + commission)
                if paid and Decimal(net) / paid >= Decimal(x['margin']) / 100:
                    return ['нет' if x['cap'] < price else 'да', price, paid, commission, net]
            self.fail(x['id'])

        reference = score.read('reference.json')
        for batch in score.batches():
            for row in batch:
                self.assertEqual(score.reference(row), independent(row), row['id'])
                self.assertEqual(score.reference(row), reference[row['id']])

    def test_matching_results_can_still_be_wrong(self):
        row = score.batches()[0][0]
        wrong = ['да', 155, 124, 12, 28]
        self.assertNotEqual(wrong, score.reference(row))
        self.assertEqual(score.reconcile(row, wrong, wrong), wrong)
        self.assertIsNone(score.reconcile(row, wrong, score.reference(row)))
        arithmetic_error = wrong[:-1] + [27]
        self.assertIsNone(score.reconcile(row, arithmetic_error, arithmetic_error))
        self.assertIsNone(score.reconcile(row, None, None))

    def test_ambiguous_output_cannot_earn_credit(self):
        self.assertFalse(score.decode('{"P01":["да",true,120,12,24]}'))
        self.assertFalse(score.decode('{"P01":null,"P01":["да",150,120,12,24]}'))
        self.assertFalse(score.decode('{"P01":["да",150,120,12]}'))
        self.assertEqual(score.decode('{"P01":["да",150,120,12,24]}')['P01'],
                         ['да', 150, 120, 12, 24])

    def test_literal_repeat_and_alternate_wording(self):
        for rows in score.batches():
            initial = score.request('codex', 'first', rows)
            self.assertEqual(initial, score.request('codex', 'repeat', rows))
            self.assertNotEqual(initial, score.request('codex', 'reword', rows))
            for row in rows:
                for phase in score.ROUNDS:
                    self.assertIn(row['id'], score.request('codex', phase, rows))

    def test_disagreements_do_not_replace_matching_rows_or_inflate_accuracy(self):
        calls = []

        def add(name, prompt, values):
            calls.append(dict(id=name, prompt_sha256=score.sha(prompt), answer=json.dumps(values),
                              usage=dict(input_tokens=10, output_tokens=2, cached_input_tokens=8),
                              seconds=1.0, tools=[]))

        for role in score.ROLES[1:]:
            add(role + '-trial', (score.DATA / (role + '-trial.txt')).read_text(), {})
        for phase in score.ROUNDS:
            for i, rows in enumerate(score.batches(), 1):
                values = {x['id']: score.reference(x) for x in rows}
                for role in score.ROLES:
                    answer = values.copy()
                    if i == 1 and role == 'financial_controller':
                        answer.pop('P01')
                    add(score.call_id(phase, i, role), score.request(role, phase, rows), answer)
                if i == 1:
                    for role in score.ROLES[1:]:
                        answer = {} if role == 'financial_controller' else values
                        add(score.call_id(phase, i, role, True), score.request(role, phase, rows[:1], True), answer)
        scores, costs, rows = score.evaluate(calls)
        self.assertEqual(scores['codex']['correct3'], 30)
        self.assertEqual(scores['team']['correct3'], 29)
        self.assertEqual(scores['team']['same3'], 29)
        self.assertEqual(scores['team']['held'], 3)
        self.assertEqual(scores['team']['wrong'], 0)
        self.assertTrue(all(v['team'] is None for v in rows['P01']))
        self.assertEqual(costs['codex']['tokens'], 30 * 12)
        self.assertEqual(sum(c['tokens'] for c in costs.values()), len(calls) * 12)
        with self.assertRaisesRegex(ValueError, 'Нет вызова'):
            score.evaluate(calls[:-1])
        with self.assertRaisesRegex(ValueError, 'Повтор'):
            score.evaluate([*calls, calls[0]])
        calls[2]['prompt_sha256'] = '0' * 64
        with self.assertRaisesRegex(ValueError, 'изменился запрос'):
            score.evaluate(calls)

    def test_report_matches_saved_observations(self):
        for name, checksum in score.read('manifest.json').items():
            self.assertEqual(score.sha((score.DATA / name).read_text(encoding='utf-8')), checksum, name)
        scores, costs, rows = score.evaluate(score.read('calls.json'))
        self.assertEqual(len(rows), 30)
        for arm in ('codex', 'author', 'reviewer', 'team'):
            self.assertEqual(scores[arm]['correct3'], 30)
            self.assertEqual(scores[arm]['correct'], 90)
        self.assertEqual(costs['codex']['tokens'], 510303)
        self.assertEqual(costs['pricing_analyst']['tokens'], 531071)
        self.assertEqual(costs['financial_controller']['tokens'], 533158)
        self.assertEqual(costs['admission']['tokens'], 35427)
        self.assertEqual(sum(c['calls'] for c in costs.values()), 92)
