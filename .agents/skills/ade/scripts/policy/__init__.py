"""Правила управления командой. Подключаются при установке доверенного модуля."""

from functools import lru_cache
import json
import tomllib

import teams
from teams import field, ROLE
from . import budget, qualification, staffing
from .staffing import MODES, PERMISSIONS


TEAM_FIELDS = {"staffing", "qualification_required"}
NAME = "management"
GUIDE = ".agents/skills/ade/references/management.md"
API = 1


def connect(core):
    global api
    api = core


def commands(parser, brief):
    staffing.commands(parser)
    qualification.commands(parser)
    budget.commands(parser)
    brief.add_argument("--work", help="Выдать задание только при действующем допуске")
    return {"staff", "qualify", "budget"}


def run(repo, args):
    if args.command == "budget":
        return manage_budget(repo, args)
    task, rev = api.open_task(args.task)
    if args.command == "staff":
        if args.action == "trial":
            with api.assignment_lock(api.STATE, "project.lock"):
                return manage_staff(repo, task, rev, args)
        return manage_staff(repo, task, rev, args)
    with api.assignment_lock(api.STATE, "project.lock"), api.assignment_lock(task):
        return qualify(repo, task, rev, args)


def validate_team(config, entry, members):
    if type(config.get("qualification_required", False)) is not bool:
        raise ValueError("Поле qualification_required принимает true или false.")
    if "staffing" in config:
        policy = config["staffing"]
        if not isinstance(policy, dict) or policy.keys() - {"service", "max_members", *PERMISSIONS}:
            raise ValueError("Проверьте поля раздела staffing.")
        if field(policy, "service", ROLE) in {entry, *members}:
            raise ValueError("Укажите отдельную роль кадровой службы.")
        for key in PERMISSIONS:
            if policy.setdefault(key, "approval") not in MODES:
                raise ValueError(f"Проверьте режим {key}.")
        if "max_members" in policy:
            limit = policy["max_members"]
            if type(limit) is not int or limit < len(members) + 1:
                raise ValueError("Лимит max_members должен вмещать начальный состав.")


def services(team):
    return [team.config["staffing"]["service"]] if "staffing" in team.config else []


def roster(task, team):
    return staffing.Roster(task, team) if team and "staffing" in team.config else None


def requires_work(task, team):
    return (api.check_path(task / "qualifications.json").exists() or budget.Ledger(api.STATE).limits
            or team and team.config.get("qualification_required"))


def context(repo, task, rev, team):
    ledger = budget.Ledger(api.STATE)
    if ledger.events:
        print("Бюджет проекта — " + json.dumps(ledger.status()["resources"], ensure_ascii=False))
        print("Проверьте лимиты, заявки и резервы через budget status.")
    if api.check_path(task / "qualifications.json").exists():
        print("Допуски — " + json.dumps(registry(repo, task, rev, ledger).status(), ensure_ascii=False))
    elif team and team.config.get("qualification_required"):
        print("Команда требует проверки квалификации. Создайте профиль через qualify define.")
    if team and "staffing" in team.config:
        show_staff(repo, task, rev, team)


def before_result(repo, task, rev):
    team = teams.snapshot(task)
    state = registry(repo, task, rev)
    status = state.status()
    if state.ledger.limits:
        if any(r["task"] == task.name for r in state.ledger.active.values()):
            raise ValueError("Запишите расходы и закройте резервы задачи.")
        if not status or any(r["status"] != "finished" for r in status):
            raise ValueError("Для итога нужны принятые задания. Выполните qualify finish.")
    if not status and team and team.config.get("qualification_required"):
        raise ValueError("Для результата нужен профиль задания и допуск.")
    for row in status:
        if row["status"] == "blocked":
            raise ValueError(row["reason"])


def registry(repo, task, rev, ledger=None):
    team = teams.snapshot(task)
    roster = staffing.Roster(task, team) if team and "staffing" in team.config else None

    @lru_cache(maxsize=1)
    def topics():
        return api.current_catalog(repo, rev, task)[1]

    @lru_cache(maxsize=None)
    def identity(role):
        raw = api.profiles(repo, task, rev, [role])[role]
        path = api.check_path(task / "roles" / f"{role}.toml")
        member = role in roster.members if roster else path.is_file()
        if member and (not path.is_file() or path.read_text(encoding="utf-8") != raw):
            raise ValueError(f"Профиль {role} расходится со снимком задачи.")
        term = 0
        if roster:
            for number, row in enumerate(roster.log, 1):
                if row.get("role") == role and row["change"] == "recruitment" and row["status"] == "applied":
                    term = number
        methods = {}
        for name, item in api.active_methods(task, role, roster).items():
            item = item or api.method_for(topics(), role, name)
            methods[name] = dict(version=item["version"], digest=qualification.digest(item),
                                 develops=item.get("develops", []))
        return dict(member=member, version=qualification.digest(raw), methods=methods, term=term)

    return qualification.Registry(task, identity, ledger or budget.Ledger(api.STATE))


def manage_budget(repo, args):
    api.STATE.mkdir(exist_ok=True)
    with api.assignment_lock(api.STATE, "project.lock"):
        ledger = budget.Ledger(api.STATE)
        count = len(ledger.events)
        if getattr(args, "task", None):
            task, rev = api.open_task(args.task)
            with api.assignment_lock(task):
                if api.check_path(task / "result.md").exists():
                    raise ValueError("Задача уже завершена.")
                state = None
                if args.action != "overhead":
                    state = registry(repo, task, rev, ledger)
                    state.select(args.work)
                result = ledger.run(args, state)
        else:
            result = ledger.run(args)
        if len(ledger.events) != count:
            api.write_atomic(ledger.path, json.dumps(ledger.events, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps(result, ensure_ascii=False, indent=2))


def trial(repo, task, rev, state, agent):
    role, criteria = state.trial(agent)
    state.ledger.require_overhead(task.name, f"trial.{state.candidates[agent]['id']}")
    print("Только для контрольного задания. Рабочего допуска нет.")
    print(json.dumps(criteria, ensure_ascii=False, indent=2))
    if state.identity(role)["member"]:
        api.agent_brief(repo, task, rev, role)
    else:
        raw = api.profiles(repo, task, rev, [role])[role]
        print(tomllib.loads(raw)["developer_instructions"].strip())


def qualify(repo, task, rev, args):
    state = registry(repo, task, rev)
    if args.action == "trial":
        state.select(args.work)
        return trial(repo, task, rev, state, args.agent)
    count = len(state.log)
    result = state.run(args)
    if len(state.log) != count:
        api.write_atomic(task / "qualifications.json", json.dumps(state.log, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps(result, ensure_ascii=False, indent=2))


def run_options(parser):
    parser.add_argument("--work", help="Профиль задания")
    parser.add_argument("--trial", help="Испытать кандидата без рабочего допуска")


def prepare_run(repo, task, rev, args, config):
    if args.trial is not None:
        state = registry(repo, task, rev)
        state.select(args.work)
        actor = state.candidates.get(args.trial)
        if not actor or actor["role"] != args.role or actor.get("runtime") != config:
            raise ValueError("Проверьте кандидата, роль и среду контрольного запуска.")
        trial(repo, task, rev, state, args.trial)
        return state.binding(actor)
    if not args.work and requires_work(task, teams.snapshot(task)):
        raise ValueError("Для запуска нужен допуск. Укажите --work.")
    binding = before_brief(repo, task, rev, args, config)
    api.agent_brief(repo, task, rev, args.role)
    return binding or {}


def before_brief(repo, task, rev, args, config=None):
    role, work = args.role, args.work
    state = registry(repo, task, rev)
    if not work:
        if state.profiles or state.ledger.limits:
            raise ValueError("Укажите задание через --work. Сначала проверьте допуск через qualify.")
        team = teams.snapshot(task)
        if team and team.config.get("qualification_required"):
            print("Только просмотр профиля. Для рабочего задания нужны qualify и brief --work.")
    else:
        state.select(work)
        if state.finished:
            raise ValueError("Задание уже завершено.")
        grant = state.authorized()
        if grant["role"] != role:
            raise ValueError("Для задания выбран другой исполнитель.")
        if grant.get("runtime") != config:
            raise ValueError("Для запуска нужна среда из допуска. Проверьте run --runtime и qualify status.")
        reservation = state.ledger.require_funding(task.name, work, grant)
        if reservation:
            print(f"Резерв #{reservation}")
        print(f"Задание {work} · версия {state.rev} · исполнитель {grant['agent']}")
        print(state.req.profile["result"])
        print("Решение — " + state.req.profile["decision"])
        if state.req.profile.get("conditions"):
            print("Условия — " + json.dumps(state.req.profile["conditions"], ensure_ascii=False))
        return dict(purpose="work", work=work, revision=state.rev, agent=grant["agent"],
                    admission=grant["id"], candidate=grant["candidate"], reservation=reservation)


def latest_methods(repo, rev, task, team):
    """Сверять редакции в пределах прежнего источника. Не подменять методы сценария."""
    if rev == "local":
        current = {n: (rev, api.parse_expertise(n, raw))
                   for n, raw in api.local_profiles(repo, "expertise").items()}
    else:
        version = api.latest_version("expertise") if api.standalone() else None
        current = api.topic_catalog(repo, api.revision(repo), versions=version)
    local = api.extension_catalog("expertise", api.project_extensions())
    for name in api.project_extensions(task)["expertise"]:
        current.pop(name, None)
        if name in local:
            current[name] = local[name]
    for name in api.team_methods(team)["expertise"]:
        current.pop(name, None)
    return current


def method_updates(roster, topics, latest, bundled):
    for role, methods in roster.members.items():
        for name, active in methods.items():
            if name in bundled:
                continue
            old = active or api.method_for(topics, role, name)
            if name not in latest or role not in latest[name][1]["instructions"]:
                print(f"Недоступен источник экспертизы {name} для {role}.")
                continue
            current = api.method_for(latest, role, name)
            if not staffing.same_method(current, old):
                yield role, name, current


def check_team_methods(repo, rev, team):
    if not team.workflow.get("methods"):
        return
    choices, _ = api.team_catalog(repo, rev if rev == "local" else api.revision(repo))
    name = team.config["name"]
    if name not in choices:
        print("Источник методик команды недоступен.")
        return
    current = choices[name]()
    paths = set(team.workflow.get("methods", [])) | set(current.workflow.get("methods", []))
    if any(current.files.get(p) != team.files.get(p) for p in paths):
        print("Методика сценария изменилась. Проверьте новую команду в отдельной задаче.")


def show_staff(repo, task, rev, team, history=False):
    roster = staffing.Roster(task, team)
    _, topics = api.current_catalog(repo, rev, task)
    roster.status(topics, history)
    try:
        latest = latest_methods(repo, rev, task, team)
        for role, name, method in method_updates(roster, topics, latest, api.team_methods(team)["expertise"]):
            print(f"Проверьте обновление {name} для {role} — {method['version']}.")
        if history:
            check_team_methods(repo, rev, team)
    except (ValueError, OSError) as error:
        print(f"Не удалось проверить актуальность. {error}")


def manage_staff(repo, task, rev, args):
    team = teams.snapshot(task)
    if not team or "staffing" not in team.config:
        raise ValueError("В этой задаче нет кадровой службы.")
    if args.action in ("service", "status"):
        if args.action == "service":
            name = team.config["staffing"]["service"]
            raw = api.profiles(repo, task, rev, [name])[name]
            print(tomllib.loads(raw)["developer_instructions"].strip())
        return show_staff(repo, task, rev, team, history=True)

    with api.assignment_lock(task):
        roster = staffing.Roster(task, team)
        roles, topics = api.current_catalog(repo, rev, task)

        bundled = api.team_methods(team)["expertise"]
        current = None

        def candidate(role, name, change):
            nonlocal current
            original = api.method_for(topics, role, name)
            if name in bundled:
                if change == "qualification_update":
                    raise ValueError("Обновляйте методику сценария вместе с командой в отдельной задаче.")
                return original
            if current is None:
                current = latest_methods(repo, rev, task, team)
            latest = api.method_for(current, role, name)
            active = roster.members[role].get(name) or original
            if change == "qualification_update" and staffing.same_method(active, latest):
                raise ValueError("Инструкции этой роли не изменились.")
            return latest

        if args.action == "review":
            check_team_methods(repo, rev, team)
            current = latest_methods(repo, rev, task, team)
            updates = method_updates(roster, topics, current, bundled)
            count = len(roster.log)
            roster.review(roles, candidate, args.stage, updates)
            if count == len(roster.log):
                print("Новых заявок нет.")
                return
            message = f"Подготовлено заявок — {len(roster.log) - count}."
        elif args.action == "policy":
            roster.policy(args)
            message = f"{args.permission}={args.mode}"
        else:
            if args.action == "propose":
                number, item = roster.propose(
                    roles, candidate, change=args.change, role=args.role, expertise=args.expertise,
                    stage=args.stage, reason=args.reason, goal=args.goal, test=args.test)
            else:
                number = args.number
                item = roster.decide(args, roles, candidate)
            if item["status"] == "applied" and item["change"] == "recruitment":
                api.add_roles(repo, task, rev, [item["role"]], quiet=True)
            if args.action == "trial":
                budget.Ledger(api.STATE).require_overhead(task.name, f"staff.{number}")
                print("Только для контрольного задания — " + item["test"])
                api.agent_brief(repo, task, rev, item["role"], trial=item)
            message = f"#{number} {item['status']}"
        api.write_atomic(roster.path, json.dumps(roster.log, ensure_ascii=False, indent=2) + "\n")
        print(message)
