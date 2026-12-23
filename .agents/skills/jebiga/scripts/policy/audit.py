"""Независимое заключение по редакции документа. Правило включается командой."""

import json
from argparse import Namespace
from contextlib import redirect_stdout
from io import StringIO

import runtime

import teams

from . import plan
from .budget import amount
from .qualification import IDENT, Requirements, digest, proof, read_definition, text


def commands(parser):
    cmd = parser.add_parser("audit", help="Независимая проверка документов задачи")
    cmd.add_argument("task")
    actions = cmd.add_subparsers(dest="action", required=True)
    start = actions.add_parser("open")
    start.add_argument("kind", choices=("interim", "final", "requested"))
    start.add_argument("document", help="Текстовый документ внутри задачи")
    start.add_argument("--author", action="append", required=True)
    start.add_argument("--source", action="append", required=True)
    start.add_argument("--auditor", required=True, help="Идентификатор назначенного сотрудника")
    start.add_argument("--basis", required=True, help="Основание выбора модели и размера контекста")
    actions.add_parser("show")
    actions.add_parser("history")
    actions.add_parser("run").add_argument("revision", type=int)
    decision = actions.add_parser("decide")
    decision.add_argument("revision", type=int)
    decision.add_argument("outcome", choices=("revise", "approve", "proceed"))
    decision.add_argument("--statement", required=True, help="Прямое решение заказчика")
    decision.add_argument("--accept-risks", action="store_true")
    decision.add_argument(
        "--correction-work", action="append", default=[], help="Номер задания на доработку этой редакции"
    )


def validate(config, entry, members):
    rule = config["audit"]
    if (
        not isinstance(rule, dict)
        or rule.keys() != {"work", "role", "profile", "catalog", "plan"}
        or not config.get("qualification_required")
        or not config.get("staffing", {}).get("employee_required")
    ):
        raise ValueError(
            "Для audit укажите work, role, profile, catalog, plan и включите проверку сотрудников."
        )
    role = teams.field(rule, "role", teams.ROLE)
    work = teams.field(rule, "work", IDENT)
    if role in [entry, *members, config["staffing"]["service"]] or work in config.get("handoff", {}).get(
        "preparation", ()
    ):
        raise ValueError("Для аудита нужны отдельная роль и отдельное задание.")
    for key in ("profile", "catalog"):
        if not teams.relative(rule[key]).startswith("methods/"):
            raise ValueError("Профиль и каталог аудита должны входить в методы команды.")
    teams.relative(rule["plan"])


def materials(task, files):
    result = {}
    for name in files:
        if name in result or name in {"qualifications.json", "result.md"} or name.startswith("runs/"):
            raise ValueError("Укажите разные документы и основания вне служебного журнала.")
        body = teams.read_file(task, name)
        if not body.strip():
            raise ValueError(f"Нет текста в {name}.")
        result[name] = body
    return result


def reviews(state, rule):
    """Отчёт хранится рядом с допуском. Повторный аудит не стирает прежние выводы."""
    history = {}
    for event in state.log:
        if event["work"] != rule["work"]:
            continue
        rev = event["revision"]
        if event["action"] == "define":
            if "audit" not in event:
                raise ValueError("Для аудита нужен профиль из audit open.")
            history[rev] = dict(revision=rev, **event["audit"], decisions=[])
        elif event["action"] == "finish":
            history[rev].update(
                report=event["report"],
                receipt=event["proof"],
                checksum=event["checksum"],
                reservation=event["reservation"],
            )
        elif event["action"] == "audit_decision":
            history[rev]["decisions"].append(event["decision"])
    return list(history.values())


def current(task, review):
    if review.get("receipt") and proof(task, review["receipt"]) != review["checksum"]:
        raise ValueError("Запись запуска аудитора изменилась. Нужна повторная проверка.")
    if any(proof(task, f) != checksum for f, checksum in review["files"].items()):
        raise ValueError("Документ или источник изменился. Проведите повторный аудит.")


def gate(state, rule, handoff, work=None):
    history = reviews(state, rule)
    latest = {(r["kind"], r["document"]): r for r in history}
    managed = plan.read(state.task)
    preparing = managed["outlines"] and work in {p["work"] for p in managed["outlines"][-1]["chapters"]}
    if managed["outlines"] and not managed["editions"] and not preparing:
        raise ValueError("Согласуйте главы и соберите редакцию через plan build.")
    has_plan = bool(managed["editions"]) or teams.checked(state.task / rule["plan"]).exists()
    if has_plan and not preparing and ("final", rule["plan"]) not in latest:
        raise ValueError("До исполнения бизнес-плана требуется итоговый аудит.")
    for row in latest.values():
        if row["handoff"] != handoff:
            raise ValueError("Согласованная редакция изменилась. Повторите проверку.")
        last = row["decisions"][-1] if row["decisions"] else {}
        outcome = last.get("outcome")
        if (
            work
            and outcome == "revise"
            and work in last["corrections"]
            and state.profiles[work]["digest"] == last["corrections"][work]
        ):
            if proof(state.task, row["receipt"]) != row["checksum"]:
                raise ValueError("Изменилось заключение аудитора.")
            continue
        if row["kind"] == "final":
            plan.current(state.task, rule, handoff)
        current(state.task, row)
        if row["kind"] == "final" and outcome != "proceed":
            raise ValueError("Для реализации требуется прямое поручение заказчика по итоговому аудиту.")
        if outcome not in ("approve", "proceed"):
            raise ValueError("Проверьте заключение и решение заказчика через audit show.")


def start(state, team, rule, args, handoff):
    task, work = state.task, rule["work"]
    if args.kind == "final" and args.document != rule["plan"]:
        raise ValueError("Для итоговой проверки укажите " + rule["plan"])
    if state.ledger.work_reserve(task.name, work):
        raise ValueError("Сначала закройте резерв прошлой проверки.")
    for name in ("profile", "catalog"):
        if rule[name] not in team.files:
            raise ValueError("В сценарии нет файла " + rule[name])
    profile, catalog = read_definition(task / "team" / rule["profile"], task / "team" / rule["catalog"])
    if profile.get("role") != rule["role"] or profile["task"] != work:
        raise ValueError("Проверьте соответствие роли и задания настройкам audit.")
    employee = state.directory.check(text(args.auditor, "auditor", IDENT))
    authors = {text(v, "author", IDENT) for v in args.author}
    authors.update(e["agent"] for e in state.log if e["action"] == "admit" and e["work"] != work)
    authors.update(profile.get("independent_of", ()))
    if employee["agent"].casefold() in {a.casefold() for a in authors}:
        raise ValueError("Исполнитель или автор документа не может проверять собственную работу.")
    if employee["role"] != rule["role"] or not state.identity(rule["role"], args.auditor)["member"]:
        raise ValueError("Назначьте независимого аудитора по правилам команды.")
    if not employee.get("runtime") or not (employee.get("cost") or "").strip():
        raise ValueError("Укажите модель и стоимость работы аудитора в профиле сотрудника.")
    if not set(profile.get("access", ())) <= set(employee["access"]):
        raise ValueError("Подтвердите класс модели и доступ сотрудника по профилю задания.")
    files = [teams.relative(name) for name in [args.document, *args.source]]
    materials(task, files)
    review = dict(
        handoff=handoff,
        kind=args.kind,
        document=args.document,
        authors=sorted(authors),
        auditor=args.auditor,
        files={name: proof(task, name) for name in files},
        basis=text(args.basis, "basis"),
        model=employee["runtime"]["model"],
        runtime=employee["runtime"]["name"],
    )
    profile.update(independent_of=sorted(authors), decision=digest(review))
    requirements = Requirements(profile, catalog)
    if requirements.errors:
        raise ValueError("Проверьте обязательные компетенции аудита.")
    rev = state.profiles.get(work, {}).get("revision", 0) + 1
    state.profiles[work] = state.event(
        "define", work, revision=rev, profile=profile, catalog=catalog, audit=review
    )
    state.select(work)
    actor = state.candidate(
        Namespace(
            agent=args.auditor,
            basis=review["basis"],
            role=None,
            access=[],
            availability=None,
            runtime=None,
            cost=None,
        )
    )
    state.check_runtime(actor)
    return dict(work=work, revision=rev, candidate=actor["id"], **review, **requirements.report())


def check_report(raw, files):
    try:
        report = json.loads(raw)
    except json.JSONDecodeError as error:
        raise ValueError("Аудитор не вернул заключение в JSON.") from error
    if (
        not isinstance(report, dict)
        or report.keys() != {"verdict", "summary", "findings"}
        or report["verdict"] not in ("ready", "revise", "stop")
        or not isinstance(report["findings"], list)
    ):
        raise ValueError("Проверьте поля verdict, summary и findings заключения.")
    text(report["summary"], "summary")
    if report["verdict"] != "ready" and not report["findings"]:
        raise ValueError("Нужны обоснования отрицательного заключения.")
    for issue in report["findings"]:
        if (
            not isinstance(issue, dict)
            or issue.keys() != {"severity", "source", "locator", "finding", "impact", "recommendation"}
            or issue["severity"] not in ("critical", "major", "minor", "advice")
            or text(issue["source"], "source") not in files
        ):
            raise ValueError("Проверьте уровень, основание и поля замечания.")
        for key in ("locator", "finding", "impact", "recommendation"):
            text(issue[key], key)
    return report


def decide(state, rule, review, args):
    current(state.task, review)
    report = review.get("report")
    if not report:
        raise ValueError("Сначала получите заключение аудитора.")
    risk = report["verdict"] != "ready" or any(
        f["severity"] in ("critical", "major") for f in report["findings"]
    )
    if risk and args.outcome != "revise" and not args.accept_risks:
        raise ValueError("Зафиксируйте прямое решение заказчика о принятии рисков.")
    if args.outcome == "revise" and args.accept_risks:
        raise ValueError("Уточните решение заказчика о доработке.")
    corrections = {}
    for work in args.correction_work:
        definition = state.profiles.get(work)
        if (
            args.outcome != "revise"
            or not definition
            or work == rule["work"]
            or definition["id"] <= state.profiles[rule["work"]]["id"]
        ):
            raise ValueError("Составьте отдельное задание на исправление текущей редакции.")
        corrections[work] = definition["digest"]
    decision = dict(
        outcome=args.outcome,
        statement=text(args.statement, "statement"),
        accepted_risks=args.accept_risks,
        report=digest(report),
        files=review["files"],
        corrections=corrections,
    )
    return state.event("audit_decision", rule["work"], revision=args.revision, decision=decision)


def prepare(api, repo, state, rev, rule, review):
    task, work = state.task, rule["work"]
    state.select(work)
    if state.finished:
        raise ValueError("Заключение уже сохранено. Для новой проверки используйте audit open.")
    grant = state.authorized()
    if grant["agent"] != review["auditor"] or grant["role"] != rule["role"]:
        raise ValueError("Допуск выдан другому сотруднику.")
    reserve = state.ledger.require_funding(task.name, work, grant)
    if not reserve or not any(amount(v) > 0 for v in state.ledger.active[reserve]["ceiling"].values()):
        raise ValueError("Оформите отдельную смету и резерв аудита.")
    current(task, review)
    config, source = runtime.read_profile(api.STATE, review["runtime"])
    if config != grant["runtime"]:
        raise ValueError("Для аудита требуется исходная модель из допуска.")
    instructions = StringIO()
    with redirect_stdout(instructions):
        api.agent_brief(repo, task, rev, grant["role"], subject=grant["agent"])
        api.show_language()
        print(state.req.profile["result"])
        print(
            "Верните только JSON с полями verdict (ready, revise или stop), summary и findings. "
            "Каждый элемент массива findings содержит строки severity (critical, major, minor или advice), "
            "source (точное имя из files), locator, finding, impact и recommendation. "
            "Обоснуйте отрицательный вывод. Отсутствие замечаний обозначьте пустым массивом."
        )
    previous = [
        r["report"] for r in reviews(state, rule) if r.get("report") and r["document"] == review["document"]
    ]
    context = dict(
        kind=review["kind"],
        document=review["document"],
        files=materials(task, review["files"]),
        previous=previous[-1:] if previous else [],
    )
    binding = dict(
        purpose="work",
        work=work,
        revision=state.rev,
        agent=grant["agent"],
        admission=grant["id"],
        candidate=grant["candidate"],
        reservation=reserve,
        employee_version=grant["employee_version"],
        review=digest(review),
    )
    return dict(
        task=task,
        role=grant["role"],
        config=config,
        source=source,
        instructions=instructions.getvalue(),
        context=json.dumps(context, ensure_ascii=False),
        binding=binding,
    )


def finish(state, rule, review, receipt):
    path = "runs/" + receipt["id"] + ".json"
    if json.loads(teams.read_file(state.task, path)) != receipt:
        raise ValueError("Результат запуска изменён.")
    report = check_report(receipt["result"], review["files"])
    binding = receipt["binding"]
    return state.event(
        "finish",
        rule["work"],
        revision=state.rev,
        admission=binding["admission"],
        reservation=binding["reservation"],
        proof=path,
        checksum=proof(state.task, path),
        reason="Заключение аудитора передано заказчику",
        report=report,
    )


def run(api, registry, require_handoff, repo, task, rev, args):
    def load():
        team = teams.snapshot(task)
        rule = team.config.get("audit") if team else None
        if not rule:
            raise ValueError("Команда не подключила аудит.")
        state = registry(repo, task, rev)
        history = reviews(state, rule)
        if args.action not in ("show", "history"):
            if teams.checked(task / "result.md").exists():
                raise ValueError("Задача завершена.")
            handoff = require_handoff(task, team, rule["work"])
            if args.action == "open" and args.kind == "final":
                doc = plan.current(task, rule, handoff)
                if doc:
                    args.author.extend(row["author"] for row in doc["chapters"])
            if args.action != "open":
                if not history or history[-1]["revision"] != args.revision:
                    raise ValueError("Укажите текущую редакцию проверки из audit show.")
                if history[-1]["kind"] == "final":
                    plan.current(task, rule, handoff)
                if handoff != history[-1]["handoff"]:
                    raise ValueError("Согласованная редакция изменилась. Повторите проверку.")
        else:
            handoff = None
        return team, rule, state, history, handoff

    def save(state):
        api.write_atomic(
            task / "qualifications.json", json.dumps(state.log, ensure_ascii=False, indent=2) + "\n"
        )

    with api.assignment_lock(api.STATE, "project.lock"), api.assignment_lock(task):
        team, rule, state, history, handoff = load()
        if args.action == "history":
            return history
        if args.action == "show":
            try:
                gate(state, rule, require_handoff(task, team, rule["work"]))
                reason = None
            except (ValueError, OSError) as error:
                reason = str(error)
            return dict(latest=history[-1] if history else None, blocked=reason)
        if args.action == "open":
            result = start(state, team, rule, args, handoff)
        elif args.action == "decide":
            result = decide(state, rule, history[-1], args)
        else:
            request = prepare(api, repo, state, rev, rule, history[-1])
            runtime.verify(api.STATE, request["config"], request["source"])
        if args.action != "run":
            save(state)
            return result

    # Во время сетевого запроса не удерживаем общую блокировку проекта.
    receipt = runtime.dispatch(**request)
    with api.assignment_lock(api.STATE, "project.lock", timeout=5), api.assignment_lock(task, timeout=5):
        team, rule, state, history, handoff = load()
        if prepare(api, repo, state, rev, rule, history[-1]) != request:
            raise ValueError("Во время проверки изменилось назначение, резерв или содержание задания.")
        result = finish(state, rule, history[-1], receipt)
        save(state)
        return result
