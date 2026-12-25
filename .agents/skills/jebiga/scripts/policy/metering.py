"""Тарифы конкретных профилей, счётчики вызовов и сверка со счётом поставщика."""

from collections import Counter
from datetime import date
from fractions import Fraction
import json
import re

import runtime
from teams import checked
from .budget import amount, display
from .qualification import digest, text

CURRENCY = re.compile("[A-Z]{3}")
UNITS = ("input", "cached", "write", "output", "reasoning")


def unique(pairs):
    if len(dict(pairs)) != len(pairs):
        raise ValueError("Повтор поля JSON.")
    return dict(pairs)


def load(path):
    data = json.loads(checked(path).read_text(encoding="utf-8"), object_pairs_hook=unique)
    if not isinstance(data, dict):
        raise ValueError("Нужен объект JSON.")
    return data


def fields(data, required, optional=()):
    if not isinstance(data, dict) or not set(required) <= data.keys() or data.keys() - set(required) - set(optional):
        raise ValueError("Проверьте поля документа. Обязательные поля — " + ", ".join(required))


def history(task):
    path = checked(task / "staff-history.json")
    rows = load(path)["events"] if path.exists() else []
    previous = None
    for i, row in enumerate(rows, 1):
        if (row["id"] != i or row["previous"] != previous or row["task"] != task.name
                or row["digest"] != digest({k: v for k, v in row.items() if k != "digest"})):
            raise ValueError("Повреждён журнал кадровых решений.")
        previous = row["digest"]
    return rows


def record(task, kind, issuer, **data):
    rows = history(task)
    row = dict(id=len(rows) + 1, task=task.name, kind=kind, issuer=issuer, at=runtime.now(),
               previous=rows[-1]["digest"] if rows else None, **data)
    row["digest"] = digest(row)
    runtime.save(task / "staff-history.json", {"events": rows + [row]})
    return row


def normalize(usage):
    """Вход без кеша, чтение, запись, видимый выход и рассуждение не пересекаются."""
    if not isinstance(usage, dict) or not {"input_tokens", "output_tokens"} <= usage.keys():
        raise ValueError("Нет полных счётчиков.")
    if any(type(v) is not int or v < 0 for v in usage.values()):
        raise ValueError("Недопустимый счётчик.")
    g = lambda k: usage.get(k, 0)
    if ("cached_input_tokens" in usage and "cache_read_input_tokens" in usage
            or "reasoning_output_tokens" in usage and "thinking_tokens" in usage):
        raise ValueError("Неоднозначное включение токенов.")
    parts = dict(input=usage["input_tokens"] - g("cached_input_tokens"),
                 cached=g("cached_input_tokens") + g("cache_read_input_tokens"),
                 write=g("cache_write_input_tokens"),
                 output=usage["output_tokens"] - g("reasoning_output_tokens"),
                 reasoning=g("reasoning_output_tokens") + g("thinking_tokens"))
    if min(parts.values()) < 0:
        raise ValueError("Часть токенов превышает общее число.")
    return parts


def charge(parts, tariff):
    # Ставка за миллион имеет до шести знаков. Внутренняя единица равна 10^-12 валюты.
    size = parts["input"] + parts["cached"] + parts["write"]
    active = [int(k) for k in tariff.get("tiers", {}) if size >= int(k)]
    if active:
        tariff = tariff["tiers"][str(max(active))]
    rates = tariff["per_million"]
    total = sum(parts[k] * amount(rates[k], 6) for k in UNITS) + amount(tariff["per_call"])
    check = Fraction(tariff["per_call"]) + sum(Fraction(rates[k]) * parts[k] / 10**6 for k in UNITS)
    if Fraction(display(total)) != check:
        raise ValueError("Расход по тарифу расходится с независимым пересчётом.")
    return total


def price(task, args):
    data = load(args.file)
    fields(data, ("runtime", "currency", "source", "from", "until", "per_million", "per_call"))
    text(data["currency"], "currency", CURRENCY)
    text(data["source"], "source")
    fields(data["per_million"], UNITS)
    for v in data["per_million"].values():
        amount(v, 6)
    amount(data["per_call"])
    start, end = (date.fromisoformat(text(data[k], k)) for k in ("from", "until"))
    if start > end or (start.isoformat(), end.isoformat()) != (data["from"], data["until"]):
        raise ValueError("Проверьте даты действия тарифа.")
    config, _ = runtime.read_profile(task.parents[1], text(data["runtime"], "runtime"))
    return record(task, "price", args.issuer, config=digest(config), model=config["model"],
                  adapter=config["adapter"], tariff=data)


def rate(events, config, day=None, *, task=None):
    when = day or runtime.now()[:10]
    key = digest(config)
    manual = next((e for e in reversed(events) if e["kind"] == "price" and e["config"] == key
                 and e["tariff"]["from"] <= when <= e["tariff"]["until"]), None)
    if manual or day or not task:
        return manual
    return runtime.resources.tariff(task.parents[1], config)


def settle(task, args):
    data = load(args.file)
    fields(data, ("run", "currency", "amount", "source"))
    text(data["source"], "source")
    text(data["currency"], "currency", CURRENCY)
    amount(data["amount"])
    number = text(data["run"], "run")
    row = load(runtime.receipt_path(task, number))
    if row.get("id") != number or row.get("task") != task.name or row.get("status") not in ("completed", "failed"):
        raise ValueError("Нужен завершённый вызов этого проекта.")
    if any(e["kind"] == "invoice" and e["invoice"]["run"] == number for e in history(task)):
        raise ValueError("Для вызова уже есть начисление.")
    return record(task, "invoice", args.issuer, receipt=digest(row), invoice=data)


def measured(task, events):
    invoices = {e["invoice"]["run"]: e for e in events if e["kind"] == "invoice"}
    for path in sorted(checked(task / "runs").glob("*.json")):
        row = load(path)
        if row.get("task") != task.name or row.get("id") != path.stem:
            raise ValueError("Запись запуска не относится к задаче.")
        cfg, binding = row["runtime"], row["binding"]
        item = dict(run=row["id"], status=row["status"], work=binding.get("work"), agent=binding.get("agent"),
                    purpose=binding.get("purpose", "work"), runtime=cfg["name"], model=cfg["model"],
                    provider=cfg["adapter"], reasoning=cfg.get("reasoning"), elapsed_ms=row.get("elapsed_ms"),
                    estimate=None, billed=None)
        pricing = rate(events, cfg, row["started"][:10]) or row.get("catalog_rate")
        reported = (row.get("usage") or {}).get("provider_usd_pico")
        if cfg["adapter"] == "openrouter" and type(reported) is int and reported >= 0:
            item.update(reported=display(reported), reported_currency="USD")
        try:
            parts = normalize(row.get("usage"))
        except ValueError as err:
            item["gap"] = str(err)
        else:
            item["tokens"] = parts
            if pricing:
                tariff = pricing["tariff"]
                item.update(estimate=display(charge(parts, tariff)), currency=tariff["currency"],
                            tariff=pricing["id"], source=tariff["source"])
            else:
                item["gap"] = "Нет тарифа на дату запуска."
        invoice = invoices.pop(row["id"], None)
        if invoice:
            if invoice["receipt"] != digest(row):
                raise ValueError("После сверки изменилась запись запуска.")
            bill = invoice["invoice"]
            item.update(billed=bill["amount"], billed_currency=bill["currency"], invoice=bill["source"])
            if item["estimate"] is not None and item["currency"] == bill["currency"]:
                item["difference"] = display(amount(bill["amount"]) - amount(item["estimate"]))
        yield row, item
    if invoices:
        raise ValueError("Нет записи запуска для начисления.")


def economy(task, events):
    items = [item for _, item in measured(task, events)]
    groups = {}
    for row in items:
        groups.setdefault((row["work"], row["purpose"], row["runtime"]), []).append(row)
    breakdown = [dict(work=work, purpose=purpose, runtime=profile, **aggregate(rows))
                 for (work, purpose, profile), rows in groups.items()]
    choice = next((e for e in reversed(events) if e["kind"] == "selection"), None)
    forecast = None
    if choice:
        predictions = {}
        for work, agent in choice["selected"].items():
            option = choice["works"][work]["candidates"][agent]["comparison"]
            predictions[work] = {k: option[k] for k in ("runtime", "calls", "expected_tokens", "expected", "upper", "tariff")}
        forecast = dict(selection=choice["id"], plan_id=choice["plan_id"], jobs=predictions, **choice["forecast"])
    return dict(runs=items, breakdown=breakdown, last_forecast=forecast, **aggregate(items))


def aggregate(items):
    totals, counters = {}, Counter()
    for item in items:
        counters.update(item.get("tokens", {}))
        for key, unit in (("estimate", "currency"), ("billed", "billed_currency"), ("reported", "reported_currency")):
            if item.get(key) is not None:
                totals.setdefault(item[unit], Counter())[key] += amount(item[key])
    return dict(count=len(items), tokens=dict(counters), known_tokens=sum(counters.values()),
                missing_usage=sum("tokens" not in i for i in items),
                unpriced=sum(i["estimate"] is None for i in items),
                unbilled=sum(i["billed"] is None for i in items),
                totals={k: {field: display(n) for field, n in v.items()} for k, v in totals.items()})
