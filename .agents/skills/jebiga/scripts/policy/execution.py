"""Граф исполнения и показатели. Действия записывает модуль управления."""

from datetime import datetime
from decimal import Decimal, localcontext
from graphlib import CycleError, TopologicalSorter
from math import isfinite

import teams

from . import budget, plan, proportional, verification
from .qualification import IDENT, proof, read_log, text

TRANSITIONS = {
    "assign": ({"planned", "blocked"}, "assigned"),
    "start": ({"assigned", "revision"}, "running"),
    "submit": ({"running"}, "review"),
    "revise": ({"review"}, "revision"),
    "accept": ({"review"}, "accepted"),
    "block": ({"assigned", "running", "review", "revision", "accepted"}, "blocked"),
    "forecast": ({"running", "blocked"}, None),
}
IN_PROGRESS = {"assigned", "running", "review", "revision", "accepted"}


def admission(state, work, skills, role=None, result=None):
    state.select(work)
    if state.finished:
        raise ValueError("Задание уже завершено — " + work)
    grant = state.authorized()
    profile = state.req.profile
    if (role and grant["role"] != role) or (result and profile["result"] != result):
        raise ValueError("Проверьте роль и результат задания " + work)
    if any(profile["required"].get(k, 0) < v for k, v in skills.items()):
        raise ValueError("Профиль не покрывает компетенции задания " + work)
    state.ledger.require_funding(state.task.name, work, grant)
    return {"agent": grant["agent"], "grant": grant["id"]}


def positive(value):
    if type(value) is not int or value < 1:
        raise ValueError("Требуется положительное целое число.")
    return value


def prepare(doc, data, team, methods, state, previous):
    positive(data["wip"])
    timings = data["jobs"]
    if not isinstance(timings, dict) or timings.keys() != {j["id"] for j in doc["tasks"]}:
        raise ValueError("Включите в график все задания текущей редакции плана.")
    reserved = {"MANAGE", "STRATEGY", team.config["audit"]["work"]}
    reserved.update(team.config.get("handoff", {}).get("preparation", []))
    reserved.update(c["work"] for c in doc["outline"]["chapters"])
    if reserved.intersection(timings):
        raise ValueError("Разделите подготовку, управление и исполнение.")
    jobs = {}
    for job in doc["tasks"]:
        work = job["id"]
        row = plan.fields(timings[work], ["track", "minutes", "priority"], ["control"])
        if text(row["track"], "track", IDENT) not in data["tracks"]:
            raise ValueError("Укажите направление задания.")
        positive(row["minutes"])
        positive(row["priority"])
        jobs[work] = dict(job, **row)
        if "control" in row:
            mode = proportional.route(row["control"])["mode"]
            if mode == "hold":
                raise ValueError("Сначала устраните неопределённость задания " + work)
            # Для свободного текста в согласованном графике сохраняется обычная приёмка.
            description = " ".join(job[key] for key in ("result", "inputs", "acceptance", "stop"))
            if mode == "single" or verification.quantitative(description):
                mode = "independent"
            jobs[work]["mode"] = mode
    for name, track in data["tracks"].items():
        group = [job for job in jobs.values() if job["track"] == name]
        if not group:
            raise ValueError("Нет заданий направления " + name)
        for key in track["choice"]:
            for skill, level in methods[key]["required"].items():
                if skill == methods[key].get("practice", {}).get("skill") or (skill == "tailoring" and level <= 2):
                    continue
                if not any(job["required"].get(skill, 0) >= level for job in group):
                    raise ValueError("Добавьте в план проверку компетенции " + skill)
    if previous:
        prior = previous["jobs"]
        for work in order(jobs):
            if work not in state.profiles:
                continue
            state.select(work)
            if state.finished:
                if (
                    work not in prior
                    or previous["data"].get("basis_refs", []) != data["basis_refs"]
                    or proof(state.task, state.finished["proof"]) != state.finished["checksum"]
                    or doc_task_keys(prior[work]) != doc_task_keys(jobs[work])
                    or any(prior[work][k] != jobs[work][k] for k in doc_task_keys(jobs[work]))
                    or any("carry" not in jobs[d] for d in jobs[work]["depends"])
                ):
                    raise ValueError("Для изменённой работы нужен новый идентификатор — " + work)
                jobs[work]["carry"] = state.finished["digest"]
    return jobs


def doc_task_keys(job):
    return job.keys() - {"minutes", "priority", "track", "carry"}


def order(jobs):
    try:
        return list(TopologicalSorter({k: v["depends"] for k, v in jobs.items()}).static_order())
    except CycleError as exc:
        raise ValueError("Цикл зависимостей заданий.") from exc


def positions(row, log):
    nodes = {k: {"state": "planned", "remaining": v["minutes"]} for k, v in row["jobs"].items()}
    for event in log[row["id"] :]:
        if event["action"] == "step":
            nodes[event["work"]].update(event["position"])
    return nodes


def portfolio(root, require_handoff=None):
    from . import governance

    busy, projects = {}, {}
    for folder in sorted(teams.checked(root / "tasks").glob("JEBIGA-*")):
        log = governance.read(teams.checked(folder))
        if not log or governance.phase(log) != "approve":
            continue
        row = governance.active(log)
        if teams.checked(folder / "result.md").exists():
            continue
        finished = {e["admission"] for e in read_log(folder) if e["action"] == "finish"}
        projects[folder.name] = {"goal": row["data"]["goal"], "proposal": row["id"]}
        if require_handoff:
            try:
                team = teams.snapshot(folder)
                governance.current(folder, team, require_handoff(folder, team), log)
            except (ValueError, OSError) as error:
                projects[folder.name].update(phase="stale", hold=str(error))
        for work, node in positions(row, log).items():
            if node["state"] in IN_PROGRESS and node["grant"] not in finished:
                busy.setdefault(node["agent"], []).append([folder.name, work])
    return {"projects": projects, "busy": busy}


def schedule(state, row, log):
    jobs = row["jobs"]
    nodes = positions(row, log)
    sequence = order(jobs)
    for work in sequence:
        node, job = nodes[work], jobs[work]
        node["wait"] = [k for k in job["depends"] if nodes[k]["state"] != "closed"]
        if work not in state.profiles:
            if node["state"] != "planned" or job.get("carry"):
                raise ValueError("Нет профиля " + work)
            continue
        state.select(work)
        if state.finished:
            receipt = state.finished
            carried = job.get("carry") == receipt["digest"]
            if not carried and (
                node["state"] != "accepted"
                or receipt["admission"] != node["grant"]
                or receipt["proof"] != node["proof"]
                or receipt["checksum"] != node["checksum"]
            ):
                raise ValueError("Пересмотрите основание закрытия " + work)
            if proof(state.task, receipt["proof"]) != receipt["checksum"] or node["wait"]:
                raise ValueError("Перепроверьте результат и зависимости " + work)
            node.update(state="closed", remaining=0)
        elif job.get("carry"):
            raise ValueError("Пересмотрите ранее принятый результат " + work)
    successors = {k: [] for k in jobs}
    for key, job in jobs.items():
        for parent in job["depends"]:
            successors[parent].append(key)
    for work in reversed(sequence):
        followers = successors[work]
        nodes[work]["path_minutes"] = nodes[work]["remaining"] + max(
            (nodes[n]["path_minutes"] for n in followers), default=0
        )
    ready = sorted(
        (k for k in nodes if nodes[k]["state"] == "planned" and not nodes[k]["wait"]),
        key=lambda k: (jobs[k]["priority"], -nodes[k]["path_minutes"], k),
    )
    wip = sum(n["state"] in IN_PROGRESS for n in nodes.values())
    planned = {}
    for key, job in jobs.items():
        for unit, cost in job["cost"].items():
            planned[unit] = planned.get(unit, 0) + budget.amount(cost)
        nodes[key]["planned_minutes"] = job["minutes"]
        nodes[key]["mode"] = job.get("mode", "independent")
        if nodes[key].get("started") and nodes[key]["state"] != "closed":
            elapsed = datetime.fromisoformat(plan.now()) - datetime.fromisoformat(nodes[key]["started"])
            nodes[key]["age_minutes"] = int(elapsed.total_seconds() // 60)
    path = []
    choices = [k for k in jobs if nodes[k]["state"] != "closed" and not nodes[k]["wait"]]
    while choices:
        key = max(choices, key=lambda k: nodes[k]["path_minutes"])
        path.append(key)
        choices = successors[key]
    return {
        "jobs": nodes,
        "dependency_ready": ready,
        "active": wip,
        "available": max(0, row["data"]["wip"] - wip),
        "critical_path": path,
        "planned_cost": {k: budget.display(v) for k, v in planned.items()},
        "critical_minutes": max((n["path_minutes"] for n in nodes.values()), default=0),
        "closed": sum(n["state"] == "closed" for n in nodes.values()),
        "rework": sum(e.get("event") == "revise" for e in log[row["id"] :]),
    }


def binding(state, work, job, node):
    grant = admission(state, work, job["required"], result=job["result"])
    if node["state"] not in ("planned", "blocked") and node["grant"] != grant["grant"]:
        raise ValueError("Допуск изменился. Приостановите задание и назначьте сотрудника заново.")
    return grant


def transition(root, state, row, log, args):
    work, event = args.work, args.event
    report = schedule(state, row, log)
    node = report["jobs"].get(work)
    allowed, target = TRANSITIONS[event]
    if not node or node["state"] not in allowed or node["wait"]:
        raise ValueError("Проверьте состояние задания и завершение зависимостей.")
    position = {"state": target or node["state"]}
    if event not in ("block", "forecast"):
        grant = binding(state, work, row["jobs"][work], node)
        if event == "assign":
            if not report["available"]:
                raise ValueError("Исчерпан лимит одновременных назначений.")
            if grant["agent"] in portfolio(root)["busy"]:
                raise ValueError("Сотрудник уже занят.")
            if all(grant["agent"].casefold() == m["agent"].casefold() for m in row["managers"].values()):
                raise ValueError("Назначьте отдельного исполнителя, чтобы руководитель мог проверить результат.")
            position.update(grant)
    if event == "forecast":
        position["remaining"] = positive(args.remaining)
    if event == "start" and not node.get("started"):
        position["started"] = plan.now()
    if event == "submit":
        position.update(proof=text(args.proof, "proof"), checksum=proof(state.task, args.proof))
        check = row["jobs"][work].get("control", {}).get("check")
        if check:
            position["check"] = proportional.match(state.task, args.proof, check, position["checksum"])
    if event in ("revise", "accept"):
        reviewer = text(args.reviewer, "reviewer", IDENT)
        if reviewer.casefold() == node["agent"].casefold() or reviewer not in {
            r["agent"] for r in row["managers"].values()
        }:
            raise ValueError("Требуется другой допущенный руководитель.")
        if event == "accept" and proof(state.task, node["proof"]) != node["checksum"]:
            raise ValueError("Файл изменился после передачи на проверку.")
        position["reviewer"] = reviewer
    return {"work": work, "event": event, "reason": text(args.reason, "причина"), "position": position}


def experiment(data, task):
    plan.fields(
        data,
        [
            "change",
            "metric",
            "unit",
            "direction",
            "before",
            "after",
            "quality_before",
            "quality_after",
            "quality_metric",
            "evidence",
            "conditions",
        ],
    )
    for key in ("change", "metric", "unit", "quality_metric", "conditions"):
        text(data[key], key)
    for key in ("before", "after", "quality_before", "quality_after"):
        number = data[key]
        if type(number) not in (int, float) or number < 0 or number > 10**30 or not isfinite(number):
            raise ValueError("Проверьте измерения.")
    if data["direction"] not in ("lower", "higher"):
        raise ValueError("Укажите направление изменения.")
    with localcontext() as context:
        context.prec = 400
        delta = Decimal(str(data["after"])) - Decimal(str(data["before"]))
    better = delta < 0 if data["direction"] == "lower" else delta > 0
    return {
        "sample": data,
        "checksum": proof(task, text(data["evidence"], "evidence")),
        "delta": int(delta) if delta == int(delta) else format(delta, "f"),
        "recommendation": "consider" if better and data["quality_after"] >= data["quality_before"] else "review",
    }
