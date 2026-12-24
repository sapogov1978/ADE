"""Сверить учебный журнал мастерской и пересчитать затраты по вызовам."""

from collections import Counter, defaultdict
from decimal import Decimal
import json
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / "docs/workshop"


def demand(sources):
    journal = next(value for name, value in sources.items() if name.startswith("Р1."))
    rows = journal.splitlines()[1:]
    latest = {}
    for row in rows:
        code, session, status = row.split(maxsplit=2)
        latest[code] = (session, status)
    paid = Counter(slot for slot, status in latest.values() if status == "оплачен")
    waiting = sum(status == "ожидание" for _, status in latest.values())
    return len(rows), len(latest), paid, waiting


def scenario(paid, capacity):
    # Условия К1 и С1. Изменяется только число мест на сеанс по Д1 и Д2.
    seats = sum(min(count, capacity) for count in paid.values())
    fixed = 7200 + 4500 + 1800
    margin = 1200 - 300
    profit = seats * margin - fixed
    return dict(seats=seats, fixed=fixed, margin=margin, break_even=-(-fixed // margin),
                target=-(-(fixed + 3000) // margin), profit=profit, gap=max(3000 - profit, 0),
                refunds=(sum(paid.values()) - seats) * 1200)


def summarize(rows):
    total = defaultdict(Counter)
    seen = set()
    for row in rows:
        key = row["branch"], row["call"]
        fields = ("input", "output", "cached", "milliseconds")
        if (key in seen or any(type(row[k]) is not int or row[k] < 0 for k in fields)
                or row["cached"] > row["input"]):
            raise ValueError(f"Проверьте показатели вызова {key}.")
        seen.add(key)
        groups = [row["branch"]]
        if row["branch"] == "jebiga":
            groups.append("agent/" + row["agent"])
            if row["work"] in ("TEST", "PICK"):
                groups.append("staffing")
        for group in groups:
            total[group].update({k: row[k] for k in fields})
            total[group].update(calls=1, tokens=row["input"] + row["output"])
    return dict(total)


if __name__ == "__main__":
    case = json.loads((DATA / "case.json").read_text(encoding="utf-8"))
    events, codes, paid, waiting = demand(case["sources"])
    print("События, участники, оплаты по сеансам и ожидание", events, codes, dict(paid), waiting)
    for title, seats in (("Д1", 8), ("Д2", 6)):
        print(title, scenario(paid, seats))
    print("Группа | Вызовы | Токены | Из них в кеше | Сумма времени, с")
    for name, row in summarize(json.loads((DATA / "observations.json").read_text(encoding="utf-8"))).items():
        print(name, row["calls"], row["tokens"], row["cached"], Decimal(row["milliseconds"]) / 1000, sep=" | ")
