"""Локальная служба актуализации. Работа с сетью и моделями требует явного включения."""

from collections import Counter
from datetime import datetime, timedelta, timezone
import json
from pathlib import Path
from types import SimpleNamespace
import tomllib

import runtime
import teams
import workspace
from . import compose, editions, monitor, portfolio, practice, staffing
from .qualification import digest

AUTHOR, CHECK = "METHOD_AUTHOR", "METHOD_CHECK"
PROFILES = {AUTHOR: "methods/methodology/author.toml", CHECK: "methods/methodology/review.toml"}


def commands(parser):
    cmd = parser.add_parser("knowledge", help="Сверить источники и проверить редакции методик")
    actions = cmd.add_subparsers(dest="action", required=True)
    subscribe = actions.add_parser("subscribe", help="Получать уведомления из общего каталога")
    subscribe.add_argument("source", type=Path)
    subscribe.add_argument("--name", required=True)
    for action in ("status", "sync", "disable", "unsubscribe", "dispatch"):
        actions.add_parser(action)
    scan = actions.add_parser("scan")
    scan.add_argument("--from", dest="folder", type=Path)
    enable = actions.add_parser("enable", help="Повторять сверку при context")
    enable.add_argument("--service", help="Разрешить автоматическую обработку одной пары за сверку")
    enable.add_argument("--trials", metavar="TASK", help="Запускать повторные испытания в указанной задаче")
    actions.add_parser("brief").add_argument("name")
    actions.add_parser("qualifications", help="Сверить допуски и версии методик").add_argument("task")
    withdraw = actions.add_parser("withdraw", help="Отозвать устаревший черновик")
    withdraw.add_argument("name")
    withdraw.add_argument("--revision", required=True)
    withdraw.add_argument("--reason", required=True)
    for action in ("submit", "review", "process"):
        sub = actions.add_parser(action)
        sub.add_argument("task")
        sub.add_argument("name")
        if action != "process":
            sub.add_argument("file", type=Path)


def catalog(api, repo, folder):
    keys, read = compose.source(api, repo, api.revision(repo), folder)
    files = {}
    anchors = {}
    for path in keys:
        if path.count("/") == 1 and path.endswith("/component.toml"):
            part = path.split("/")[0]
            for file in teams.strings(compose.describe(read, part), "methods"):
                if file == "methods/interview/sources.json":
                    anchors = json.loads(read(part + "/" + file))
                if file.endswith((".methodology", ".expertise")):
                    key = part + "/" + teams.relative(file)
                    files[key] = read(key)
    local = teams.checked(api.STATE / "extensions")
    for path in local.glob("*.methodology"):
        files["local/" + path.name] = teams.read_file(local, path.name)
    library = practice.catalog(files)
    if not library:
        raise ValueError("Нет пакетов. Укажите каталог компонентов через --from.")
    return library, anchors


def service(api, repo, task_id, automatic=False):
    from . import registry, require_handoff
    task, rev = api.open_task(task_id)
    if teams.checked(task / "result.md").exists():
        raise ValueError("Задача методологической службы закрыта.")
    team = teams.snapshot(task)
    if not team or not team.config.get("staffing") or not set(PROFILES.values()) <= team.files.keys():
        raise ValueError("Нужна команда с компонентом methodology и кадровой службой.")
    state = registry(repo, task, rev)
    actors = {}
    for work, path in PROFILES.items():
        require_handoff(task, team, work)
        state.select(work)
        state.check_basis()
        grant = state.authorized()
        profile = tomllib.loads(team.files[path])
        if (state.finished or grant["role"] != profile["role"] or not grant.get("employee_version")
                or any(state.req.required.get(k, 0) < level for k, level in profile["required"].items())):
            raise ValueError("Проверьте квалификацию и назначение для " + work)
        state.ledger.require_funding(task.name, work, grant)
        config = grant["runtime"]
        if automatic and (not config or config["delivery"] != "local" or config["tools"]):
            raise ValueError("Для автоматического разбора нужны локальные среды без инструментов.")
        actors[work] = dict(task=task_id, work=work, agent=grant["agent"], admission=grant["id"],
                            role=grant["role"], runtime=config["name"] if config else None, grant=grant["digest"])
    if actors[AUTHOR]["agent"].casefold() == actors[CHECK]["agent"].casefold():
        raise ValueError("Автор и проверяющий должны быть разными сотрудниками.")
    return actors


def pending(folder, library):
    records = editions.history(folder)
    baseline = monitor.read(folder, "baseline.json", {})
    report = monitor.read(folder, "report.json", {})
    drafts = monitor.read(folder, "drafts.json", {})
    now = datetime.now(timezone.utc)
    for name, original in sorted(library.items()):
        item, accepted = editions.resolve(original, records)
        for url in monitor.links({name: item}):
            row = report.get(url, {})
            before = accepted.get(url, baseline.get(url))
            after = row.get("digest") or row.get("pending")
            info = dict(name=name, url=url, before=before, after=after, base=digest(item))
            event = digest(info)
            age = now - datetime.fromisoformat(row["checked"]) if row.get("checked") else timedelta.max
            if row.get("status") == "unavailable":
                status = "unavailable"
            elif not timedelta(0) <= age < timedelta(days=7):
                status = "expired"
            elif not before or not after:
                status = "missing"
            elif before == after:
                continue
            else:
                status = "review" if event in drafts else "analysis"
            yield dict(**info, event=event, status=status, checked=row.get("checked"), error=row.get("error"))


def brief(folder, library, name):
    changes = [e for e in pending(folder, library) if e["name"] == name and e["status"] in ("analysis", "review")]
    if not changes:
        raise ValueError("Нет подтверждённого изменения. Проверьте knowledge status и обновите сверку.")
    for row in sorted(changes, key=lambda e: e["status"] != "review"):
        diff = monitor.changes(folder, row["before"], row["after"])
        if diff or row["status"] == "review":
            break
    item, _ = editions.resolve(library[name], editions.history(folder))
    draft = monitor.read(folder, "drafts.json", {}).get(row["event"])
    return dict(**row, package=item, diff=diff, manual=not diff, draft=draft,
                editable=sorted(editions.fields(item)))


def publish(api, folder, record):
    item = record["draft"]["candidate"]
    if not item:
        return
    directory = teams.checked(folder / "editions")
    directory.mkdir(exist_ok=True)
    name = item["name"]
    filename = f"{name}-{item['version']}-{digest(item)[:12]}"
    suffix = ".methodology" if "family" in item else ".expertise"
    api.write_atomic(directory / (filename + suffix), editions.render(item))
    api.write_atomic(directory / (filename + ".md"), editions.guide(item, record))
    key = "method." + name
    with workspace.database(api.STATE, write=True) as db:
        prev = workspace.latest(db, "project").get("project:" + key, {})
        args = SimpleNamespace(action="put", scope="project", name=key, kind="method", source=record["url"],
                               base=prev.get("version", 0), author=record["reviewer"]["agent"],
                               depends=[], clear_dependencies=False)
        body = json.dumps(dict(version=item["version"], revision=record["draft"]["revision"],
                               guide="method-watch/editions/" + filename + ".md",
                               reason=record["review"]["reason"]), ensure_ascii=False)
        if prev:
            if prev["kind"] != "method":
                raise ValueError("Имя в памяти занято — " + key)
            head = workspace.memory(db, SimpleNamespace(**{**vars(args), "action": "get"}, version=None), "")
            if head["body"] == body:
                return
        workspace.memory(db, args, body)


def accept(api, folder, info, actors, data, receipt=None):
    drafts = monitor.read(folder, "drafts.json", {})
    event, draft = info["event"], info["draft"]
    if not draft:
        draft = editions.propose(event, info["package"], info["diff"], data,
                                 dict(actors[AUTHOR], receipt=receipt, round=len(editions.history(folder)) + 1))
        drafts[event] = draft
        runtime.save(folder / "drafts.json", drafts)
        return dict(status="review", revision=draft["revision"])
    if draft["proposal"]["event"] != event or any(draft["author"].get(k) != value for k, value in actors[AUTHOR].items()):
        raise ValueError("Изменился допуск автора. Подготовьте новую редакцию.")
    editions.check(draft, data)
    record = {k: info[k] for k in ("name", "base", "url", "before", "after", "checked", "manual", "draft")}
    record.update(reviewer=dict(actors[CHECK], receipt=receipt), review=data, decided=runtime.now())
    if data["decision"] == "approve":
        publish(api, folder, record)
    editions.append(folder, record)
    drafts.pop(event, None)
    runtime.save(folder / "drafts.json", drafts)
    return dict(status=data["decision"], revision=draft["revision"], method=record["name"])


def process(api, repo, folder, library, name, actors):
    outputs = []
    for work in (AUTHOR, CHECK):
        info = brief(folder, library, name)
        if work == AUTHOR and info["draft"]:
            continue
        if info["manual"]:
            raise ValueError("Нет полного сравнения. Методолог должен сверить материалы вручную.")
        actor = actors[work]
        args = SimpleNamespace(task=actor["task"], work=work, trial=None, runtime=actor["runtime"], role=actor["role"])
        binding = {k: actor[k] for k in ("agent", "admission", "work")}
        response = api.execute(repo, args, json.dumps(info, ensure_ascii=False), expected=binding)
        data = json.loads(response["result"])
        with api.assignment_lock(api.STATE, "project.lock"):
            if actors != service(api, repo, actor["task"], True):
                raise ValueError("Изменился допуск. Повторите проверку.")
            current = brief(folder, library, name)
            if current != info:
                raise ValueError("Изменились исходные материалы. Повторите сверку.")
            outputs.append(accept(api, folder, info, actors, data, response["id"]))
    return outputs


def exam(api, state, agent):
    updates = {digest(item): item for r in editions.history(api.STATE / "method-watch")
               if r["review"]["decision"] == "approve" and (item := r["draft"]["candidate"])}
    missing = state.trial_criteria(state.candidates[agent])
    tests = [updates[v] for k, v in state.req.profile.get("conditions", {}).items()
             if v in updates and updates[v]["practice"]["skill"] == k and k in state.req.required and k in missing]
    if not tests:
        return None, None
    material = "\n\n".join(f"{item['name']} · {item['version']}\n{item['trial']}" for item in tests)
    return "method-case-" + digest([state.work, state.rev, agent, material]) + ".md", material


def examine(api, state, team, agent):
    if not state.service or not team or not state.req.profile.get("conditions"):
        return
    if staffing.Roster(state.task, team).modes["qualification_update"] != "automatic":
        return
    state.select(state.work)
    file, material = exam(api, state, agent)
    if not file:
        return
    if not state.identity(state.candidates[agent]["role"], agent)["member"]:
        return
    api.write_atomic(state.task / file, material + "\n")
    state.issue(agent, file)


def trial_permission(task):
    team = teams.snapshot(task)
    if (teams.checked(task / "result.md").exists() or not team or "staffing" not in team.config
            or staffing.Roster(task, team).modes["qualification_update"] != "automatic"):
        raise ValueError("Для автоматического испытания нужна открытая задача с разрешением qualification_update.")


def run_trial(api, repo, folder, task_id):
    from . import registry
    task, rev = api.open_task(task_id)
    trial_permission(task)
    state = registry(repo, task, rev)
    results = monitor.read(folder, "trials.json", {})
    for work in state.profiles:
        state.select(work)
        if state.finished or state.admission or not state.req.profile.get("conditions"):
            continue
        for agent, actor in state.candidates.items():
            config = actor.get("runtime")
            if not config or config["delivery"] != "local" or config["tools"] or not actor.get("employee"):
                continue
            file, material = exam(api, state, agent)
            if not file:
                continue
            try:
                issue = state.issued(actor)
            except ValueError:
                continue
            if issue["case"] != file or issue["digest"] in results:
                continue
            state.ledger.require_overhead(task.name, f"trial.{actor['id']}")
            args = SimpleNamespace(task=task_id, work=work, trial=agent, runtime=config["name"],
                                   role=actor["role"], method_test=True)
            row = dict(task=task_id, work=work, agent=agent, status="started", time=runtime.now())
            results[issue["digest"]] = row
            runtime.save(folder / "trials.json", results)
            try:
                response = api.execute(repo, args, material, expected=state.binding(actor))
                row.update(status="awaiting_hr", receipt=response["id"])
            except (OSError, ValueError) as error:
                row.update(status="failed", error=str(error)[:240])
            runtime.save(folder / "trials.json", results)
            return


def alert(api, task, team):
    try:
        service_name = team.config["staffing"]["service"]
        workspace.delivery(api.STATE, task.name, service_name)
        for item in portfolio.received(api.STATE, task, team).values():
            print(f"Общий каталог · {item['name']} · {item['current']} → {item['available']}. {item['action']}")
        updates = portfolio.impact(task, team, editions.history(api.STATE / "method-watch"))
    except (OSError, ValueError) as error:
        print(f"Проверьте журнал обновлений. Снимок задачи сохранён. {error}")
        return
    for item in updates:
        if item["work"]:
            print(f"Кадровая служба · {item['name']} · {item['current']} → {item['available']} · "
                  f"{', '.join(item['work'])} · {item['mode']}. Проверьте влияние и повторный допуск в новой задаче.")


def status(api, folder, library, send=False):
    records = editions.history(folder)
    issues = list(pending(folder, library))
    for issue in issues:
        if issue["status"] in ("analysis", "review"):
            issue["manual"] = not monitor.changes(folder, issue["before"], issue["after"])
    projects = portfolio.assess(api, folder, records, issues, send)
    affected = [row for row in projects["local"]["affected"] if "trial" in row]
    settings = monitor.read(folder, "settings.json", {})
    report = monitor.read(folder, "report.json", {})
    return dict(methods=len(library), sources=len(monitor.links(library)),
                platform=portfolio.platform(library, records, issues), projects=projects,
                subscription=monitor.read(folder, "subscription.json", {}).get("name"),
                source_counts=dict(Counter(report.get(url, {}).get("status", "unknown") for url in monitor.links(library))),
                enabled=bool(settings), service=settings.get("task"), trial_task=settings.get("trials"),
                trials=monitor.read(folder, "trials.json", {}), counts=dict(Counter(e["status"] for e in issues)),
                issues=issues, decisions=len(records), affected=affected, attempts=monitor.read(folder, "attempts.json", {}))


def sync(api, repo, folder, library, settings):
    monitor.watch(library, folder, force=False)
    if settings.get("trials"):
        run_trial(api, repo, folder, settings["trials"])
    actors = settings.get("actors")
    attempts = monitor.read(folder, "attempts.json", {})
    if not actors:
        return
    for change in pending(folder, library):
        event = change["event"]
        if change["status"] not in ("analysis", "review") or event in attempts:
            continue
        info = brief(folder, library, change["name"])
        if info["event"] != event or info["manual"]:
            continue
        if actors != service(api, repo, settings["task"], True):
            raise ValueError("Изменился состав службы. Повторите настройку.")
        attempts[event] = {"status": "started", "time": runtime.now()}
        runtime.save(folder / "attempts.json", attempts)
        try:
            attempts[event]["result"] = process(api, repo, folder, library, change["name"], actors)
            attempts[event]["status"] = attempts[event]["result"][-1]["status"]
        except (ValueError, OSError) as error:
            attempts[event].update(status="failed", error=str(error)[:240])
        runtime.save(folder / "attempts.json", attempts)
        break


def run(api, repo, args):
    api.STATE.mkdir(exist_ok=True)
    folder = teams.checked(api.STATE / "method-watch")
    folder.mkdir(exist_ok=True)
    with api.assignment_lock(api.STATE, "knowledge.lock"):
        settings = monitor.read(folder, "settings.json", {})
        library = monitor.read(folder, "catalog.json", {})
        if args.action in ("subscribe", "unsubscribe"):
            return portfolio.subscription(api, folder, args)
        if args.action == "qualifications":
            with api.assignment_lock(api.STATE, "project.lock"):
                return portfolio.qualifications(api, repo, args.task, folder)
        if args.action == "scan":
            library, anchors = catalog(api, repo, args.folder)
            monitor.watch(library, folder, anchors=anchors)
            if settings and settings["catalog"] != digest(library):
                runtime.save(folder / "settings.json", {})
            runtime.save(folder / "catalog.json", library)
        elif args.action == "enable":
            if not library:
                raise ValueError("Сначала выполните knowledge scan.")
            settings = {"catalog": digest(library)}
            if args.service:
                settings.update(task=args.service, actors=service(api, repo, args.service, True))
            if args.trials:
                trial_permission(api.open_task(args.trials)[0])
                settings.update(trials=args.trials)
            runtime.save(folder / "settings.json", settings)
        elif args.action == "disable":
            runtime.save(folder / "settings.json", {})
        elif args.action == "sync":
            if not settings or settings["catalog"] != digest(library):
                raise ValueError("Выполните knowledge enable для проверенного каталога.")
            try:
                sync(api, repo, folder, library, settings)
            except (OSError, ValueError):
                status(api, folder, library, send=True)
                raise
        elif args.action == "brief":
            return brief(folder, library, args.name)
        elif args.action == "withdraw":
            info = brief(folder, library, args.name)
            if not info["draft"] or info["draft"]["revision"] != args.revision or not args.reason.strip():
                raise ValueError("Сверьте редакцию и укажите причину отзыва.")
            record = dict(base=info["base"], name=args.name, draft=info["draft"], decided=runtime.now(),
                          review=dict(decision="withdraw", reason=args.reason))
            editions.append(folder, record)
            drafts = monitor.read(folder, "drafts.json")
            drafts.pop(info["event"])
            runtime.save(folder / "drafts.json", drafts)
            return {"status": "withdraw"}
        elif args.action in ("submit", "review", "process"):
            if args.action == "process":
                try:
                    return process(api, repo, folder, library, args.name, service(api, repo, args.task, True))
                finally:
                    status(api, folder, library, send=True)
            data = json.loads(teams.checked(args.file).read_text(encoding="utf-8"))
            with api.assignment_lock(api.STATE, "project.lock"):
                actors = service(api, repo, args.task)
                info = brief(folder, library, args.name)
                if bool(info["draft"]) != (args.action == "review"):
                    raise ValueError("Сначала проверьте состояние через knowledge brief.")
                result = accept(api, folder, info, actors, data)
            if args.action == "review":
                report = status(api, folder, library, send=True)
                result["projects"] = report["projects"]
            return result
        return status(api, folder, library, send=args.action in ("scan", "sync", "dispatch"))


def tick(api, repo):
    try:
        if monitor.read(api.STATE / "method-watch", "settings.json"):
            report = run(api, repo, SimpleNamespace(action="sync"))
            for name, project in report["projects"].items():
                if project["errors"]:
                    print(f"Проверьте доставку в проект {name} через knowledge dispatch.")
            if report["counts"]:
                print("Актуальность методик · knowledge status · " + json.dumps(report["counts"]))
    except (OSError, ValueError) as error:
        print(f"Не удалось обновить методики. {error}")
