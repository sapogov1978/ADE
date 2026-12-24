"""Воспроизвести сравнение расчётов цен на сохранённых ответах без вызовов модели."""
import argparse
from collections import Counter
import hashlib
import json
from pathlib import Path
import sys
from math import isfinite

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / 'docs/finance-trial'
sys.path.insert(0, str(ROOT / '.agents/skills/jebiga/scripts'))
from policy.verification import calculations

ROLES = ('codex', 'pricing_analyst', 'financial_controller')
ROUNDS = ('first', 'repeat', 'reword')
BASIS = {'list': 'цена каталога', 'paid': 'округлённая оплата', 'unknown': 'не указана'}


def read(name):
    return json.loads((DATA / name).read_text(encoding='utf-8'))


def sha(text):
    return hashlib.sha256(text.encode()).hexdigest()


def reference(row):
    """Полный перебор цен с целочисленным округлением. Эталон не участвует в выдаче ответа."""
    if row['basis'] == 'unknown':
        return ['уточнить', None, None, None, None]
    step = row['step']
    for price in range(step, 100000, step):
        paid = (price * (100 - row['discount']) + 50) // 100
        base = price if row['basis'] == 'list' else paid
        fee = max(row['floor'], (base * row['rate'] + 50) // 100)
        net = paid - fee - row['fixed'] - row['cost']
        if paid > 0 and net * 100 >= paid * row['margin']:
            return ['да' if price <= row['cap'] else 'нет', price, paid, fee, net]
    raise ValueError(row['id'])


def batches():
    rows = read('orders.json')
    if [r['id'] for r in rows] != [f'P{i:02d}' for i in range(1, 31)]:
        raise ValueError('Нужны заказы P01–P30 в порядке номеров.')
    return [rows[i:i + 3] for i in range(0, len(rows), 3)]


def request(role, phase, rows, retry=False):
    text = (DATA / 'rules.txt').read_text(encoding='utf-8')
    if phase == 'reword':
        for x in reversed(rows):
            text += ('{id}. Лимит каталога {cap}. Шаг {step}. Нужна маржа от {margin} %. '
                     'Себестоимость {cost}. Отдельный сбор {fixed}. Скидка {discount} %. '
                     'Комиссия {rate} %, минимум {floor}. База комиссии — {base}.\n').format(
                         **x, base=BASIS[x['basis']])
    else:
        for x in rows:
            text += ('{id}. Себестоимость {cost}, скидка {discount} %, комиссия {rate} % '
                     '(база — {base}), минимум комиссии {floor}, сбор {fixed}, '
                     'маржа от {margin} %, шаг {step}, лимит каталога {cap}.\n').format(
                         **x, base=BASIS[x['basis']])
    if retry:
        text += 'При сверке есть расхождения. Заново рассчитайте только эти позиции по тарифу.\n'
    if role != 'codex':
        text = (DATA / (role + '.txt')).read_text(encoding='utf-8') + '\n' + text
    return text


def no_duplicate(pairs):
    obj = dict(pairs)
    if len(obj) != len(pairs):
        raise ValueError('Повтор ключа')
    return obj


def decode(answer):
    text = answer.strip()
    if text.startswith('```') and text.endswith('```'):
        text = text[3:-3].removeprefix('json').strip()
    try:
        obj = json.loads(text, object_pairs_hook=no_duplicate)
    except ValueError:
        return {}
    if not isinstance(obj, dict):
        return {}
    result = {}
    for key, value in obj.items():
        if not isinstance(value, list) or len(value) != 5:
            continue
        if value == ['уточнить', None, None, None, None] or (
                value[0] in ('да', 'нет') and all(type(n) is int for n in value[1:])):
            result[key] = value
    return result


def reconcile(row, author, reviewer):
    """Сверить ответы без доступа к эталону."""
    if author is None or author != reviewer:
        return None
    if author[0] != 'уточнить':
        _, _, paid, fee, net = author
        try:
            calculations([dict(name='NET', formula=f"{paid}-{fee}-{row['fixed']}-{row['cost']}",
                               value=str(net), unit='у. е.', basis=row['id'])])
        except ValueError:
            return None
    return author


def call_id(phase, batch, role, retry=False):
    return f'{phase}-{batch:02d}-{role}' + ('-retry' if retry else '')


def evaluate(records):
    calls = {c['id']: c for c in records}
    if len(records) != len(calls):
        raise ValueError('Повтор идентификатора вызова.')
    expected = {row['id']: reference(row) for batch in batches() for row in batch}
    if expected != read('reference.json'):
        raise ValueError('Контрольные ответы расходятся с расчётом.')
    rows = {key: [] for key in expected}
    costs = {}
    used = set()

    def take(name, prompt, group):
        call = calls.get(name)
        if not call or call['prompt_sha256'] != sha(prompt):
            raise ValueError('Нет вызова или изменился запрос ' + name)
        if name in used:
            raise ValueError('Повторный учёт ' + name)
        used.add(name)
        usage = call['usage']
        for key in ('input_tokens', 'output_tokens', 'cached_input_tokens'):
            if type(usage[key]) is not int or usage[key] < 0:
                raise ValueError('Ошибка счётчика ' + name)
        if (usage['cached_input_tokens'] > usage['input_tokens'] or
                type(call['seconds']) not in (float, int) or not isfinite(call['seconds']) or call['seconds'] < 0):
            raise ValueError('Ошибка учёта ' + name)
        cost = costs.setdefault(group, Counter())
        cost.update(calls=1, tokens=usage['input_tokens'] + usage['output_tokens'], seconds=call['seconds'],
                    cached=usage['cached_input_tokens'], output=usage['output_tokens'],
                    with_tools=int(bool(call['tools'])))
        return decode(call['answer'])

    for role in ROLES[1:]:
        text = (DATA / (role + '-trial.txt')).read_text(encoding='utf-8')
        take(role + '-trial', text, 'admission')
    for phase in ROUNDS:
        for i, batch in enumerate(batches(), 1):
            def get(role, cases, retry=False):
                return take(call_id(phase, i, role, retry), request(role, phase, cases, retry),
                            role + ('-retry' if retry else ''))

            original = [get(role, batch) for role in ROLES]
            disputed = []
            for x in batch:
                key = x['id']
                base, author, reviewer = (resp.get(key) for resp in original)
                agreed = reconcile(x, author, reviewer)
                rows[key].append(dict(codex=base, author=author, reviewer=reviewer, first_pair=agreed, team=agreed))
                if agreed is None:
                    disputed.append(x)
            if disputed:
                second = [get(role, disputed, True) for role in ROLES[1:]]
                for x in disputed:
                    key = x['id']
                    rows[key][-1]['team'] = reconcile(x, *(resp.get(key) for resp in second))
    if calls.keys() != used:
        raise ValueError('Лишние вызовы ' + str(calls.keys() - used))

    def score(arm):
        summary = Counter()
        for key, triplet in rows.items():
            a, b, c = [result[arm] for result in triplet]
            target = expected[key]
            summary['correct3'] += a == b == c == target
            summary['same_repeat'] += a is not None and a == b
            summary['same_reword'] += a is not None and a == c
            summary['same3'] += a is not None and a == b == c
            for phase, item in zip(ROUNDS, (a, b, c)):
                summary[phase] += item == target
                summary['correct'] += item == target
                summary['wrong'] += item is not None and item != target
                summary['held'] += item is None
                summary['decision'] += item is not None and item[0] == target[0]
        return summary

    scores = {arm: score(arm) for arm in next(iter(rows.values()))[0]}
    return scores, costs, rows


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--order', choices=[x['id'] for group in batches() for x in group],
                        metavar='P01…P30', help='Сопоставить три расчёта с эталоном')
    args = parser.parse_args()
    for name, checksum in read('manifest.json').items():
        if sha((DATA / name).read_text(encoding='utf-8')) != checksum:
            raise ValueError('Изменился файл ' + name)
    scores, costs, rows = evaluate(read('calls.json'))
    if args.order:
        batch = next(group for group in batches() if any(x['id'] == args.order for x in group))
        item = next(x for x in batch if x['id'] == args.order)
        print(request('codex', 'first', [item]))
        print('Далее указаны решение, цена, оплата, комиссия и остаток. Прочерк означает отсутствие ответа.')
        print('Эталон', *reference(item))
        for title, record in zip(('Исходная заявка', 'Дословный повтор', 'Другая формулировка'), rows[args.order]):
            print(title)
            for label, value in zip(('Codex', 'Автор', 'Контролёр', 'Первая сверка', 'Итог JEBIGA'), record.values()):
                print(' ', label, *(value or ['—']))
        return
    for arm, s in scores.items():
        print(arm, 'верно во всех трёх', s['correct3'], 'из 30, верно всего', s['correct'],
              'из 90, ошибок', s['wrong'], 'без ответа', s['held'],
              'совпало при повторе', s['same_repeat'], 'при переформулировке', s['same_reword'])
    for name, group in costs.items():
        print(name, 'вызовов', group['calls'], 'токенов', group['tokens'], 'секунд', round(group['seconds'], 1))
    team = sum((cost for name, cost in costs.items() if name != 'codex'), Counter())
    print('JEBIGA с допуском', team['calls'], 'вызовов, токенов', team['tokens'], 'секунд', round(team['seconds'], 1))
    for fail in read('timeouts.json'):
        print('Отдельно, без данных о токенах', fail['id'], 'тайм-аут, с', fail['limit_seconds'])


if __name__ == '__main__':
    main()
