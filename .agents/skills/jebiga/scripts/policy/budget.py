"""Общий бюджет проекта и независимые резервы заданий по ADR-0004."""

from datetime import datetime, timezone
from fractions import Fraction
import json
from pathlib import Path
import re
import tomllib

from .qualification import IDENT, digest, text
from . import verification
from teams import NAME, checked


def commands(parser):
    cmd = parser.add_parser("budget", help="Оценки, лимиты, резервы и расходы проекта")
    actions = cmd.add_subparsers(dest="action", required=True)
    for action in ("status", "history", "forecast", "set", "request", "decide", "estimate",
                   "reserve", "overhead", "spend", "close"):
        sub = actions.add_parser(action, allow_abbrev=False)
        if action not in ("status", "history"):
            verification.options(sub)
        if action in ("set", "request"):
            sub.add_argument("--limit", action="append", default=[], metavar="UNIT=VALUE")
            sub.add_argument("--capacity", action="append", default=[], metavar="UNIT=VALUE")
        if action == "decide":
            sub.add_argument("request", type=int)
            sub.add_argument("outcome", choices=("approve", "reject"))
        if action in ("set", "decide"):
            sub.add_argument("--decision", required=True)
        if action in ("request", "close"):
            sub.add_argument("--reason", required=True)
        if action in ("estimate", "reserve", "overhead"):
            sub.add_argument("task")
            sub.add_argument("label" if action == "overhead" else "work")
        if action == "estimate":
            sub.add_argument("agent")
        if action in ("forecast", "estimate", "overhead"):
            sub.add_argument("file", type=Path)
        if action in ("spend", "close"):
            sub.add_argument("reservation", type=int)
        if action == "spend":
            sub.add_argument("--actual", required=True, action="append", metavar="UNIT=VALUE")
            sub.add_argument("--evidence", required=True)
            sub.add_argument("--overrun", action="store_true", help="Подтвердить уже состоявшийся перерасход")


# Для ставки и количества достаточно шести знаков. Произведение сохраняет все двенадцать.
def amount(value, places=12):
    if type(value) not in (str, int) or not re.fullmatch(r"[0-9]{1,30}(?:\.[0-9]{1,%d})?" % places, str(value)):
        raise ValueError(f"Нужно неотрицательное число. Допустимо до {places} знаков после точки.")
    whole, _, fraction = str(value).partition(".")
    return int(whole + fraction.ljust(places, "0"))


def display(value):
    whole, fraction = divmod(abs(value), 10**12)
    number = f"{whole}.{fraction:012d}".rstrip("0").rstrip(".")
    return ("-" if value < 0 else "") + number


def quantities(pairs):
    result = {}
    for pair in pairs:
        name, _, value = pair.partition("=")
        text(name, "unit", NAME)
        if name in result:
            raise ValueError(f"Повтор единицы {name}.")
        result[name] = display(amount(value))
    return result


def forecast(path):
    plan = tomllib.loads(checked(path).read_text(encoding="utf-8"))
    if set(plan) != {"basis", "confidence", "risks", "items"}:
        raise ValueError("В смете нужны только basis, confidence, risks и items.")
    for key in ("basis", "confidence", "risks"):
        text(plan[key], key)
    if not isinstance(plan["items"], list) or not plan["items"]:
        raise ValueError("Укажите хотя бы одну статью расходов.")
    totals = {}
    for item in plan["items"]:
        if not isinstance(item, dict) or set(item) != {"name", "unit", "per", "rate", "low", "high"}:
            raise ValueError("Для каждой статьи задайте name, unit, per, rate, low и high.")
        for key in ("name", "per"):
            text(item[key], key)
        unit = text(item["unit"], "unit", NAME)
        rate, low, high = (amount(item[k], 6) for k in ("rate", "low", "high"))
        if max(rate, high) >= 10**18:
            raise ValueError("Для ставки и количества допустимо до 12 цифр перед точкой.")
        if high < low:
            raise ValueError("Верхняя оценка ниже нижней.")
        total = totals.setdefault(unit, {"low": 0, "high": 0})
        total["low"] += rate * low
        total["high"] += rate * high
    plan["totals"] = {u: {k: display(v) for k, v in bounds.items()} for u, bounds in totals.items()}
    for unit, bounds in plan["totals"].items():
        for key, reported in bounds.items():
            expected = sum(Fraction(i["rate"]) * Fraction(i[key]) for i in plan["items"] if i["unit"] == unit)
            if Fraction(reported) != expected:
                raise ValueError("Независимый пересчёт сметы не совпал с итогом.")
    return plan


class Ledger:
    """Один журнал в корне .jebiga. Чтение не изменяет файлы проекта."""

    def __init__(self, root):
        self.path = checked(root / "budget.json")
        self.events = []
        self.limits = {}
        self.capacities = set()
        self.pending = {}
        self.estimates = {}
        self.active = {}
        self.spent = {}
        self.task_spent = {}
        self.version = 0
        if self.path.exists():
            rows = json.loads(self.path.read_text(encoding="utf-8"))
            if not isinstance(rows, list) or not rows:
                raise ValueError("Проверьте журнал бюджета.")
            for row in rows:
                if (not isinstance(row, dict) or row.get("id") != len(self.events) + 1
                        or row.get("digest") != digest({k: v for k, v in row.items() if k != "digest"})):
                    raise ValueError("Повреждена запись бюджета.")
                self.apply(row)

    def apply(self, row):
        self.events.append(row)
        action = row["action"]
        if action == "request":
            self.pending[row["id"]] = row
        elif action in ("set", "decide"):
            update = row if action == "set" else self.pending.pop(row["request"])
            if row.get("outcome") == "reject":
                return
            self.version = row["id"]
            self.limits.update({u: amount(v) for u, v in update["limits"].items()})
            self.capacities.update(update["capacities"])
        elif action == "estimate":
            self.estimates[row["task"], row["candidate"]] = row
        elif action in ("reserve", "overhead"):
            self.active[row["id"]] = dict(row, used={})
        elif action == "spend":
            reservation = self.active[row["reservation"]]
            used = reservation["used"]
            task = self.task_spent.setdefault(reservation["task"], {})
            for unit, value in row["actual"].items():
                cost = amount(value)
                self.spent[unit] = self.spent.get(unit, 0) + cost
                task[unit] = task.get(unit, 0) + cost
                used[unit] = used.get(unit, 0) + cost
        elif action == "close":
            closed = self.active.pop(row["reservation"])
            if "candidate" in closed and any(closed["used"].values()):
                # После частичной оплаты нужна новая оценка оставшейся работы.
                self.estimates.pop((closed["task"], closed["candidate"]))
        else:
            raise ValueError("Неизвестная операция в журнале бюджета.")

    def emit(self, action, **fields):
        row = dict(id=len(self.events) + 1, action=action, at=datetime.now(timezone.utc).isoformat(timespec="seconds"),
                   **fields)
        row["digest"] = digest(row)
        self.apply(row)
        return row

    def reserved(self, unit, exclude=None):
        return sum(max(0, amount(row["ceiling"][unit]) - row["used"].get(unit, 0))
                   for key, row in self.active.items() if key != exclude and unit in row["ceiling"])

    def available(self, unit, exclude=None):
        return self.limits[unit] - self.spent.get(unit, 0) - self.reserved(unit, exclude)

    def verify(self, args, result):
        forecast_only = args.action == "forecast"
        row = None if forecast_only else self.events[-1]
        entry = result if forecast_only else {k: v for k, v in row.items() if k not in ("at", "digest")}
        parent = self.events if forecast_only else self.events[:-1]
        figures = {k: entry[k] for k in ("limits", "ceiling", "actual", "excess") if k in entry}
        if "plan" in entry:
            figures["totals"] = entry["plan"]["totals"]
        if args.action == "decide":
            figures["limits"] = self.events[args.request - 1]["limits"]
        figures["resources"] = self.status()["resources"]
        for totals in figures["resources"].values():
            if Fraction(totals["limit"]) != sum(Fraction(totals[k]) for k in ("spent", "reserved", "available")):
                raise ValueError("Суммы по бюджету не сходятся.")
        review = verification.confirm(self.path.parent, args,
                                      [digest([e["digest"] for e in parent]), entry], figures)
        if row is not None:
            row["verification"] = review
            row["digest"] = digest({k: v for k, v in row.items() if k != "digest"})
        result["verification"] = review

    def status(self):
        resources = {}
        for unit, limit in self.limits.items():
            resources[unit] = dict(kind="capacity" if unit in self.capacities else "limit",
                                   limit=display(limit), spent=display(self.spent.get(unit, 0)),
                                   reserved=display(self.reserved(unit)), available=display(self.available(unit)))
        active = [dict(row, used={u: display(v) for u, v in row["used"].items()}) for row in self.active.values()]
        spent = {t: {u: display(v) for u, v in values.items()} for t, values in self.task_spent.items()}
        return dict(enabled=bool(self.limits), version=self.version, resources=resources, spent_by_task=spent, active=active,
                    pending=list(self.pending.values()))

    def validate_limits(self, limits, capacities):
        if not limits:
            raise ValueError("Задайте хотя бы один лимит.")
        for unit, value in limits.items():
            if unit in self.limits and (unit in self.capacities) != (unit in capacities):
                raise ValueError(f"Нельзя изменить тип ресурса {unit}.")
            if amount(value) < self.spent.get(unit, 0) + self.reserved(unit):
                raise ValueError(f"Лимит {unit} ниже суммы затрат и открытых резервов.")

    def change(self, args):
        if args.action == "decide":
            update = self.pending.get(args.request)
            if not update:
                raise ValueError("Нет открытой заявки с таким номером.")
            if args.outcome == "approve":
                if self.version != update["version"]:
                    raise ValueError("Лимиты изменились. Нужна новая заявка.")
                self.validate_limits(update["limits"], update["capacities"])
            return self.emit("decide", request=args.request, outcome=args.outcome,
                             decision=text(args.decision, "decision"))
        limits = quantities(args.limit + args.capacity)
        capacities = list(quantities(args.capacity))
        self.validate_limits(limits, capacities)
        if args.action == "set":
            return self.emit("set", limits=limits, capacities=capacities, decision=text(args.decision, "decision"))
        return self.emit("request", limits=limits, capacities=capacities, version=self.version,
                         reason=text(args.reason, "reason"))

    def work_reserve(self, task, work):
        return next((r for r in self.active.values() if r["task"] == task and r.get("work") == work), None)

    def check(self, plan, existing=None):
        if not self.limits:
            return dict(state="not_configured", deficits={}, missing=[])
        totals = plan["totals"] if plan else {}
        missing = sorted(set(self.limits) - totals.keys())
        unknown = sorted(totals.keys() - self.limits.keys())
        deficits = {}
        for unit in self.limits:
            need = amount(totals[unit]["high"]) if unit in totals else 0
            if existing:
                need = max(0, need - existing["used"].get(unit, 0))
            free = self.available(unit, existing["id"] if existing else None)
            if free < need:
                deficits[unit] = display(need - free)
        if not plan or missing:
            state = "incomplete"
        elif unknown:
            state = "unknown_unit"
        elif deficits:
            state = "over_budget"
        else:
            state = "fits"
        return dict(state=state, missing=missing, unknown=unknown, deficits=deficits)

    def evaluation(self, task, work, candidate):
        quote = self.estimates.get((task, candidate))
        current = self.work_reserve(task, work)
        if current and current["candidate"] != candidate:
            current = None
        plan = quote["plan"] if quote else None
        return dict(estimate=quote["id"] if quote else None, totals=plan["totals"] if plan else {},
                    **self.check(plan, current))

    def shortlist(self, people):
        # Сравниваем верхние оценки только при равной квалификации и одинаковом статусе участия.
        options = [p for p in people if p["eligible"] and p["budget"]["state"] in ("not_configured", "fits")]
        if not options:
            return []
        tied = [p for p in options if (p["member"], p["score"]) == (options[0]["member"], options[0]["score"])]
        if not self.limits:
            return [p["agent"] for p in tied]
        prices = {p["agent"]: [amount(p["budget"]["totals"][u]["high"]) for u in self.limits] for p in tied}
        return [agent for agent, price in prices.items() if not any(
            other != price and all(a <= b for a, b in zip(other, price)) for other in prices.values())]

    def require_funding(self, task, work, grant):
        if not self.limits:
            return None
        row = self.work_reserve(task, work)
        if not row or row["admission"] != grant["id"] or row["grant_digest"] != grant["digest"]:
            raise ValueError(f"Нет резерва для действующего допуска. Выполните budget reserve {task} {work}.")
        self.require_current(row)
        return row["id"]

    def require_current(self, row):
        if set(row["ceiling"]) != self.limits.keys():
            raise ValueError("Состав ресурсов изменился. Пересмотрите смету и резерв.")
        if any(self.available(unit) < 0 for unit in self.limits) or any(
                used > amount(row["ceiling"][unit]) for unit, used in row["used"].items()):
            raise ValueError("Зафиксирован перерасход. Пересмотрите лимиты и резерв.")

    def require_overhead(self, task, label):
        if self.limits:
            for row in self.active.values():
                if row["task"] == task and row.get("label") == label:
                    self.require_current(row)
                    return
            raise ValueError(f"Для испытания нужен резерв. Выполните budget overhead {task} {label} ФАЙЛ.")

    def reserve(self, args, registry):
        if not self.limits:
            raise ValueError("Сначала утвердите лимиты проекта.")
        if args.action == "overhead":
            label = text(args.label, "label", IDENT)
            if any(r["task"] == args.task and r.get("label") == label for r in self.active.values()):
                raise ValueError("Для этих расходов уже открыт резерв.")
            plan = forecast(args.file)
            fields = dict(label=label, plan=plan)
        else:
            if registry.finished:
                raise ValueError("Задание завершено.")
            grant = registry.authorized()
            if self.work_reserve(args.task, args.work):
                raise ValueError("Для задания уже открыт резерв. Сначала закройте его.")
            quote = self.estimates.get((args.task, grant["candidate"]))
            if not quote:
                raise ValueError("Нужна смета для действующего кандидата.")
            if quote["id"] != grant.get("estimate"):
                raise ValueError("Смета изменилась. Повторите compare и admit.")
            plan = quote["plan"]
            fields = dict(work=args.work, revision=registry.rev, agent=grant["agent"], candidate=grant["candidate"],
                          admission=grant["id"], grant_digest=grant["digest"], estimate=quote["id"])
        check = self.check(plan)
        if check["state"] != "fits":
            raise ValueError("Нельзя открыть резерв. " + json.dumps(check, ensure_ascii=False))
        if args.action == "reserve" and grant["agent"] not in registry.compare()["recommended"]:
            raise ValueError("Рекомендация изменилась. Повторите compare и admit.")
        ceiling = {unit: value["high"] for unit, value in plan["totals"].items()}
        return self.emit(args.action, task=args.task, version=self.version, ceiling=ceiling, **fields)

    def account(self, args):
        row = self.active.get(args.reservation)
        if not row:
            raise ValueError("Нет открытого резерва с таким номером.")
        if args.action == "close":
            return self.emit("close", reservation=args.reservation, reason=text(args.reason, "reason"))
        actual = quantities(args.actual)
        excess = {}
        for unit, value in actual.items():
            if unit not in row["ceiling"] or unit in self.capacities:
                raise ValueError("Списывать можно только расходуемые ресурсы этого резерва.")
            difference = row["used"].get(unit, 0) + amount(value) - amount(row["ceiling"][unit])
            if difference > 0:
                excess[unit] = display(difference)
        if excess and not args.overrun:
            raise ValueError("Расход выше резерва. Для уже понесённых затрат укажите --overrun.")
        return self.emit("spend", reservation=args.reservation, actual=actual, excess=excess,
                         evidence=text(args.evidence, "evidence"))

    def run(self, args, registry=None):
        if args.action == "status":
            return self.status()
        if args.action == "history":
            return self.events
        if args.action == "forecast":
            plan = forecast(args.file)
            return dict(plan=plan, **self.check(plan))
        if args.action in ("set", "request", "decide"):
            return self.change(args)
        if args.action in ("spend", "close"):
            return self.account(args)
        if args.action == "estimate":
            if registry.finished or args.agent not in registry.candidates:
                raise ValueError("Нужен кандидат для текущей версии открытого задания.")
            candidate = registry.candidates[args.agent]
            current = self.work_reserve(args.task, args.work)
            if current and current["candidate"] == candidate["id"]:
                raise ValueError("Сначала закройте резерв прежней сметы.")
            plan = forecast(args.file)
            row = self.emit("estimate", task=args.task, work=args.work, revision=registry.rev, agent=args.agent,
                            candidate=candidate["id"], plan=plan)
            return dict(estimate=row["id"], plan=plan, **self.check(plan))
        return self.reserve(args, registry)
