"""Опыт одной установки. Отчёт строится из квитанций и проверенных журналов без копий ответов."""

from collections import Counter
from fnmatch import fnmatchcase
import os
from pathlib import Path

import runtime
import teams
from . import effectiveness, governance, metering, qualification


def identity(config):
    return (config["adapter"], config["model"], config.get("reasoning", "default"),
            config.get("version"), config.get("region"), qualification.digest(config))


def samples(events):
    """Изменение условий испытания создаёт отдельную группу измерений."""
    index = {}
    for event in events:
        if event["kind"] != "comparison":
            continue
        for sample in event["runs"]:
            if sample["id"] in index:
                raise ValueError("Повтор квитанции в результатах сравнения.")
            index[sample["id"]] = (event, sample)
    return index


def observed(task):
    events = metering.history(task)
    index = samples(events)
    for receipt, item in metering.measured(task, events):
        if item["status"] not in ("completed", "failed"):
            continue
        if (item["purpose"] not in ("benchmark", "trial", "work")
                or not runtime.RECEIPT.fullmatch(item["run"])
                or not teams.ROLE.fullmatch(receipt["role"])):
            raise ValueError("Проверьте назначение, номер и роль в квитанции.")
        key = (*identity(receipt["runtime"]), receipt["role"], item["purpose"], None)
        if item["run"] in index:
            event, sample = index.pop(item["run"])
            binding = receipt["binding"]
            if (item["purpose"] != "benchmark" or item["status"] != "completed"
                    or qualification.digest(receipt) != sample["digest"]
                    or binding.get("fingerprint") != event["fingerprint"]
                    or binding["case"] != sample["case"] or binding["attempt"] != sample["attempt"]
                    or type(sample["passed"]) is not bool or type(sample["critical"]) is not bool):
                raise ValueError("Проверьте связь результата сравнения с квитанцией.")
            key = (*key[:-1], event["fingerprint"])
            item.update(passed=sample["passed"], critical_error=sample["critical"] and not sample["passed"],
                        expires=event["expires"])
        if item["elapsed_ms"] is not None and (type(item["elapsed_ms"]) is not int or item["elapsed_ms"] < 0):
            raise ValueError("Проверьте длительность вызова.")
        item["date"] = receipt["started"][:10]
        item["receipt"] = qualification.digest(receipt)
        yield key, item
    if index:
        raise ValueError("Нет квитанции для части сравнения.")


def reviews(state, team):
    if not team or "staffing" not in team.config or not state.outcomes:
        return
    methods = governance.catalog(team.files, domain="staffing")
    for _, observation in effectiveness.observations(state, methods):
        issue = state.log[observation["issue"] - 1]
        actor = state.log[issue["binding"]["candidate"] - 1]
        config = actor.get("runtime")
        if config and issue["digest"] in state.outcomes:
            yield (*identity(config), actor["role"], "acceptance", observation["group"]), observation["status"]


def roots(local):
    """Оператор перечисляет проекты организации вне файлов JEBIGA."""
    value = os.environ.get("JEBIGA_ORG_PROJECTS")
    if not value:
        return [local]
    paths = [Path(part) for part in value.split(os.pathsep)]
    if any(not path.is_absolute() for path in paths):
        raise ValueError("Для JEBIGA_ORG_PROJECTS нужны абсолютные пути.")
    members = {path.resolve() for path in paths}
    if local.parent.resolve() not in members:
        return [local]
    peers = [teams.checked(p / ".jebiga") for p in sorted(members - {local.parent.resolve()})]
    if any(not p.is_dir() for p in peers):
        raise ValueError("Проверьте доступ к проектам JEBIGA_ORG_PROJECTS.")
    return [local, *peers]


def collect(api, repo, registry, *, locked=None, service=None):
    """Неизвестный результат не считают отказом. Повторный просмотр не меняет историю."""
    groups, seen, skipped, tasks, duplicates = {}, {}, 0, 0, 0
    projects = roots(api.STATE)
    for root in projects:
        for path in sorted(teams.checked(root / "tasks").glob("JEBIGA-*")):
            if not api.TASK.fullmatch(path.name):
                continue
            try:
                task = teams.checked(path)
                if task != locked and teams.checked(task / "assignment.lock").exists():
                    skipped += 1
                    continue
                team = teams.snapshot(task)
                if service and (not team or team.config.get("staffing", {}).get("service") != service):
                    continue
                rows = list(observed(task))
                if root == api.STATE and teams.checked(task / "qualifications.json").is_file():
                    # Приёмка зависит от локального состава и полномочий проекта.
                    _, rev = api.open_task(task.name)
                    rows.extend(reviews(registry(repo, task, rev), team))
                for key, item in rows:
                    if key[-2] != "acceptance" and item["run"] in seen and seen[item["run"]] != item["receipt"]:
                        raise ValueError("Две разные квитанции с одним номером.")
            except (OSError, ValueError, KeyError, IndexError, TypeError, AttributeError, ArithmeticError):
                skipped += 1
                continue
            tasks += 1
            for key, item in rows:
                if key[-2] != "acceptance":
                    if item["run"] in seen:
                        duplicates += 1
                        continue
                    seen[item["run"]] = item["receipt"]
                groups.setdefault(key, []).append(item)
    results = []
    for key, rows in groups.items():
        provider, model, mode, version, region, profile, role, purpose, series = key
        result = dict(provider=provider, model=model, reasoning=mode, version=version, region=region,
                      profile=profile, role=role, purpose=purpose, series=series)
        if purpose == "acceptance":
            result.update(outcomes=dict(Counter(rows)))
        else:
            times = [r["elapsed_ms"] for r in rows if type(r["elapsed_ms"]) is int]
            result.update(**metering.aggregate(rows), completed=sum(r["status"] == "completed" for r in rows),
                          failed=sum(r["status"] == "failed" for r in rows),
                          mean_ms=sum(times) // len(times) if times else None, peak_ms=max(times, default=None),
                          first=min(r["date"] for r in rows), last=max(r["date"] for r in rows))
            if series:
                result.update(passed=sum(r["passed"] for r in rows),
                              critical_errors=sum(r["critical_error"] for r in rows),
                              expired=sum(r["expires"] < runtime.now()[:10] for r in rows))
        results.append(result)
    return dict(available=True, scope="project" if len(projects) == 1 else "organization",
                projects=len(projects), tasks=tasks, skipped_tasks=skipped, duplicate_runs=duplicates,
                acceptance_scope="project", complete=not skipped, groups=results)


def report(api, repo, registry, args):
    data = collect(api, repo, registry)
    rows = [r for r in data["groups"] if (not args.model or fnmatchcase(r["model"], args.model))
            and (not args.provider or args.provider == r["provider"]) and (not args.role or args.role == r["role"])]
    data.update(group_count=len(rows), groups=rows if args.full else rows[:12])
    return data


def inform(api, repo, state, profiles, roles):
    """Показывает историю кадровой службе без переноса оценки на другую роль."""
    from . import registry
    if not profiles:
        return {}
    data = collect(api, repo, registry, locked=state.task, service=state.service)
    index = {}
    for group in data["groups"]:
        if group["role"] in roles:
            index.setdefault(group["profile"], []).append(group)
    for row in profiles.values():
        key = row.pop("_profile", None)
        if key and key in index:
            row["organization_evidence"] = index[key][:6]
            row["organization_groups"] = len(index[key])
        if data["skipped_tasks"]:
            row["incomplete_history"] = True
    return index
