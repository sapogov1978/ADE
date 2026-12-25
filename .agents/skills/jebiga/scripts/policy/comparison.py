"""Кадровые пробы конфигураций до найма. Скрытые ответы остаются в локальном проекте."""

from collections import Counter
from datetime import date, timedelta
import json
import tomllib

import connections
import runtime
from . import grading, metering as money, practice, staffing, workplan
from .budget import amount, display
from .qualification import digest


def discover(state, roles):
    """Предложить сочетания роли и профиля. Права и членство не возникают при поиске."""
    known = {(p["role"], digest(p["runtime"])) for p in state.directory.current.values() if p["runtime"]}
    virtual, profiles = {}, {}
    root = state.task.parents[1]
    evidence = runtime.resources.model_knowledge.index(root)
    for item in runtime.profiles(root):
        name = item["name"]
        profiles[name] = {k: item[k] for k in ("adapter", "model", "reasoning", "key", "blocked") if k in item}
        if item["blocked"] or item["key"] == "missing":
            continue
        config = runtime.profile(root, name)
        meta = runtime.resources.metadata(root, config)
        if meta:
            profiles[name].update(context=meta.get("context"), output=meta.get("output"),
                                  supported_tools=meta.get("tools"), tariff=meta.get("tariff"))
        profiles[name]["_profile"] = digest(config)
        history = runtime.resources.references(root, config, evidence)
        if history:
            profiles[name]["public_evidence"] = history
        for role in roles:
            if (role, digest(config)) in known:
                continue
            agent = "option_" + digest([role, config])[:16]
            if agent.casefold() in {k.casefold() for k in state.directory.current}:
                continue
            row = dict(role=role, runtime=config, agent=agent, version=1, access=[], cost=None,
                       availability=None, basis="Вариант кадровой службы до регистрации")
            row["digest"] = digest(row)
            virtual[agent] = row
    state.directory.current.update(virtual)
    return virtual, profiles


def proposals(repo, task, reports, profiles, rules, hiring):
    """Неподключённая среда остаётся предложением. Для поиска не нужны ключ и запуск адаптера."""
    if not hiring:
        return {}
    catalog = connections.discover(repo, None, False, task.parents[1])["providers"]
    result = {}
    for name, option in catalog.items():
        available = [k for k, item in profiles.items() if item.get("adapter") == name]
        if any(not profiles[k]["blocked"] and profiles[k].get("key") != "missing" for k in available):
            continue
        jobs = {}
        for work, row in reports.items():
            config = rules[work]["profile"].get("runtime", {})
            if not row["roles"] or config.get("local_only") and option["auth"] != "local":
                continue
            jobs[work] = dict(roles=row["roles"], required_tools=config.get("tools", []),
                              required_access=rules[work]["profile"].get("access", []))
        if jobs:
            result[name] = dict(jobs=jobs, profiles=available, adapter=option["adapter"], auth=option["auth"],
                                access_verified=False, next="runtime check" if available else "runtime add")
    return result


def fingerprint(state, agent, employee, events):
    suite = workplan.latest(events, "suite", state.work)
    if not suite or suite["requirements"] != state.profiles[state.work]["digest"]:
        raise ValueError("Нужен общий актуальный набор случаев через staff suite.")
    ident = state.identity(employee["role"], agent)
    plan = workplan.latest(events, "plan")["plan"]
    # Смена прогноза или источника меняет очередь, но не ответы уже проверенной серии.
    protocol = {k: v for k, v in suite["suite"].items() if k not in ("signal", "matches", "probe_tokens")}
    method = "rubric-v1" if "rubric" in protocol["cases"][0] else "exact-json-v1"
    return digest([employee["role"], ident["version"], ident["methods"], employee["runtime"],
                   plan["goal"], plan["jobs"][state.work]["acceptance"],
                   protocol, suite["requirements"], method])


def validate_evidence(task, info):
    for pair in info["runs"]:
        row = money.load(runtime.receipt_path(task, pair["id"]))
        if digest(row) != pair["digest"]:
            raise ValueError("Изменилась квитанция сравнительного запуска.")


def evidence(state, key, events, suite):
    event = next((e for e in reversed(events) if e["kind"] == "comparison" and e["fingerprint"] == key), None)
    if not event or event["expires"] < runtime.now()[:10]:
        return None
    validate_evidence(state.task, event)
    if len(event["runs"]) != len(suite["cases"]) * suite["repeats"]:
        raise ValueError("Неполный сравнительный запуск.")
    return event


def score(state, person, events, plan):
    cfg = person["runtime"]
    work = state.work
    job = plan["plan"]["jobs"][work]
    if not cfg:
        return dict(blocked="Ручная выдача не подтверждает конфигурацию модели.")
    info = dict(config=digest(cfg), role=person["role"], runtime=cfg["name"], model=cfg["model"],
                provider=cfg["adapter"], reasoning=cfg.get("reasoning", "default"))
    pricing = money.rate(events, cfg, task=state.task)
    if not pricing or pricing["tariff"]["currency"] != plan["plan"]["currency"]:
        resource = runtime.resources.metadata(state.task.parents[1], cfg)
        reason = (resource.get("tariff") or {}).get("gap", "Нужен действующий тариф в валюте плана.")
        return dict(**info, blocked=reason, next="price")
    info.update(tariff=pricing["id"], source=pricing["tariff"]["source"])
    try:
        key = fingerprint(state, person["agent"], person, events)
    except ValueError as error:
        return dict(**info, blocked=str(error), next="suite")
    case = workplan.latest(events, "suite", work)
    suite = case["suite"]
    event = evidence(state, key, events, suite)
    if not event:
        pending = grading.pending(events, key)
        if pending:
            validate_evidence(state.task, pending)
            return dict(**info, blocked="Оцените полученные ответы через staff grade.", next="grade",
                        fingerprint=key, evaluation=pending["id"], suite=case["id"])
        if "probe_tokens" in suite:
            per_call = money.charge(suite["probe_tokens"], pricing["tariff"])
            info["probe_estimate"] = display(per_call * suite["repeats"] * len(suite["cases"]))
        return dict(**info, blocked="Нет сопоставимых результатов.", next="benchmark", fingerprint=key, suite=case["id"])
    info.update(fingerprint=key, suite=case["id"], runs=event["runs"], expires=event["expires"])
    times, costs, hits, critical, tokens = [], [], [], [], Counter()
    for sample in event["runs"]:
        row = money.load(runtime.receipt_path(state.task, sample["id"]))
        if row["status"] != "completed":
            return dict(**info, blocked="Запуск не завершён. Нужен разбор причины.")
        try:
            parts = money.normalize(row.get("usage"))
        except ValueError as error:
            return dict(**info, blocked=str(error))
        costs.append(money.charge(parts, pricing["tariff"]))
        tokens.update(parts)
        times.append(row["elapsed_ms"])
        hits.append(sample["passed"])
        if not sample["passed"] and sample["critical"]:
            critical.append(sample["case"])
    passed = sum(hits)
    size = len(hits)
    info.update(passed=passed, attempts=size, critical_errors=critical, tokens=dict(tokens),
                score=10000 * passed // size, peak_ms=max(times), mean_ms=sum(times) // size,
                calls=job["calls"], currency=plan["plan"]["currency"],
                expected_tokens=(sum(tokens.values()) * job["calls"] + size - 1) // size,
                expected=display((sum(costs) * job["calls"] + size - 1) // size),
                upper=display(max(costs) * job["calls"]))
    if critical or (job["risk"] == "critical" and passed < size):
        info["blocked"] = "Есть ошибка в критическом случае или критической работе."
    elif info["score"] < job["min_score"] * 100:
        info["blocked"] = "Не достигнут порог качества."
    elif job.get("max_ms") and max(times) > job["max_ms"]:
        info["blocked"] = "Превышено допустимое время."
    return info


def instructions(api, repo, rev, team, state, person):
    role = person["role"]
    raw = api.profiles(repo, state.task, rev, [role])[role]
    lines = [tomllib.loads(raw)["developer_instructions"], state.req.profile["result"]]
    methods = state.identity(role, person["agent"])["methods"]
    if methods:
        active = staffing.Roster(state.task, team).methods(role, person["agent"])
        for name, identity in methods.items():
            entry = active[name] or api.method_for(api.current_catalog(repo, rev, state.task)[1], role, name)
            if digest(entry) != identity["digest"]:
                raise ValueError("Изменилась редакция экспертизы.")
            lines.append(entry["instructions"])
    library = practice.catalog(team.files)
    for name in state.req.profile.get("methods", []):
        item = practice.get(library, name)["practice"]
        lines.extend(item[k] for k in ("principle", "limits", "technique"))
    return "\n".join(lines)


def benchmark(api, repo, rev, state, team, args, report):
    """Каждый запуск требует ссылки на конкретную редакцию. Подбор не делает сетевых запросов."""
    state.select(args.work)
    plan = report["plan"]
    excluded = report["works"][args.work]["excluded"].get(args.agent, {})
    comparison = excluded.get("comparison", {})
    if comparison.get("next") != "benchmark":
        raise ValueError("Для этой пары нет разрешённого нового сравнения. Сверьте staff match.")
    person = state.directory.get(args.agent)
    cfg = person["runtime"]
    events = money.history(state.task)
    key = fingerprint(state, args.agent, person, events)
    suite = workplan.latest(events, "suite", state.work)["suite"]
    directive = instructions(api, repo, rev, team, state, person)
    pending = dict(work=args.work, agent=args.agent, role=person["role"], provider=cfg["adapter"],
                   runtime=cfg["name"], model=cfg["model"], reasoning=cfg.get("reasoning", "default"),
                   delivery=cfg["delivery"], fingerprint=key, tariff=comparison["tariff"],
                   calls=suite["repeats"] * len(suite["cases"]), reserve="models." + args.work,
                   cases=[r["id"] for r in suite["cases"]])
    queue = report["works"][args.work]["screening"]
    pending["screening"] = next(row for row in queue["queue"] if row["agent"] == args.agent)
    pending["recommended"] = args.agent in queue["recommended"]
    pending["currency"] = queue["currency"]
    pending["revision"] = digest([report["revision"], directive, pending, len(events)])
    if args.apply is None:
        return pending
    if args.apply != pending["revision"]:
        raise ValueError("Сравнение изменилось. Проверьте состав и разрешения.")
    if cfg["delivery"] == "external" and not args.allow_external:
        raise ValueError("Подтвердите передачу контрольных данных через --allow-external.")
    state.ledger.require_overhead(state.task.name, pending["reserve"])
    config, source = runtime.read_profile(api.STATE, cfg["name"])
    if cfg != config:
        raise ValueError("Изменился профиль среды.")
    runtime.verify(api.STATE, cfg, source)
    # После сбоя ранее подтверждённая редакция не разрешает повторную отправку.
    money.record(state.task, "benchmark_start", args.issuer, work=args.work, plan_id=plan["id"], preview=pending)
    rows = []
    for attempt in range(suite["repeats"]):
        for case in suite["cases"]:
            binding = dict(purpose="benchmark", work=state.work, agent=args.agent, fingerprint=key,
                           case=case["id"], attempt=attempt + 1, decision=pending["revision"])
            context = suite["instructions"] + "\n" + case["input"]
            row = runtime.dispatch(state.task, person["role"], cfg, source, directive, context, binding)
            sample = dict(id=row["id"], digest=digest(row), case=case["id"], attempt=attempt + 1,
                          critical=case["critical"])
            if "expected" in case:
                try:
                    answer = json.loads(row["result"], object_pairs_hook=money.unique)
                    sample["passed"] = digest(answer) == digest(case["expected"])
                except (ValueError, RecursionError):
                    sample["passed"] = False
            rows.append(sample)
    expires = date.fromisoformat(runtime.now()[:10]) + timedelta(days=suite["valid_days"] - 1)
    kind = "awaiting_grade" if "rubric" in suite["cases"][0] else "comparison"
    return money.record(state.task, kind, args.issuer, work=args.work, fingerprint=key,
                        plan_id=plan["id"], preview=pending, runs=rows, expires=expires.isoformat())


def objective(rows, plan):
    """Приоритет действует только после обязательных порогов качества и ограничений."""
    quality = sum(r["comparison"]["score"] for r in rows)
    price = sum(amount(r["comparison"]["expected"]) for r in rows)
    values = {"качество": -quality, "расход": price, "время": sum(r["comparison"]["peak_ms"] for r in rows)}
    return tuple(values[field] for field in criteria(plan["priority"]))


def criteria(priority):
    return {"quality": ("качество", "расход", "время"), "cost": ("расход", "качество", "время"),
            "time": ("время", "качество", "расход")}[priority]


def describe_choice(report, plan, virtual):
    selected, works = report["selected"], report["works"]
    report["plan"] = {k: plan[k] for k in ("id", "order", "plan")}
    report["register_profiles"] = sorted(set(selected.values()) & virtual.keys())
    if not selected:
        return
    rows = [works[k]["candidates"][a] for k, a in selected.items()]
    forecasts = [r["comparison"] for r in rows]
    report["forecast"] = dict(currency=plan["plan"]["currency"], priority=plan["plan"]["priority"],
                              expected_tokens=sum(r["expected_tokens"] for r in forecasts),
                              expected=display(sum(amount(r["expected"]) for r in forecasts)),
                              upper=display(sum(amount(r["upper"]) for r in forecasts)))
    for k, name in selected.items():
        job = works[k]
        winner = job["candidates"][name]
        job["chosen"] = name
        job["reasons"] = []
        for other, row in job["candidates"].items():
            if other == name:
                continue
            a, b = objective([winner], plan["plan"]), objective([row], plan["plan"])
            fields = criteria(plan["plan"]["priority"])
            if a < b:
                why = next(title for title, x, y in zip(fields, a, b) if x != y)
            elif a > b:
                why = "ограничения общего состава и бюджета"
            else:
                why = "равная оценка, затем квалификация, найм, предпочтения и порядок идентификаторов"
            job["reasons"].append(dict(alternative=other, criterion=why))

def explain(events):
    """Краткий состав и последовательность решений без эталонов и ответов."""
    selection = workplan.latest(events, "selection")
    plan = workplan.latest(events, "plan")
    team = {}
    if selection:
        for work, agent in selection["selected"].items():
            job = selection["works"][work]
            chosen = job["candidates"][agent]
            info = chosen["comparison"]
            criterion = selection["plan"]["plan"]["jobs"][work]
            team[work] = dict(result=job["result"], acceptance=criterion["acceptance"],
                              after=criterion["after"], independent_work=job["independent_work"],
                              agent=agent, selected={k: v for k, v in info.items() if k != "runs"},
                              missing_proof=chosen["missing_proof"], reasons=job["reasons"],
                              excluded={k: row["blocked"] for k, row in job["excluded"].items()})
    timeline = []
    for event in events:
        item = {k: event[k] for k in ("id", "kind", "at", "issuer", "work", "plan_id", "selected", "action",
                                        "forecast") if k in event}
        if event["kind"] == "benchmark_start":
            item.update(runtime=event["preview"]["runtime"], calls=event["preview"]["calls"])
        elif event["kind"] == "comparison":
            item.update(runtime=event["preview"]["runtime"], cases=len(event["runs"]),
                        passed=sum(r["passed"] for r in event["runs"]))
        elif event["kind"] == "price":
            item.update(runtime=event["tariff"]["runtime"], source=event["tariff"]["source"])
        elif event["kind"] == "plan":
            item.update(goal=event["plan"]["goal"], priority=event["plan"]["priority"])
        timeline.append(item)
    return dict(team=team, timeline=timeline, current_plan=plan,
                changed_plan=bool(selection and selection["plan_id"] != plan["id"]), approved=selection)
