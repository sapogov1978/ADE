"""Кадровая заявка на новую экспертизу. Назначение проходит через обычную проверку обучения."""

import json
from types import SimpleNamespace

import teams
from . import editions, knowledge, practice, selection, staffing, verification
from .qualification import digest, text


def prepare(api, repo, task, rev, args):
    from . import registry, require_handoff

    team = teams.snapshot(task)
    if not team or team.config.get("staffing", {}).get("service") != args.issuer:
        raise ValueError("Разработку экспертизы запрашивает кадровая служба этой команды.")
    if teams.checked(task / "result.md").exists():
        raise ValueError("Задача уже завершена.")
    state = registry(repo, task, rev)
    state.select(args.work)
    works = [args.work]
    if peer := state.req.profile.get("review_work"):
        works.append(peer)
    for work in works:
        require_handoff(task, team, work)
    options = SimpleNamespace(works=works, issuer=args.issuer, apply=None)
    report = selection.match(api, repo, rev, state, team, options)
    row = next((r for r in report["development"] if r["work"] == args.work
                and r["employee"] == args.employee), None)
    if not row or row["next"] != "develop":
        raise ValueError("Проверьте staff match. Нужен открытый пробел без готовой экспертизы и разрешённое обучение.")
    member = staffing.Roster(task, team).people[args.employee]
    state.directory.check(args.employee, member["digest"])
    actors = knowledge.service(api, repo, args.service_task, args.auto)
    if any(a["agent"].casefold() == args.employee.casefold() for a in actors.values()):
        raise ValueError("Кандидат не может создавать или проверять собственную экспертизу.")
    if not args.auto and any(a["runtime"] for a in actors.values()):
        raise ValueError("Для назначенных сред используйте --auto с локальными исполнителями без инструментов.")
    state.select(args.work)
    criteria = {key: state.req.expand(key, level)[2] for key, level in row["missing"].items()}
    packet = dict(task=task.name, work=args.work, role=row["role"], missing=row["missing"],
                  result=state.req.profile["result"], criteria=criteria)
    packet["request"] = digest([packet, args.employee, actors, report["revision"]])
    return packet, actors


def proposal(api, packet, author, data):
    practice.exact(data, ("request", "name", "description", "instructions", "limits", "example", "counterexample"))
    if data["request"] != packet["request"]:
        raise ValueError("Изменились основания подбора или состав методологической службы.")
    for key, value in data.items():
        text(value, key)
    if data["example"].strip().casefold() == data["counterexample"].strip().casefold():
        raise ValueError("Нужны разные примеры применения и отказа.")
    name = text(data["name"], "name", teams.NAME)
    instructions = "\n".join([data["instructions"], data["limits"], data["example"], data["counterexample"]])
    verification.equations(instructions)
    topic = dict(name=name, description=data["description"], develops=sorted(packet["missing"]),
                 instructions={packet["role"]: instructions})
    raw = "".join(k + " = " + editions.encode(value) + "\n" for k, value in topic.items())
    if api.parse_expertise(name, raw) != topic:
        raise ValueError("Проверьте содержание экспертизы.")
    draft = dict(author=author, proposal=data, expertise=raw)
    return dict(**draft, revision=digest(draft))


def install(api, repo, task, rev, args, packet, record):
    """Открыть отдельную заявку. До staff check действуют прежние инструкции."""
    team = teams.snapshot(task)
    roster = staffing.Roster(task, team)
    roles, topics = api.current_catalog(repo, rev, task)
    draft = record["draft"]
    name, raw = draft["proposal"]["name"], draft["expertise"]
    if name in topics or name in api.current_catalog(repo, api.revision(repo))[1]:
        raise ValueError("Экспертиза уже существует. Выберите новое имя или пересмотрите подбор.")
    extra = api.project_extensions(task)
    extra["expertise"][name] = raw
    method = api.method_for(api.extension_catalog("expertise", extra), packet["role"], name)
    number, item = roster.propose(
        roles, lambda *_: method, employee=args.employee, change="training", role=packet["role"],
        stage=args.work, goal=packet["result"], reason="Заключение методологической службы " + draft["revision"],
        expertise=name, test=text(args.test, "test"))
    item["development"] = record
    folder = teams.checked(api.STATE / "extensions")
    folder.mkdir(exist_ok=True)
    target = teams.checked(folder / (name + ".expertise"))
    # Не оставляем незавершённую установку при ошибке записи заявки.
    snapshot = teams.checked(task / "extensions.json")
    previous = snapshot.read_text(encoding="utf-8") if snapshot.exists() else None
    output = target.open("x", encoding="utf-8")
    try:
        with output:
            output.write(raw)
        api.save_extensions(task, extra)
        try:
            api.write_atomic(roster.path, json.dumps(roster.log, ensure_ascii=False, indent=2) + "\n")
        except OSError:
            if previous is None:
                snapshot.unlink(missing_ok=True)
            else:
                api.write_atomic(snapshot, previous)
            raise
    except OSError:
        target.unlink(missing_ok=True)
        raise
    return dict(status=item["status"], training=number, name=name, revision=draft["revision"])


def run(api, repo, task, rev, args):
    if args.auto and (args.proposal or args.review or not args.test):
        raise ValueError("Для --auto нужен отдельный --test. Не передавайте готовые ответы.")
    if args.review and not args.proposal:
        raise ValueError("Приложите исходное предложение через --proposal.")
    if args.auto:
        text(args.test, "test")
    with api.assignment_lock(api.STATE, "project.lock"), api.assignment_lock(task):
        packet, actors = prepare(api, repo, task, rev, args)
    context = dict(action="create_expertise", gap=packet)
    receipts = []
    for work, path in ((knowledge.AUTHOR, args.proposal), (knowledge.CHECK, args.review)):
        actor = actors[work]
        if args.auto:
            launch = SimpleNamespace(task=actor["task"], work=work, trial=None, runtime=actor["runtime"],
                                     role=actor["role"])
            binding = {k: actor[k] for k in ("agent", "admission", "work")}
            reply = api.execute(repo, launch, json.dumps(context, ensure_ascii=False), expected=binding)
            data = json.loads(reply["result"], object_pairs_hook=api.unique_fields)
            receipts.append(reply["id"])
        elif path:
            data = json.loads(teams.checked(path).read_text(encoding="utf-8"), object_pairs_hook=api.unique_fields)
        else:
            return dict(status="author" if work == knowledge.AUTHOR else "review", actor=actor, context=context)
        if work == knowledge.AUTHOR:
            draft = proposal(api, packet, actor, data)
            context = dict(action="check_expertise", gap=packet, draft=draft)
        else:
            editions.check(draft, data)
    record = dict(gap=packet, draft=draft, reviewer=actors[knowledge.CHECK], review=data, receipts=receipts)
    with api.assignment_lock(api.STATE, "project.lock"), api.assignment_lock(task):
        if prepare(api, repo, task, rev, args) != (packet, actors):
            raise ValueError("Основания изменились. Повторите подбор и проверку.")
        if data["decision"] == "reject":
            return dict(status="rejected", record=record)
        return install(api, repo, task, rev, args, packet, record)
