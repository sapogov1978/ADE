"""Оценка влияния методик в проектах, которые подключили общий каталог."""

from collections import Counter
from contextlib import nullcontext
import json
from pathlib import Path
from types import SimpleNamespace
from uuid import uuid4

import runtime
import teams
import workspace
from . import editions, monitor, practice, staffing
from .qualification import digest, read_log


ERRORS = (OSError, ValueError, KeyError, TypeError, AttributeError)


def subscription(api, folder, args):
    """Связь действует только при совпадении обеих локальных записей."""
    existing = monitor.read(folder, "subscription.json", {})
    if args.action == "unsubscribe":
        if not existing:
            return {"subscribed": False}
        source = Path(existing["source"])
        with api.assignment_lock(api.STATE, "project.lock"):
            runtime.save(folder / "subscription.json", {})
    else:
        source = args.source.expanduser().resolve(strict=True)
        if source == api.PROJECT.resolve():
            raise ValueError("Собственный проект уже участвует в проверке.")
        if existing and (existing["source"] != str(source) or existing["name"] != args.name):
            raise ValueError("Сначала отключите прежнюю подписку через knowledge unsubscribe.")
    try:
        state = teams.checked(source / ".jebiga")
        publisher = teams.checked(state / "method-watch")
        if not teams.checked(publisher / "catalog.json").is_file():
            raise ValueError("В проекте-источнике сначала выполните knowledge scan.")
        with api.assignment_lock(state, "knowledge.lock"):
            peers = monitor.read(publisher, "subscribers.json", {})
            if args.action == "unsubscribe":
                if peers.get(existing["name"]) == existing:
                    del peers[existing["name"]]
                    runtime.save(publisher / "subscribers.json", peers)
                return {"subscribed": False}
            name = workspace.identifier(args.name)
            if name == "local":
                raise ValueError("Имя local зарезервировано для проекта-источника.")
            target = str(api.PROJECT.resolve())
            if name in peers and peers[name]["target"] != target:
                raise ValueError("Это имя уже занято другим проектом.")
            link = existing or dict(name=name, target=target, source=str(source), id=uuid4().hex)
            with api.assignment_lock(api.STATE, "project.lock"):
                peers[name] = link
                runtime.save(publisher / "subscribers.json", peers)
                runtime.save(folder / "subscription.json", link)
            return {"subscribed": True, "name": name}
    except (ValueError, OSError) as error:
        if args.action == "unsubscribe":
            return {"subscribed": False, "warning": str(error)}
        raise


def platform(library, records, issues):
    """Проверенность источников и принятая версия не зависят от состава команд."""
    result = {}
    for name, original in sorted(library.items()):
        item, _ = editions.resolve(original, records)
        pending = [row for row in issues if row["name"] == name]
        result[name] = dict(version=item["version"], digest=digest(item), checked=item["checked"],
                            pending=dict(Counter(row["status"] for row in pending)))
    return result


def received(root, task, team):
    link = monitor.read(root / "method-watch", "subscription.json", {})
    if not link or not team:
        return {}
    recipient = team.config.get("staffing", {}).get("service", team.config["entry"])
    with workspace.database(root) as db:
        notice = workspace.latest_notice(db, task.name, "management", "knowledge." + link["id"], recipient)
    return {r["name"]: r for r in json.loads(notice["body"])["changes"]} if notice else {}


def qualifications(api, repo, task_id, folder):
    """Сверить действующий допуск отдельно от редакции, доступной для следующего назначения."""
    from . import registry
    task, rev = api.open_task(task_id)
    team = teams.snapshot(task)
    if not team or teams.checked(task / "result.md").exists():
        return []
    records = editions.history(folder)
    shared = received(api.STATE, task, team)
    state = registry(repo, task, rev)
    _, assigned, _, _ = assignments(task, team)
    decisions = {item["work"]: item for item in state.status()}
    result = []
    for name, item in sorted(practice.catalog(team.files).items()):
        current = digest(item)
        latest, _ = editions.resolve(item, records)
        remote = shared.get(name)
        for work, definition in state.profiles.items():
            if definition["profile"].get("conditions", {}).get(item["practice"]["skill"]) != current:
                continue
            admission = decisions[work]
            if admission["status"] == "finished":
                continue
            newer = latest != item or bool(remote and remote["edition"] != current)
            result.append(dict(method=name, work=work, employee=admission.get("agent", assigned.get(work)),
                               assigned=item["version"], local=latest["version"],
                               shared=remote["available"] if remote else None,
                               admission=admission["status"], reason=admission.get("reason"),
                               funding_issue=admission.get("funding_issue"), recheck_for_new_edition=newer))
    return result


def assignments(task, team):
    profiles, people, finished = {}, {}, set()
    for row in read_log(task):
        work = row["work"]
        if row["action"] == "define":
            profiles[work] = row["profile"]
            people.pop(work, None)
            finished.discard(work)
        elif row["action"] == "admit":
            people[work] = row["agent"]
        elif row["action"] == "finish":
            finished.add(work)
    roster = staffing.Roster(task, team) if "staffing" in team.config else None
    if roster and roster.rules.get("employee_required"):
        people = {key: agent for key, agent in people.items() if agent in roster.people}
    return profiles, people, finished, roster.modes["qualification_update"] if roster else None


def impact(task, team, records, issues=()):
    if not team or not (records or issues):
        return []
    profiles, people, finished, mode = assignments(task, team)
    result = []
    for name, original in sorted(practice.catalog(team.files).items()):
        latest, _ = editions.resolve(original, records)
        fingerprint = digest(latest)
        changes = [dict(status=r["status"], event=r["event"], url=r["url"]) for r in issues
                   if r["name"] == name and r["base"] == fingerprint]
        if latest == original and not changes:
            continue
        skill = original["practice"]["skill"]
        related = {work for work, profile in profiles.items()
                   if profile.get("conditions", {}).get(skill) == digest(original)}
        works = sorted(related - finished)
        employees = {work: people[work] for work in works if work in people}
        row = dict(task=task.name, name=name, current=original["version"], available=latest["version"],
                   edition=fingerprint, work=works, employees=employees, mode=mode,
                   completed=sorted(related & finished), sources=changes)
        if latest != original:
            row.update(trial=latest["trial"], criteria=latest["practice"]["pass"])
        result.append(row)
    return result


def dependencies(db, task, rows, records):
    nodes = workspace.latest(db, task.name)
    by_name = {row["name"]: row for row in rows}
    releases = {r["name"]: r["draft"]["candidate"] for r in records
                if r["review"]["decision"] == "approve" and r["draft"]["candidate"]}
    for key, node in nodes.items():
        if node["kind"] != "method" or not key.startswith("project:method."):
            continue
        name = key.removeprefix("project:method.")
        row = by_name.get(name)
        if not row and name not in releases:
            continue
        graph = workspace.graph(db, SimpleNamespace(scope=task.name, impact=key, mermaid=False))
        if not row:
            if not any(k.startswith(task.name + ":") and v["stale"] for k, v in graph.items()):
                continue
            # Задача может зависеть от решения другой команды без своего пакета.
            item = releases[name]
            row = dict(task=task.name, name=name, current=None, available=item["version"], edition=digest(item),
                       work=[], employees={}, completed=[], mode=None, sources=[], decision_only=True)
            rows.append(row)
        row["dependent"] = sorted(graph.keys() - {key})
        row["stale"] = sorted(k for k, v in graph.items() if v["stale"])


def summary(row):
    """В общий отчёт передаём количество назначений. Имена доступны только внутри проекта."""
    return dict(task=row["task"], name=row["name"], current=row["current"], available=row["available"],
                work=len(row["work"]), employees=len(set(row["employees"].values())),
                completed=len(row["completed"]), dependent=len(row.get("dependent", [])),
                stale=len(row.get("stale", [])), mode=row["mode"], sources=len(row["sources"]))


def deliver(api, db, task, team, rows, source):
    leader = team.config["entry"]
    service = team.config.get("staffing", {}).get("service")
    members = api.participants(task)
    created = 0
    for recipient in (leader, service):
        if not recipient:
            continue
        changes = []
        for row in rows:
            item = {k: v for k, v in row.items() if k not in ("criteria", "trial")}
            if row.get("decision_only"):
                if recipient == service:
                    continue
                action = "Сверьте основания зависимых решений. Собственного назначения по методике нет."
            elif "trial" not in row:
                action = "Дождитесь проверки источников. Сохраните действующие назначения."
            elif not row["work"] and not row["completed"] and not row.get("dependent"):
                action = "Методика доступна в команде. Связанные задания отсутствуют."
            elif recipient == service:
                action = {"fixed": "Обновление запрещено. Сообщите ведущему.",
                          "approval": "Запросите согласование повторной проверки.",
                          "automatic": "Подготовьте повторную проверку при назначении на новую редакцию."}[row["mode"]]
                if not row["work"]:
                    action = "Открытых заданий для повторной проверки нет."
            else:
                action = "Проверьте влияние на решения и результаты. Согласуйте переход на новую редакцию."
                if not service:
                    action += " Кадровая служба не назначена."
            changes.append(dict(item, action=action))
        payload = dict(source=source, changes=changes, status="attention" if changes else "no_open_changes")
        message = workspace.notify(db, task.name, "management", "knowledge." + source, recipient, members,
                                   json.dumps(payload, ensure_ascii=False, sort_keys=True), clear=not changes)
        if message and not message["duplicate"]:
            created += 1
    return created


def project(api, root, link, records, issues, send):
    report = dict(active=0, affected=[], errors=[], delivered=0)
    with api.assignment_lock(root, "project.lock") if send else nullcontext():
        if link:
            current = monitor.read(root / "method-watch", "subscription.json")
            if current != link:
                raise ValueError("Получатель не подтвердил действующую подписку.")
        for task in sorted(teams.checked(root / "tasks").glob("JEBIGA-*")):
            if not api.TASK.fullmatch(task.name):
                continue
            try:
                teams.checked(task)
                with api.assignment_lock(task) if send else nullcontext():
                    if teams.checked(task / "result.md").exists():
                        continue
                    report["active"] += 1
                    team = teams.snapshot(task)
                    if not team:
                        continue
                    rows = impact(task, team, records, issues)
                    if not rows and not teams.checked(root / "workspace.sqlite").exists():
                        continue
                    with workspace.database(root, write=send) as db:
                        dependencies(db, task, rows, () if link else records)
                        if send:
                            source = link["id"] if link else "local"
                            sent = deliver(api, db, task, team, rows, source)
                    if send:
                        report["delivered"] += sent
                    report["affected"].extend(summary(row) if link else row for row in rows)
            except ERRORS as error:
                report["errors"].append(dict(task=task.name, error=str(error) if not link else "Проверьте задачу."))
    return report


def assess(api, folder, records, issues, send=False):
    projects = {}
    subscribers = monitor.read(folder, "subscribers.json", {})
    for name, link in {"local": None, **subscribers}.items():
        try:
            root = api.STATE
            if name != "local":
                target = Path(link["target"])
                if (link["name"] != name or link["source"] != str(api.PROJECT.resolve())
                        or target.resolve(strict=True) != target or target == api.PROJECT.resolve()):
                    raise ValueError("Проверьте путь подписчика.")
                root = teams.checked(target / ".jebiga")
                if not root.is_dir() or monitor.read(root / "method-watch", "subscription.json") != link:
                    raise ValueError("Проект недоступен или подписка отменена.")
            projects[name] = project(api, root, link, records, issues, send)
        except ERRORS as error:
            projects[name] = dict(active=None, affected=[], delivered=0, errors=[dict(error=str(error))])
    return projects
