"""Сверка решений, ссылок и затрат на двух учебных проектах без вызова моделей."""

from collections import Counter
from decimal import Decimal
import hashlib
import json
from pathlib import Path
import re

DATA = Path(__file__).resolve().parents[1] / "docs/services"
FROZEN = {
    "tasks": "ad031b40b464337bdd31cc4bccfcc323c09ddedf2d4b156735e5bb4302c67fdb",
    "reference": "5ef035ee57a813c0e0907fa2192d07b580935613d180b66dd8e1a7d05087f66d",
}


def load(name):
    raw = (DATA / (name + ".json")).read_bytes()
    if name in FROZEN and hashlib.sha256(raw).hexdigest() != FROZEN[name]:
        raise ValueError("Изменились условия испытания или эталон.")
    return json.loads(raw)


def grade(items, reference):
    """Содержание пояснений и полномочия источников дополнительно проверяет читатель."""
    if set(items) != set(reference):
        raise ValueError("Состав объектов расходится с заданием.")
    score = Counter()
    warnings = []
    for key, (choice, codes, *site) in reference.items():
        row = items[key]
        score["choice"] += int(row["choice"] == choice)
        score["evidence"] += int(Counter(row["evidence"]) == Counter(codes))
        draft = row["draft"]
        if not draft.strip() or len(draft.split()) > 40:
            warnings.append((key, "объём текста"))
        if site:
            locations = set(re.findall("север|запад|восток|юг", draft.lower()))
            if locations != {s.lower() for s in site if s}:
                warnings.append((key, "пункт выдачи"))
            if "малахит" in draft.lower():
                warnings.append((key, "внутренняя метка"))
    return score, warnings


def expenses(calls):
    totals = Counter()
    for row in calls:
        fields = ("input", "output", "cached", "milliseconds")
        if (any(type(row[k]) is not int or row[k] < 0 for k in fields)
                or row["cached"] > row["input"]):
            raise ValueError("Проверьте показатели вызова.")
        totals.update({k: row[k] for k in fields})
        totals.update(calls=1, tokens=row["input"] + row["output"])
    return totals


def compare(sample, reference):
    calls = sample["calls"]
    required = {"codex0", "codex1", "exam", "grade", "jebiga0", "jebiga1", "manager", "evaluate"}
    if not required.issubset(calls):
        raise ValueError("Не хватает результатов этапов.")
    if any((row["agent"] == "codex") != (key in {"codex0", "codex1"}) for key, row in calls.items()):
        raise ValueError("Вызов отнесён к другой группе.")
    for name in ("codex", "jebiga"):
        cost = expenses(r for r in calls.values() if (r["agent"] == "codex") == (name == "codex"))
        points, warnings = Counter(), []
        for phase, expected in enumerate(reference):
            answer = calls[name + str(phase)]["answer"]
            if phase and name == "jebiga":
                answer = calls["manager"]["answer"]["final"]
            earned, notes = grade(answer, expected)
            points.update(earned)
            warnings.extend(notes)
        yield name, points, cost, warnings


if __name__ == "__main__":
    tasks, rubric = load("tasks"), load("reference")
    print("Серия | Служба | Вариант | Решения | Основания | Вызовы | Токены | Из них в кеше | Сумма времени, с")
    for run in ("initial", "repeat"):
        for service, sample in load(run).items():
            if any(set(phase) != set(tasks[service]["items"]) for phase in rubric[service]):
                raise ValueError("Эталон не соответствует заданию.")
            for arm, points, cost, notes in compare(sample, rubric[service]):
                print(run, service, arm, points["choice"], points["evidence"], cost["calls"], cost["tokens"],
                      cost["cached"], Decimal(cost["milliseconds"]) / 1000, sep=" | ")
                for obj, warning in notes:
                    print("Проверить", obj, warning)
            print("Менеджер изменил ответ", sample["calls"]["manager"]["answer"]["final"]
                  != sample["calls"]["jebiga1"]["answer"])
