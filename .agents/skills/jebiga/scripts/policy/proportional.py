"""Выбор объёма проверки и раздельный учёт фактических вызовов команды."""

from collections import Counter
import json
from pathlib import Path

import teams
from . import plan, verification
from .qualification import IDENT, digest, proof, text

JOURNAL = "contributions.json"
REVIEWS = "contribution-reviews.json"
ACTIONS = ("route", "record", "impact", "recommend")
OBLIGATIONS = {"finance", "math", "audit", "facts", "peer", "external"}
OUTCOMES = ("delivered", "corrected", "prevented", "confirmed", "unchanged", "rejected", "unknown")


def commands(actions):
    for name in ACTIONS:
        sub = actions.add_parser(name)
        if name != "impact":
            sub.add_argument("file", type=Path)
        if name == "route":
            sub.add_argument("--proof")
        if name in ("record", "recommend"):
            sub.add_argument("--base", type=int, required=True)


def route(spec):
    """Условия задаёт ведущий до выдачи. Решение не выдаёт допуск и не меняет бюджет."""
    plan.fields(spec, ["risk", "complexity", "reversible", "uncertainty", "obligations", "reason"], ["check"])
    text(spec["reason"], "reason")
    if (spec["risk"] not in ("low", "medium", "high") or spec["complexity"] not in ("simple", "complex")
            or type(spec["reversible"]) is not bool or spec["uncertainty"] not in ("clear", "gap", "conflict")):
        raise ValueError("Уточните риск, сложность, обратимость и полноту условий.")
    items = spec["obligations"]
    if not isinstance(items, list) or not all(isinstance(x, str) and x in OBLIGATIONS for x in items):
        raise ValueError("Проверьте перечень обязательных проверок.")
    reasons = set(items)
    if spec["risk"] != "low":
        reasons.add(spec["risk"])
    if spec["complexity"] == "complex":
        reasons.add("complex")
    if not spec["reversible"]:
        reasons.add("irreversible")
    if "check" in spec:
        check = plan.fields(spec["check"], ["kind", "expected"])
        expected = check["expected"]
        if check["kind"] == "text":
            text(expected, "expected")
        elif check["kind"] == "list":
            if (not isinstance(expected, list) or not expected
                    or not all(isinstance(x, str) and x.strip() for x in expected)
                    or len(set(expected)) != len(expected)):
                raise ValueError("Нужен непустой список разных строк.")
        else:
            raise ValueError("Для сверки доступны только text и list.")
        if verification.quantitative(json.dumps(expected, ensure_ascii=False)):
            reasons.add("quantitative")
    if spec["uncertainty"] != "clear":
        mode = "hold"
        reasons.add(spec["uncertainty"])
    elif reasons:
        mode = "independent"
    else:
        mode = "automatic" if "check" in spec else "single"
    return {"mode": mode, "reasons": sorted(reasons), "reason": spec["reason"],
            "check": spec.get("check", {}).get("kind")}


def verify(check, content):
    """Никакого кода из задания. Список сравниваем без учёта порядка, сохраняя повторы."""
    if check["kind"] == "text":
        matched = content == check["expected"]
    else:
        actual = json.loads(content)
        matched = (isinstance(actual, list) and all(isinstance(v, str) for v in actual)
                   and Counter(actual) == Counter(check["expected"]))
    if not matched:
        raise ValueError("Результат не совпадает с согласованным эталоном.")
    return {"kind": check["kind"], "expected_digest": digest(check["expected"])}


def match(task, name, check, checksum):
    content = teams.read_file(task, name)
    verification.directive(content)
    verification.equations(content)
    result = verify(check, content)
    if proof(task, name) != checksum:
        raise ValueError("Файл изменился во время сверки.")
    return dict(result, checksum=checksum)


def history(task, filename=JOURNAL):
    if not teams.checked(task / filename).exists():
        return []
    rows = json.loads(teams.read_file(task, filename))
    parent = None
    for row in plan.items(rows, filename):
        if (not isinstance(row, dict) or row.get("parent") != parent
                or row.get("digest") != digest({k: v for k, v in row.items() if k != "digest"})):
            raise ValueError("Проверьте целостность журнала вклада.")
        parent = row["digest"]
    return rows


def record(api, state, rows, data):
    plan.fields(data, ["call", "work", "agent", "outcome", "reason", "proof", "tokens", "milliseconds"])
    for key in ("call", "work", "agent"):
        text(data[key], key, IDENT)
    if any(r["call"] == data["call"] for r in rows):
        raise ValueError("Вызов уже учтён.")
    if data["outcome"] not in OUTCOMES:
        raise ValueError("Проверьте тип вклада.")
    text(data["reason"], "reason")
    for field in ("tokens", "milliseconds"):
        value = data[field]
        if value is not None and (type(value) is not int or value < 0):
            raise ValueError("Нужны целые неотрицательные затраты или null.")
    who = data["agent"]
    employee = state.directory.current.get(who)
    role = employee["role"] if employee else who
    if not teams.ROLE.fullmatch(role) or (who != state.service and not state.identity(role, who)["member"]):
        raise ValueError("Укажите участника этой задачи.")
    checksum = proof(state.task, data["proof"])
    if data["proof"] in (JOURNAL, REVIEWS):
        raise ValueError("Нельзя использовать журнал как доказательство вклада.")
    event = dict(data, checksum=checksum, profile=employee["digest"] if employee else None,
                 role=role, at=plan.now(), parent=rows[-1]["digest"] if rows else None)
    event["digest"] = digest(event)
    api.write_atomic(state.task / JOURNAL, plan.encode(rows + [event]))
    return dict(version=len(rows) + 1, event=event)


def impact(task, rows):
    agents = {}
    for row in rows:
        stats = agents.setdefault(row["agent"], dict(calls=0, tokens=0, milliseconds=0, outcomes=Counter(),
                                                     missing=Counter(), stale=[]))
        stats["calls"] += 1
        for key in ("tokens", "milliseconds"):
            if row[key] is None:
                stats["missing"][key] += 1
            else:
                stats[key] += row[key]
        if not current_file(task, row):
            stats["stale"].append(row["call"])
        else:
            stats["outcomes"][row["outcome"]] += 1
    return dict(version=len(rows), agents=agents)


def scope(rows, agent, work):
    return [r for r in rows if (r["agent"], r["work"]) == (agent, work)]


def current_file(task, event):
    try:
        return proof(task, event["proof"]) == event["checksum"]
    except (OSError, ValueError):
        return False


def joint(task, rows, reviews):
    """Показываем последнее предложение для каждого исполнителя и задания."""
    latest, replies = {}, {}
    for event in reviews:
        if event["action"] == "recommend":
            latest[event["agent"], event["work"]] = event
        else:
            replies[event["recommendation"]] = event
    results = []
    for (agent, work), proposal in latest.items():
        reply = replies.get(proposal["digest"])
        selected = scope(rows, agent, work)
        status = reply["decision"] if reply else "pending"
        if ([r["digest"] for r in selected] != proposal["basis"]
                or not all(current_file(task, r) for r in [*selected, proposal])
                or (reply and not current_file(task, reply))):
            status = "stale"
        basis = set(proposal["basis"])
        observed = [r for r in selected if r["digest"] in basis]
        results.append(dict(task=task.name, agent=agent, work=work, status=status, proposal=proposal,
                            response=reply, stats=impact(task, observed)["agents"].get(agent)))
    return dict(review_version=len(reviews), reviews=results)


def is_manager(state, team, manager):
    if team.config.get("governance"):
        from . import governance
        return any(grant["agent"] == manager for grant in governance.leaders(state, team).values())
    entry = team.config["entry"]
    if manager != entry and state.directory.current.get(manager, {}).get("role") != entry:
        return False
    return state.identity(entry, manager)["member"]


def review(api, state, team, args):
    task = state.task
    reviews = history(task, REVIEWS)
    if (not state.service or not team or args.base != len(reviews)
            or teams.checked(task / "result.md").exists()):
        raise ValueError("Нужны кадровая служба, открытая задача и текущая review_version из manage impact.")
    rows = history(task)
    data = json.loads(teams.checked(args.file).read_text(encoding="utf-8"))
    if args.action == "recommend":
        plan.fields(data, ["work", "agent", "manager", "calls", "axis", "proposal", "proof", "quote"])
        agent, manager = (text(data[k], k, IDENT) for k in ("agent", "manager"))
        if (not is_manager(state, team, manager)
                or manager.casefold() in (agent.casefold(), state.service.casefold()) or agent == state.service):
            raise ValueError("Оценку другого участника даёт ведущий команды.")
        if data["axis"] not in ("quality", "risk", "cost", "unknown"):
            raise ValueError("Укажите основание оценки качества, риска или затрат.")
        if data["proposal"] not in ("retain", "adjust", "investigate"):
            raise ValueError("Предложите сохранить назначение, изменить его или собрать данные.")
        selected = scope(rows, agent, text(data["work"], "work", IDENT))
        if (not selected or [r["call"] for r in selected] != data["calls"]
                or not all(current_file(task, r) for r in selected)):
            raise ValueError("Укажите все вызовы задания по порядку и проверьте доказательства.")
        if data["axis"] == "cost" and any(r["tokens"] is None or r["milliseconds"] is None for r in selected):
            raise ValueError("Для сравнения затрат нужны полные показатели.")
        excluded = {r["checksum"] for r in selected}
        data["basis"] = [r["digest"] for r in selected]
    else:
        plan.fields(data, ["recommendation", "decision", "proof", "quote"])
        if args.issuer != state.service or data["decision"] not in ("agreed", "disputed", "insufficient"):
            raise ValueError("Проверьте полномочия и решение кадровой службы.")
        pending = next((r["proposal"] for r in joint(task, rows, reviews)["reviews"]
                        if r["status"] == "pending" and r["proposal"]["digest"] == data["recommendation"]), None)
        if not pending or not is_manager(state, team, pending["manager"]):
            raise ValueError("Нужно актуальное предложение ведущего.")
        basis = set(pending["basis"])
        excluded = {r["checksum"] for r in rows if r["digest"] in basis}
        excluded.add(pending["checksum"])
        data["issuer"] = args.issuer
    if data["proof"] in (JOURNAL, REVIEWS):
        raise ValueError("Сохраните заключение отдельно от журнала.")
    checksum = proof(task, data["proof"])
    if checksum in excluded:
        raise ValueError("Сохраните результат, мнение ведущего и заключение службы в отдельных документах.")
    quote = text(data["quote"], "quote")
    if quote not in teams.read_file(task, data["proof"]) or proof(task, data["proof"]) != checksum:
        raise ValueError("В заключении нет указанной цитаты или файл изменился.")
    verification.equations(quote)
    event = dict(data, action=args.action, at=plan.now(), checksum=checksum,
                 parent=reviews[-1]["digest"] if reviews else None)
    event["digest"] = digest(event)
    api.write_atomic(task / REVIEWS, plan.encode(reviews + [event]))
    return dict(review_version=len(reviews) + 1, event=event)


def run(api, state, args):
    if args.action == "route":
        spec = json.loads(teams.checked(args.file).read_text(encoding="utf-8"))
        result = route(spec)
        if args.proof is not None:
            if not state or "check" not in spec or result["mode"] == "hold":
                raise ValueError("Для сверки укажите задачу, эталон и полные условия.")
            checksum = proof(state.task, args.proof)
            result["match"] = match(state.task, args.proof, spec["check"], checksum)
        return result
    rows = history(state.task)
    if args.action == "impact":
        return dict(impact(state.task, rows), **joint(state.task, rows, history(state.task, REVIEWS)))
    if args.base != len(rows) or teams.checked(state.task / "result.md").exists():
        raise ValueError("Задача завершена или версия журнала изменилась. Сверьте manage impact.")
    return record(api, state, rows, json.loads(teams.checked(args.file).read_text(encoding="utf-8")))
