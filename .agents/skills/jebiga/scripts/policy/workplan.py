"""План поручений до подбора. Полномочия на исполнение остаются у действующего сценария."""

from graphlib import TopologicalSorter

import runtime

from teams import strings
from . import metering as money
from .budget import amount
from .qualification import IDENT, digest, text


def integer(data, key, top=10**6):
    value = data.get(key)
    if type(value) is not int or not 1 <= value <= top:
        raise ValueError(f"Проверьте {key}. Нужен целый показатель от 1 до {top}.")
    return value


def latest(events, kind, work=None):
    return next((e for e in reversed(events) if e["kind"] == kind and e.get("work") == work), None)


def define(state, args):
    data = money.load(args.file)
    money.fields(data, ("goal", "currency", "ceiling", "priority", "jobs"))
    text(data["goal"], "goal")
    text(data["currency"], "currency", money.CURRENCY)
    amount(data["ceiling"])
    if data["priority"] not in ("quality", "cost", "time"):
        raise ValueError("Укажите приоритет quality, cost или time.")
    jobs = data["jobs"]
    if not isinstance(jobs, dict) or not jobs:
        raise ValueError("План должен содержать поручения.")
    deps, versions = {}, {}
    for key, job in jobs.items():
        state.select(text(key, "work", IDENT))
        state.check_basis()
        money.fields(job, ("after", "acceptance", "calls", "min_score", "risk"),
                     ("max_ms", "distinct_provider", "min_providers", "min_models"))
        text(job["acceptance"], "acceptance")
        deps[key] = strings(job, "after", IDENT)
        if set(deps[key]) - jobs.keys():
            raise ValueError("Нет предшественника в плане " + key)
        if state.counterparts() - jobs.keys():
            raise ValueError("Включите в план парное задание проверки.")
        if set(deps[key]) & state.counterparts():
            raise ValueError("Автор и проверяющий работают совместно. Не ставьте их в очередь друг за другом.")
        if job["risk"] not in ("normal", "critical") or type(job.get("distinct_provider", False)) is not bool:
            raise ValueError("Проверьте риск и условие независимости.")
        integer(job, "calls")
        integer(job, "min_score", 100)
        for name in ("max_ms", "min_providers", "min_models"):
            if name in job:
                integer(job, name, 10**9)
        if job["risk"] == "critical" and not state.counterparts():
            raise ValueError("Критическое поручение требует независимого проверяющего.")
        versions[key] = state.profiles[key]["digest"]
    try:
        order = list(TopologicalSorter(deps).static_order())
    except ValueError as exc:
        raise ValueError("Цикл зависимостей в плане.") from exc
    for key in order:
        previous = {key}
        for ancestor in reversed(order):
            if ancestor in previous:
                previous.update(deps[ancestor])
        state.select(key)
        if previous & state.counterparts():
            raise ValueError("Проверка и автор зависят друг от друга через промежуточную работу.")
    return money.record(state.task, "plan", args.issuer, plan=data, order=order, versions=versions)


def current(state, events):
    plan = latest(events, "plan")
    if plan and any(state.profiles.get(k, {}).get("digest") != v for k, v in plan["versions"].items()):
        raise ValueError("Профиль задания изменился. Пересмотрите план и повторите подбор.")
    return plan


def suite(state, args):
    state.select(args.work)
    state.check_basis()
    data = money.load(args.file)
    from . import grading, shortlist
    money.fields(data, ("instructions", "repeats", "valid_days", "cases"), ("signal", "matches", "probe_tokens"))
    shortlist.validate(data, state.req.required)
    text(data["instructions"], "instructions")
    integer(data, "repeats", 20)
    integer(data, "valid_days", 3650)
    rows = data["cases"]
    if not isinstance(rows, list) or not 2 <= len(rows) <= 100:
        raise ValueError("Нужны от 2 до 100 контрольных случаев.")
    keys, inputs = set(), set()
    rubric = isinstance(rows[0], dict) and "rubric" in rows[0]
    for row in rows:
        money.fields(row, ("id", "input", "rubric" if rubric else "expected", "critical"))
        if rubric:
            grading.validate(row["rubric"])
        key = text(row["id"], "id", IDENT)
        sample = text(row["input"], "input")
        if (key in keys or sample in inputs or type(row["critical"]) is not bool
                or not rubric and (not isinstance(row["expected"], (list, dict)) or not row["expected"])):
            raise ValueError("Проверьте уникальность случаев, эталоны и критические ошибки.")
        keys.add(key)
        inputs.add(sample)
    if not any(row["critical"] for row in rows):
        raise ValueError("Укажите хотя бы один критический случай.")
    return money.record(state.task, "suite", args.issuer, work=args.work, suite=data,
                        requirements=state.profiles[args.work]["digest"])


def predecessors(plan, work):
    needed = set(plan["plan"]["jobs"][work]["after"])
    for key in reversed(plan["order"]):
        if key in needed:
            needed.update(plan["plan"]["jobs"][key]["after"])
    return needed


def gate(state, agent, *, execution=False):
    """Не выдавать назначение по устаревшему выбору. Сверка предшественников нужна перед работой."""
    events = money.history(state.task)
    plan = current(state, events)
    work = state.work
    if not plan or work not in plan["versions"]:
        return
    choice = latest(events, "selection")
    if not choice or choice["plan_id"] != plan["id"] or choice["selected"].get(work) != agent:
        raise ValueError("Подтвердите актуальный состав по плану через staff match --apply.")
    profile = state.directory.check(agent)
    details = choice["works"][work]["candidates"][agent]["comparison"]
    config = profile["runtime"]
    if not config or digest(config) != details["config"] or profile["role"] != details["role"]:
        raise ValueError("Конфигурация сотрудника изменилась. Повторите подбор.")
    tariff = money.rate(events, config, task=state.task)
    if not tariff or tariff["id"] != details["tariff"]:
        raise ValueError("Пересмотрите тариф и состав через staff match.")
    if details["expires"] < runtime.now()[:10]:
        raise ValueError("Истёк срок результатов сравнения.")
    from . import comparison
    if comparison.fingerprint(state, agent, profile, events) != details["fingerprint"]:
        raise ValueError("Компетенции изменились. Сравните актуальную конфигурацию.")
    comparison.validate_evidence(state.task, details)
    if execution:
        needed = predecessors(plan, work)
        if needed:
            old = state.work
            try:
                statuses = {e["work"]: e["status"] for e in state.status()}
            finally:
                state.select(old)
            missing = sorted(k for k in needed if statuses.get(k) != "finished")
            if missing:
                raise ValueError("Сначала завершите задания — " + ", ".join(missing))
    return plan["plan"]["jobs"][work]


ACTIONS = ("plan", "suite", "price", "benchmark", "economy", "settle", "explain", "grade")


def commands(actions):
    from pathlib import Path
    titles = ("Зафиксировать план работ и бюджет моделей", "Закрепить общие контрольные случаи",
              "Записать тариф для профиля модели", "Показать или разрешить сравнение кандидата",
              "Сверить токены, расчёт и начисления", "Записать начисление по счёту",
              "Показать основания выбора команды", "Оценить открытые ответы по критериям кадровой службы")
    for action, title in zip(ACTIONS, titles):
        cmd = actions.add_parser(action, help=title, allow_abbrev=False)
        cmd.add_argument("--issuer", required=True)
        if action in ("benchmark", "explain"):
            cmd.add_argument("--full", action="store_true", help="Вывести все варианты")
        if action in ("suite", "benchmark", "grade"):
            cmd.add_argument("work")
        if action in ("plan", "price", "suite", "settle"):
            cmd.add_argument("file", type=Path)
        if action == "grade":
            cmd.add_argument("agent")
            cmd.add_argument("--file", type=Path, help="Оценки всех ответов в формате JSON")
        if action == "benchmark":
            cmd.add_argument("agent", nargs="?", help="Без кандидата покажите все нужные сравнения")
            cmd.add_argument("--apply", help="Подтвердить конкретную редакцию проб")
            cmd.add_argument("--allow-external", action="store_true")


def run(api, repo, rev, state, team, args, handoff):
    from . import comparison, selection
    from types import SimpleNamespace
    if args.action in ("plan", "settle"):
        owners = {team.config["entry"]}
    elif args.action in ("economy", "explain", "price"):
        owners = {team.config["entry"], state.service}
    else:
        owners = {state.service}
    if args.issuer not in owners:
        raise ValueError("Для этой операции нужен ответственный участник — " + ", ".join(sorted(owners)))
    events = money.history(state.task)
    if args.action == "economy":
        return money.economy(state.task, events)
    if args.action == "explain":
        report = comparison.explain(events)
        if report["approved"] and not args.full and len(report["approved"].get("profiles", {})) > 12:
            report["approved"] = selection.concise(report["approved"])
            for job in report["team"].values():
                job["excluded_total"] = len(job.pop("excluded"))
                job["reasons"] = job["reasons"][:4]
        return report
    if args.action == "settle":
        return money.settle(state.task, args)
    if args.action == "price":
        return money.price(state.task, args)
    if args.action == "plan":
        return define(state, args)
    handoff(state.task, team, args.work)
    if args.action == "suite":
        return suite(state, args)
    plan = current(state, events)
    if not plan or args.work not in plan["versions"]:
        raise ValueError("Сначала включите работу в план.")
    query = SimpleNamespace(works=plan["order"], issuer=state.service, apply=None)
    report = selection.match(api, repo, rev, state, team, query)
    if args.action == "grade":
        from . import grading
        return grading.grade(state, args, report, events)
    if args.agent is None:
        if args.apply or args.allow_external:
            raise ValueError("Для запуска укажите одну конфигурацию и её редакцию.")
        screening = report["works"][args.work].get("screening", {})
        eligible = [item["agent"] for item in screening.get("queue", [])]
        visible = eligible if args.full else screening.get("recommended", [])[:12]
        previews = [comparison.benchmark(api, repo, rev, state, team,
                    SimpleNamespace(work=args.work, agent=agent, apply=None), report) for agent in visible]
        total = sum(item["calls"] for item in screening.get("queue", []))
        return dict(work=args.work, pending=previews, calls=total, configurations=len(eligible),
                    truncated=len(visible) < len(eligible),
                    screening={k: v for k, v in screening.items() if k != "queue"})
    return comparison.benchmark(api, repo, rev, state, team, args, report)
