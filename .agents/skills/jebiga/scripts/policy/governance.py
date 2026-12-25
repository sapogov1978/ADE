"""Выбор методологий и согласование порядка работы. Модуль management."""

import json
import tomllib
from datetime import date
from pathlib import Path
from urllib.parse import urlsplit

import workspace

import teams

from . import audit, execution, plan, practice, proportional, verification
from .qualification import IDENT, digest, levels, proof, text

JOURNAL = "management-history.json"
FLAGS = ("governance", "strategic", "execution")


def commands(parser):
    cmd = parser.add_parser("manage", help="Обосновать подходы и вести согласованный график")
    cmd.add_argument("task")
    actions = cmd.add_subparsers(dest="action", required=True)
    proportional.commands(actions)
    for action in (
        "methods",
        "status",
        "preview",
        "history",
        "portfolio",
        "assess",
        "question",
        "propose",
        "decide",
        "step",
        "improve",
        "suspend",
    ):
        sub = actions.add_parser(action)
        if action in ("propose", "improve", "step"):
            verification.options(sub)
        if action in ("assess", "question", "propose", "improve"):
            sub.add_argument("file", type=Path)
        if action in ("propose", "decide", "step", "improve", "suspend"):
            sub.add_argument("--base", type=int, required=True, help="Версия журнала из status")
        if action == "decide":
            sub.add_argument("decision", choices=("approve", "revise"))
            sub.add_argument("--statement", required=True)
        if action in ("step", "suspend"):
            sub.add_argument("--reason", required=True)
        if action == "step":
            sub.add_argument("work")
            sub.add_argument("event", choices=sorted(execution.TRANSITIONS))
            sub.add_argument("--reviewer")
            sub.add_argument("--proof")
            sub.add_argument("--remaining", type=int, help="Остаток работы в минутах")


def validate(config):
    if any(type(config.get(k, False)) is not bool for k in FLAGS):
        raise ValueError("Проверьте признаки управления.")
    if (config.get("execution") or config.get("strategic")) and not config.get("governance"):
        raise ValueError("Сначала подключите управление.")
    if config.get("governance") and not (
        config.get("qualification_required") and config.get("staffing", {}).get("employee_required")
    ):
        raise ValueError("Для управления нужны назначения и допуски.")
    if config.get("execution") and "audit" not in config:
        raise ValueError("Для исполнения требуется итоговый аудит.")


def method(raw, filename):
    item = tomllib.loads(raw)
    plan.fields(
        item,
        [
            "name",
            "title",
            "version",
            "family",
            "source",
            "checked",
            "when",
            "exclude",
            "steps",
            "output",
            "revisit",
            "trial",
            "required",
        ],
        ["conflicts", "practice", "domain", "calculation_required", "evidence"],
    )
    if teams.field(item, "name", teams.NAME) + ".methodology" != filename:
        raise ValueError("Имя методологии расходится с именем файла.")
    teams.field(item, "version", teams.VERSION)
    teams.field(item, "family", teams.NAME)
    if "calculation_required" in item and item["calculation_required"] is not True:
        raise ValueError("Требование расчёта должно иметь значение true.")
    if item.get("domain", "management") not in ("management", "staffing", "facts", "finance", "marketing", "publishing", "engineering"):
        raise ValueError("Проверьте область применения методики.")
    if item.get("domain") in ("staffing", "facts", "finance", "marketing", "publishing", "engineering") and "practice" not in item:
        raise ValueError("Для методики нужна процедура practice.")
    if "evidence" in item and "practice" not in item:
        raise ValueError("Для свидетельств нужна процедура practice.")
    if date.fromisoformat(teams.field(item, "checked")) > date.today():
        raise ValueError("Дата проверки источника в будущем.")
    source = urlsplit(teams.field(item, "source"))
    if source.scheme != "https" or not source.hostname or source.username is not None:
        raise ValueError("Укажите открытый источник HTTPS.")
    for key in ("title", "steps", "output", "revisit", "trial"):
        teams.field(item, key)
    when = teams.strings(item, "when", teams.NAME)
    if not when or set(when).intersection(teams.strings(item, "exclude", teams.NAME)):
        raise ValueError("Проверьте условия применения методологии.")
    if item["name"] in teams.strings(item, "conflicts", teams.NAME) or not levels(item["required"]):
        raise ValueError("Проверьте совместимость и компетенции.")
    if "practice" in item:
        practice.validate(item)
    elif int(item["version"].split(".")[0]) >= 2:
        raise ValueError("Для версии 2 нужна процедура practice.")
    return item


def catalog(files, *, domain="management"):
    result = {}
    for path, raw in files.items():
        if path.endswith(".methodology"):
            item = method(raw, Path(path).name)
            if item.get("domain", "management") != domain:
                continue
            if item["name"] in result:
                raise ValueError("Повтор методологии " + item["name"])
            result[item["name"]] = item
    return result


def descriptions(methods):
    return {
        k: {**practice.summary(item), **{key: item[key] for key in ("family", "when", "exclude")}}
        for k, item in methods.items()
    }


def assess(methods, tracks, final=False):
    if not isinstance(tracks, dict) or not tracks:
        raise ValueError("Опишите хотя бы одно направление.")
    report = {}
    for name, row in tracks.items():
        text(name, "направление", IDENT)
        plan.fields(row, ["facts"], ["choice", "reason", "practitioners"])
        facts = row["facts"]
        if not isinstance(facts, dict) or not facts:
            raise ValueError("Укажите наблюдения и источники.")
        states = {}
        for key, basis in facts.items():
            text(key, "факт", teams.NAME)
            states[key] = verification.fact_status(basis)
        confirmed = {k for k, v in states.items() if v == "confirmed"}
        absent = {k for k, v in states.items() if v == "absent"}
        options, gaps = {}, {}
        for key, item in methods.items():
            missing = set(item["when"]) - confirmed
            # Для кадровой методики нужно подтверждение отсутствия каждого препятствия.
            conflict = set(item["exclude"]) - absent
            if item.get("domain") != "staffing":
                conflict.intersection_update(facts)
            if not missing and not conflict:
                options[key] = {k: item[k] for k in ("family", "steps", "output", "revisit", "required")}
            elif set(item["when"]) & facts.keys():
                gaps[key] = {"missing": sorted(missing), "excluded": sorted(conflict),
                             "states": {k: states.get(k, "missing") for k in sorted(missing | conflict)}}
        choice = teams.strings(row, "choice", teams.NAME)
        owners = row.get("practitioners", {})
        if not isinstance(owners, dict) or owners.keys() - set(choice):
            raise ValueError("Укажите задания специалистов только для выбранных методик.")
        if final:
            text(row.get("reason"), "обоснование выбора")
            if not choice:
                raise ValueError("Нет подхода. Уточните условия или дополните каталог.")
        families = set()
        for key in choice:
            if key not in options:
                raise ValueError("Условия применения не выполнены — " + key)
            family = options[key]["family"]
            if family in families or set(methods[key].get("conflicts", [])) & set(choice):
                raise ValueError("Несовместимые подходы. Разделите направления или выберите один вариант.")
            families.add(family)
        # Показываем наиболее точное совпадение. При равных основаниях решает руководитель.
        shortlist = {}
        for key in options:
            family = options[key]["family"]
            if not any(
                other["family"] == family and set(methods[key]["when"]) < set(methods[k]["when"])
                for k, other in options.items()
            ):
                shortlist.setdefault(family, []).append(key)
        report[name] = {"options": options, "gaps": gaps, "shortlist": shortlist, "choice": choice}
    return report


def read(task):
    if not teams.checked(task / JOURNAL).exists():
        return []
    log = json.loads(teams.read_file(task, JOURNAL))
    parent = None
    for i, event in enumerate(plan.items(log, JOURNAL), 1):
        if (
            not isinstance(event, dict)
            or event.get("id") != i
            or event.get("parent") != parent
            or event.get("digest") != digest({k: v for k, v in event.items() if k != "digest"})
        ):
            raise ValueError("Проверьте целостность журнала управления.")
        parent = event["digest"]
    return log


def active(log):
    return next((e for e in reversed(log) if e["action"] == "propose"), None)


def phase(log):
    row = next((e for e in reversed(log) if e["action"] in ("propose", "decide", "suspend")), None)
    return row.get("decision", row["action"]) if row else "empty"


def profiles(files, config):
    result = {}
    for key in ["MANAGE", "STRATEGY"] if config.get("strategic") else ["MANAGE"]:
        name = f"methods/management/{key.lower()}.toml"
        profile = tomllib.loads(files.get(name, ""))
        if profile.get("task") != key or not levels(profile.get("required")):
            raise ValueError("Проверьте профиль управления " + name)
        teams.field(profile, "role", teams.ROLE)
        result[key] = profile
    return result


def leaders(state, team):
    return {
        work: execution.admission(state, work, spec["required"], role=spec["role"])
        for work, spec in profiles(team.files, team.config).items()
    }


def has_project_facts(snapshot):
    """Публикация в каталоге сама по себе не меняет основания каждой задачи."""
    return any(node["kind"] != "method" or not key.startswith("project:method.")
               for key, node in snapshot.nodes.items())


def check_basis(task, row):
    snapshot = workspace.basis(task)
    if not row["data"].get("basis_refs") and has_project_facts(snapshot):
        raise workspace.StaleBasis("У прежнего предложения нет ссылок на основания. Подготовьте новую редакцию.")
    snapshot.check(row["data"].get("basis_refs", []))


def current(task, team, handoff, log, approved=True):
    row = active(log)
    if not row or (approved and phase(log) != "approve"):
        raise ValueError("Согласуйте действующую редакцию управления.")
    check_basis(task, row)
    if "practitioners" not in row:
        raise ValueError("Сверьте источники наблюдений и допуски. Подготовьте новую редакцию управления.")
    if not team or row["basis"] != digest([team.files, handoff]):
        raise ValueError("Изменились основания или методики. Пересмотрите порядок работы.")
    for source, checksum in row.get("sources", {}).items():
        if proof(task, source) != checksum:
            raise ValueError("Источник решения изменился. Пересмотрите порядок работы.")
    if team.config.get("execution"):
        doc = plan.current(task, team.config["audit"], handoff)
        if not doc or row["plan"] != digest(doc):
            raise ValueError("Пересмотрите график для новой редакции плана.")
    return row


def practitioners(state, tracks, methods, completed=False):
    return {scope: {
        name: practice.grant(state, methods[name], track.get("practitioners", {}).get(name, "MANAGE"),
                             completed=completed)
        for name in track["choice"] if "practice" in methods[name]
    } for scope, track in tracks.items()}


def verify_practitioners(state, row, completed=False):
    if "practitioners" in row and practitioners(
        state, row["data"]["tracks"], row["methods"], completed
    ) != row["practitioners"]:
        raise ValueError("Изменился допуск специалиста по методике. Пересмотрите назначение.")


def propose(data, state, team, handoff, methods, log):
    run = team.config.get("execution")
    plan.fields(
        data,
        ["tracks", "goal", "authority", "overhead", "alternatives", "reason"] + (["jobs", "wip"] if run else []),
        ["calculations", "assignments", "basis_refs", "questions"],
    )
    snapshot = workspace.basis(state.task)
    refs = data.setdefault("basis_refs", [])
    if has_project_facts(snapshot) and not refs:
        raise ValueError("Укажите точные версии оснований в basis_refs. Сверьте graph и memory.")
    snapshot.check(refs)
    for question in plan.items(data.get("questions", []), "questions", True):
        verification.question(question)
    for key in ("goal", "authority", "overhead", "alternatives", "reason"):
        text(data[key], key)
        verification.directive(data[key])
        verification.management_text(data[key])
        if verification.CLAIM.search(data[key].replace("ё", "е")):
            raise ValueError("Поместите решение заказчика в facts с цитатой и точной редакцией.")
    verification.instructions(data.get("assignments", []))
    sources = verification.facts(state.task, data["tracks"])
    assess(methods, data["tracks"], True)
    jobs = {}
    doc = None
    if run:
        doc = plan.current(state.task, team.config["audit"], handoff)
        if not doc:
            raise ValueError("Сначала соберите редакцию плана.")
        jobs = execution.prepare(doc, data, team, methods, state, active(log))
    return {
        "data": data,
        "practitioners": practitioners(state, data["tracks"], methods),
        "sources": sources,
        "jobs": jobs,
        "methods": {k: methods[k] for track in data["tracks"].values() for k in track["choice"]},
        "basis": digest([team.files, handoff]),
        "plan": digest(doc) if doc else None,
        "managers": leaders(state, team),
    }


def status(state, team, log, handoff):
    result = {
        "version": len(log),
        "phase": phase(log),
        "budget": state.ledger.status()["spent_by_task"].get(state.task.name, {}),
    }
    if active(log):
        result["proposal"] = active(log)["id"]
        result["basis_refs"] = active(log)["data"].get("basis_refs")
        if phase(log) in ("suspend", "revise"):
            return result
        row = None
        try:
            row = current(state.task, team, handoff, log, False)
            result.update(practitioners=row.get("practitioners", {}), method_context=log[-1]["digest"])
            verify_practitioners(state, row, completed=True)
            if row["jobs"]:
                result.update(execution.schedule(state, row, log))
                if phase(log) == "approve":
                    if result["closed"] < len(row["jobs"]) and leaders(state, team) != row["managers"]:
                        result["hold"] = "Изменились допуски руководителей."
                    audit.gate(state, team.config["audit"], handoff)
        except (ValueError, OSError) as error:
            if row is None:
                result.update(phase="stale", recorded_phase=phase(log))
            result["hold"] = str(error)
    return result


def run(api, state, team, args, require_handoff):
    if args.action == "recommend":
        return proportional.review(api, state, team, args)
    if args.action in proportional.ACTIONS:
        return proportional.run(api, state, args)
    if not team or not team.config.get("governance"):
        raise ValueError("Подключите компонент management_methods.")
    action, task = args.action, state.task
    log = read(task)
    if action == "history":
        return log
    if action == "portfolio":
        return execution.portfolio(api.STATE, require_handoff)
    methods = catalog(team.files)
    if action == "preview":
        row = active(log)
        if not row or phase(log) == "suspend":
            raise ValueError("Нет действующего предложения. Предыдущие редакции доступны через history.")
        current(state.task, team, require_handoff(state.task, team), log, False)
        return preview(row, row["methods"], phase(log))
    if action == "methods":
        return descriptions(methods)
    if action in ("assess", "question", "propose", "improve"):
        data = json.loads(teams.checked(args.file).read_text(encoding="utf-8"))
    if action == "question":
        message = verification.question(data)
        if verification.quantitative(message):
            raise ValueError("Включите вопрос с расчётом или числами в questions и запросите независимый пересчёт.")
        return message
    if action == "assess":
        verification.facts(task, data)
        verification.equations(data)
        return assess(methods, data)
    if action == "status":
        try:
            return status(state, team, log, require_handoff(task, team))
        except ValueError as error:
            result = {"version": len(log), "phase": phase(log), "hold": str(error)}
            if phase(log) in ("approve", "propose"):
                result.update(phase="stale", recorded_phase=phase(log))
            return result
    if args.base != len(log) or teams.checked(task / "result.md").exists():
        raise ValueError("Задача закрыта или изменилась версия журнала. Сверьте manage status.")
    event = {"action": action, "id": len(log) + 1, "parent": log[-1]["digest"] if log else None}
    if action == "suspend":
        if phase(log) not in ("propose", "approve"):
            raise ValueError("Нет действующего предложения или решения.")
        event.update(reason=text(args.reason, "причина"), proposal=active(log)["id"])
    else:
        handoff = require_handoff(task, team)
        if action == "propose":
            if phase(log) == "approve":
                raise ValueError("Сначала приостановите прежний порядок через suspend.")
            event.update(propose(data, state, team, handoff, methods, log))
            figures = verification.calculations(data.get("calculations", []))
            task_numbers = {key: verification.numbers(data[key]) for key in
                            ("goal", "authority", "overhead", "alternatives", "reason")}
            for i, question in enumerate(data.get("questions", [])):
                task_numbers[f"questions[{i}]"] = verification.numbers(
                    "\n".join(question[key] for key in ("proposal", "check", "stop", "question")))
            event["verification"] = verification.confirm(
                api.STATE, args, [event, [e["digest"] for e in state.ledger.events]],
                {"calculations": figures, "numbers": task_numbers,
                 "minutes": {k: j["minutes"] for k, j in event["jobs"].items()}},
                event["managers"]["MANAGE"]["agent"])
        else:
            row = current(state.task, team, handoff, log, action != "decide")
            if action != "step" or args.event != "block":
                verify_practitioners(state, row)
            if action == "decide":
                if phase(log) != "propose" or leaders(state, team) != row["managers"]:
                    raise ValueError("Проверьте редакцию и назначения руководителей.")
                event.update(
                    decision=args.decision, statement=text(args.statement, "слова заказчика"), proposal=row["id"]
                )
            elif action == "improve":
                event.update(execution.experiment(data, task))
                event["verification"] = verification.confirm(
                    api.STATE, args, event, {"delta": event["delta"]}, row["managers"]["MANAGE"]["agent"])
            else:
                if not row["jobs"]:
                    raise ValueError("Для графика нужен компонент execution.")
                audit.gate(state, team.config["audit"], handoff)
                if args.event != "block" and leaders(state, team) != row["managers"]:
                    raise ValueError("Проверьте допуски руководителей.")
                event.update(execution.transition(api.STATE, state, row, log, args))
                if args.event == "forecast":
                    event["verification"] = verification.confirm(
                        api.STATE, args, event, {"remaining": event["position"]["remaining"]},
                        row["managers"]["MANAGE"]["agent"])
                elif args.event == "submit":
                    node = execution.positions(row, log)[args.work]
                    event["position"]["verification"] = verification.document(
                        api.STATE, task, args, node["agent"], [event, node["grant"]])
                    position = event["position"]
                    if (position.get("check") and position["verification"] is None
                            and row["jobs"][args.work]["mode"] == "automatic"
                            and not state.req.profile.get("review_work")):
                        position["state"] = "accepted"
                elif args.for_review or args.review or args.prepared_by:
                    raise ValueError("Для step пересчёт нужен при forecast или submit.")
    event["at"] = plan.now()
    event["digest"] = digest(event)
    api.write_atomic(task / JOURNAL, plan.encode(log + [event]))
    if action == "propose":
        return {"proposal": event["id"], "phase": "propose", "jobs": len(event["jobs"])}
    return event


def gate(state, team, handoff, work=None, finish=None):
    """Защитить выдачу, приёмку и закрытие через штатные команды модуля."""
    if not team or not team.config.get("governance"):
        return
    controls = {"MANAGE", "STRATEGY"}
    if work:
        if work in team.config.get("handoff", {}).get("preparation", ()):
            return
        if not team.config.get("execution"):
            log = read(state.task)
            if work not in controls and active(log):
                verify_practitioners(state, current(state.task, team, handoff, log))
            return
        outlines = plan.read(state.task)["outlines"]
        if outlines and work in {c["work"] for c in outlines[-1]["chapters"]}:
            return
        if work in controls and not finish:
            return
    log = read(state.task)
    row = current(state.task, team, handoff, log)
    verify_practitioners(state, row, completed=not work or work in controls)
    if not work:
        for scope, owners in row.get("practitioners", {}).items():
            for name, author in owners.items():
                practice.check(state, row["methods"][name], scope, log[-1]["digest"], author=author)
    if not row["jobs"]:
        return
    audit.gate(state, team.config["audit"], handoff)
    schedule = execution.schedule(state, row, log)
    if not work or work in controls:
        if schedule["closed"] != len(row["jobs"]):
            raise ValueError("Сначала закройте все задания согласованного графика.")
        return
    if leaders(state, team) != row["managers"]:
        raise ValueError("Проверьте назначения руководителей.")
    node = schedule["jobs"].get(work)
    if not node or node["wait"] or node["state"] != ("accepted" if finish else "running"):
        raise ValueError("Проверьте график, зависимости и состояние через manage status.")
    job = row["jobs"][work]
    execution.binding(state, work, job, node)
    if finish:
        if finish.proof != node["proof"] or proof(state.task, finish.proof) != node["checksum"]:
            raise ValueError("Закройте задание по принятой версии результата.")
        return node.get("verification")
    print("Входные данные — " + job["inputs"])
    print("Приёмка — " + job["acceptance"])
    print("Остановка — " + job["stop"])
    methods = catalog(team.files)
    for key in row["data"]["tracks"][job["track"]]["choice"]:
        print(methods[key]["steps"], methods[key]["output"])
        if "practice" in methods[key]:
            package = methods[key]["practice"]
            print(package["limits"])
            print("Шаги —", ", ".join(step["id"] for step in package["steps"]))
            print("Инструкция — method", state.task.name, "show", key, "--step ИМЯ")


def preview(row, methods, status):
    data = row["data"]
    labels = {
        "propose": "На согласовании",
        "approve": "Согласовано",
        "revise": "На доработке",
        "suspend": "Приостановлено",
    }
    lines = [f"# Порядок работы · редакция {row['id']}", labels[status], ""]
    for key, title in (
        ("goal", "Цель"),
        ("authority", "Полномочия"),
        ("overhead", "Стоимость управления"),
        ("alternatives", "Варианты"),
        ("reason", "Обоснование"),
    ):
        lines.extend([f"## {title}", "", data[key], ""])
    for name, track in data["tracks"].items():
        lines.extend([f"## {name}", "", track["reason"], ""])
        for fact in track["facts"].values():
            if isinstance(fact, str):
                lines.append("- Требует проверки — " + fact)
            else:
                label = {"confirmed": "Подтверждено", "unknown": "Неизвестно", "decision": "Решение заказчика",
                         "absent": "Отсутствует", "conflict": "Противоречие"}[verification.fact_status(fact)]
                lines.append(f"- {label} — «{fact['quote']}» ({fact['source']})")
        for key in track["choice"]:
            item = methods[key]
            lines.extend(
                [
                    "",
                    f"### [{item['title']}]({item['source']}) · {item['version']}",
                    "",
                    item["steps"],
                    "",
                    "**Результат.** " + item["output"],
                    "",
                    "**Когда пересмотреть подход.** " + item["revisit"],
                ]
            )
        lines.append("")
    for item in data.get("calculations", []):
        lines.extend([f"**{item['name']}** · {item['formula']} = {item['value']} {item['unit']}", item["basis"], ""])
    for item in data.get("assignments", []):
        lines.extend([f"**{item['owner']}** · {item['action']} {item['object']} · {item['due']}",
                      "Источник — " + item["source"], "Приёмка — " + item["acceptance"],
                      "Остановка — " + item["stop"], ""])
    for item in data.get("questions", []):
        lines.extend(["## Вопрос заказчику", "", verification.question(item), ""])
    if data.get("basis_refs"):
        lines.extend(["## Основания", "", *("- " + ref for ref in data["basis_refs"]), ""])
    if row["jobs"]:
        lines.extend(
            [
                "## График",
                "",
                f"Одновременно можно назначить до {data['wip']} заданий.",
                "",
                "```mermaid",
                "flowchart TD",
            ]
        )
        names = {k: "job" + str(i) for i, k in enumerate(row["jobs"])}
        for key, job in row["jobs"].items():
            lines.append(f'    {names[key]}["{key} · {job["minutes"]} мин"]')
        for key, job in row["jobs"].items():
            lines.extend(f"    {names[parent]} --> {names[key]}" for parent in job["depends"])
        lines.extend(["```", ""])
        for key, job in row["jobs"].items():
            lines.append(f"- **{key}** {job['result']} Приоритет {job['priority']}.")
            if "control" in job:
                policy = job["control"]
                lines.append(f"Проверка — {job['mode']}. {policy['reason']}")
                if "check" in policy:
                    lines.append("Эталон — " + json.dumps(policy["check"], ensure_ascii=False))
    return "\n".join(lines)
