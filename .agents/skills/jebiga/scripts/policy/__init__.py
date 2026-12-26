"""Правила управления командой. Подключаются при установке доверенного модуля."""

from contextlib import closing
from functools import lru_cache
from hashlib import file_digest
import json
import sqlite3
import tomllib

import teams
from teams import field, ROLE
from . import audit, budget, compose, employees, governance, plan, practice, qualification, staffing, verification
from .staffing import MODES, PERMISSIONS
from . import knowledge, editions, selection, effectiveness, facts, workplan


TEAM_FIELDS = {*governance.FLAGS, "audit", "staffing", "qualification_required", "handoff"}
NAME = "management"
GUIDE = ".agents/skills/jebiga/references/management.md"
API = 1


def connect(core):
    global api
    if core.version_key(core.CORE_VERSION) < (0, 27, 0):
        raise ValueError("Для management 0.35.0 установите JEBIGA Core 0.27.0 или новее.")
    core.workspace.GUARDS["fact"] = facts.guard
    api = core


def model_experience(repo, args):
    from . import experience
    return experience.report(api, repo, registry, args)


def commands(parser, brief):
    compose.commands(parser)
    governance.commands(parser)
    practice.commands(parser)
    facts.commands(parser)
    knowledge.commands(parser)
    plan.commands(parser)
    audit.commands(parser)
    employees.commands(parser)
    staffing.commands(parser)
    qualification.commands(parser)
    budget.commands(parser)
    brief.add_argument("--work", help="Выдать задание только при действующем допуске")
    return {"staff", "qualify", "budget", "employee", "audit", "plan", "compose", "manage", "method", "knowledge", "fact"}


def run(repo, args):
    try:
        return dispatch(repo, args)
    except verification.Preview as request:
        print(json.dumps(request.args[0], ensure_ascii=False, indent=2))


def result_options(parser):
    parser.set_defaults(action="result")
    verification.options(parser)


def review_result(task, content, args):
    qualification.text(content, "result")
    if api.check_path(task / "result.md").exists():
        raise ValueError("Задача уже завершена.")
    verification.directive(content)
    if not (verification.quantitative(content) or args.review or args.for_review):
        return True
    try:
        check = verification.confirm(api.STATE, args, content, verification.numbers(content))
    except verification.Preview as request:
        print(json.dumps(request.args[0], ensure_ascii=False, indent=2))
        return False
    api.write_atomic(teams.checked(task / "result-review.json"), plan.encode(check))
    return True


def dispatch(repo, args):
    if args.command == "knowledge":
        print(json.dumps(knowledge.run(api, repo, args), ensure_ascii=False, indent=2))
        return
    if args.command == "compose":
        api.STATE.mkdir(exist_ok=True)
        with api.assignment_lock(api.STATE, "project.lock"):
            result = compose.run(api, repo, args)
        print(json.dumps(result, ensure_ascii=False, indent=2))
        return
    if args.command == "employee":
        api.STATE.mkdir(exist_ok=True)
        with api.assignment_lock(api.STATE, "project.lock"):
            directory = employees.Directory(api.STATE)
            result = directory.run(args)
            if args.action == "register" and result["role"] not in api.current_catalog(repo, api.revision(repo))[0]:
                raise ValueError("Роль отсутствует в каталоге проекта. Проверьте команду list.")
            if args.action == "show" and args.task:
                task, rev = api.open_task(args.task)
                with api.assignment_lock(task):
                    state = registry(repo, task, rev)
                    assignment = state.identity(result["role"], result["agent"])
                    work = [row for row in state.status() if row.get("agent") == result["agent"]]
                    result = dict(result, task=task.name, assignment=assignment, admitted=work)
            if args.action in ("register", "revise"):
                api.write_atomic(directory.path, json.dumps(directory.log, ensure_ascii=False, indent=2) + "\n")
            print(json.dumps(result, ensure_ascii=False, indent=2))
        return
    if args.command == "budget":
        return manage_budget(repo, args)
    if args.command == "manage" and args.task == "project" and args.action == "route":
        from . import proportional
        print(json.dumps(proportional.run(api, None, args), ensure_ascii=False, indent=2))
        return
    task, rev = api.open_task(args.task)
    if args.command == "fact":
        with api.assignment_lock(api.STATE, "project.lock"), api.assignment_lock(task):
            result = facts.run(api, registry(repo, task, rev), teams.snapshot(task), args, require_handoff)
        print(json.dumps(result, ensure_ascii=False, indent=2))
        return
    if args.command == "method":
        with api.assignment_lock(api.STATE, "project.lock"), api.assignment_lock(task):
            result = practice.run(registry(repo, task, rev), teams.snapshot(task), args)
        print(json.dumps(result, ensure_ascii=False, indent=2))
        return
    if args.command == "manage":
        with api.assignment_lock(api.STATE, "project.lock"), api.assignment_lock(task):
            result = governance.run(api, registry(repo, task, rev), teams.snapshot(task), args, require_handoff)
        print(result if args.action in ("preview", "question") else json.dumps(result, ensure_ascii=False, indent=2))
        return
    if args.command == "plan":
        with api.assignment_lock(api.STATE, "project.lock"), api.assignment_lock(task):
            team = teams.snapshot(task)
            handoff = None if args.action in ("formats", "history") else require_handoff(task, team)
            state = registry(repo, task, rev)
            result = plan.run(api, state, team, args, handoff, audit.gate)
            if args.action == "handoff" and team.config.get("governance"):
                log = governance.read(task)
                row = governance.current(task, team, handoff, log)
                governance.verify_practitioners(state, row)
                if governance.leaders(state, team) != row["managers"]:
                    raise ValueError("Проверьте допуски руководителей.")
                result.update(management=row["id"], schedule=row["data"].get("jobs", {}))
        print(json.dumps(result, ensure_ascii=False, indent=2))
        return
    if args.command == "audit":
        with api.assignment_lock(task, "audit.lock"):
            result = audit.run(api, registry, require_handoff, repo, task, rev, args)
        print(json.dumps(result, ensure_ascii=False, indent=2))
        return
    if args.action == "trial" or (args.command == "staff" and args.action == "service"):
        api.show_language()
    if args.command == "staff":
        if args.action == "develop":
            from . import development
            result = development.run(api, repo, task, rev, args)
            print(json.dumps(result, ensure_ascii=False, indent=2))
            return
        with api.assignment_lock(api.STATE, "project.lock"):
            return manage_staff(repo, task, rev, args)
    with api.assignment_lock(api.STATE, "project.lock"), api.assignment_lock(task):
        return qualify(repo, task, rev, args)


def validate_team(config, entry, members):
    if type(config.get("qualification_required", False)) is not bool:
        raise ValueError("Поле qualification_required принимает true или false.")
    if "handoff" in config:
        rule = config["handoff"]
        if (not config.get("qualification_required") or not isinstance(rule, dict)
                or rule.keys() != {"preparation", "database"}):
            raise ValueError("Для handoff включите проверку допуска и задайте preparation и database.")
        if not teams.strings(rule, "preparation", qualification.IDENT):
            raise ValueError("В preparation укажите подготовительные задания.")
        if "/" in teams.relative(field(rule, "database")):
            raise ValueError("Храните базу handoff в каталоге задачи.")
    if "staffing" in config:
        policy = config["staffing"]
        if not isinstance(policy, dict) or policy.keys() - {"service", "max_members", "employee_required", *PERMISSIONS}:
            raise ValueError("Проверьте поля раздела staffing.")
        if field(policy, "service", ROLE) in {entry, *members}:
            raise ValueError("Укажите отдельную роль кадровой службы.")
        for key in PERMISSIONS:
            if policy.setdefault(key, "approval") not in MODES:
                raise ValueError(f"Проверьте режим {key}.")
        if type(policy.get("employee_required", False)) is not bool:
            raise ValueError("Поле employee_required принимает true или false.")
        if "max_members" in policy:
            limit = policy["max_members"]
            if type(limit) is not int or limit < len(members) + 1:
                raise ValueError("Лимит max_members должен вмещать начальный состав.")
    governance.validate(config)
    if "audit" in config:
        audit.validate(config, entry, members)


def services(team):
    return [team.config["staffing"]["service"]] if "staffing" in team.config else []


def roster(task, team):
    return staffing.Roster(task, team) if team and "staffing" in team.config else None


def requires_work(task, team):
    return (api.check_path(task / "qualifications.json").exists() or budget.Ledger(api.STATE).limits
            or team and (team.config.get("qualification_required") or
                         team.config.get("staffing", {}).get("employee_required")))


def prepare_team(team):
    editions.apply(api.STATE, team.files)


def context(repo, task, rev, team):
    knowledge.tick(api, repo)
    ledger = budget.Ledger(api.STATE)
    if ledger.events:
        print("Бюджет проекта — " + json.dumps(ledger.status()["resources"], ensure_ascii=False))
        print("Проверьте лимиты, заявки и резервы через budget status.")
    state = None
    if api.check_path(task / "qualifications.json").exists():
        state = registry(repo, task, rev, ledger)
        print("Допуски — " + json.dumps(state.status(), ensure_ascii=False))
    elif requires_work(task, team):
        print("Команда требует проверки квалификации. Создайте профиль через qualify define.")
    if state and team and "audit" in team.config:
        history = audit.reviews(state, team.config["audit"])
        if history:
            print("Аудит — " + json.dumps(history[-1], ensure_ascii=False))
    if team and team.config.get("governance"):
        events = governance.read(task)
        phase = governance.phase(events)
        if phase in ("approve", "propose"):
            try:
                governance.current(task, team, require_handoff(task, team), events, False)
            except (ValueError, OSError):
                phase = "stale"
        print(f"Управление — {phase} · версия {len(events)}. Проверьте manage status.")
    if team and "staffing" in team.config:
        show_staff(repo, task, rev, team)


def require_handoff(task, team, work=None):
    """Проверить согласованные файлы без запуска инструментов команды."""
    rule = team.config.get("handoff") if team else None
    if not rule or work in rule["preparation"]:
        return
    path = teams.checked(task / rule["database"])
    error = "Для продолжения согласуйте результат подготовительного этапа по правилам команды."
    if not path.is_file():
        raise ValueError(error)
    try:
        with closing(sqlite3.connect(path.resolve().as_uri() + "?mode=ro", uri=True)) as db:
            db.execute("PRAGMA trusted_schema = OFF")
            files = db.execute("SELECT path, sha256 FROM handoff_files").fetchall()
            if db.execute("SELECT 1 FROM sqlite_master WHERE type='table' AND name='handoff_refs'").fetchone():
                refs = [r[0] for r in db.execute("SELECT ref FROM handoff_refs")]
                if refs:
                    facts.require_refs(task, refs)
    except sqlite3.Error as exc:
        raise ValueError(error) from exc
    if not files:
        raise ValueError(error)
    for name, digest in files:
        if not isinstance(name, str):
            raise ValueError(error)
        item = task
        for part in teams.relative(name).split("/"):
            item = teams.checked(item / part)
        if not item.is_file():
            raise ValueError(error)
        with item.open("rb") as stream:
            if file_digest(stream, "sha256").hexdigest() != digest:
                raise ValueError(error)
    return qualification.digest(sorted(files))


def before_result(repo, task, rev):
    team = teams.snapshot(task)
    facts.gate(task)
    handoff = require_handoff(task, team)
    state = registry(repo, task, rev)
    if team and "audit" in team.config:
        audit.gate(state, team.config["audit"], handoff)
    governance.gate(state, team, handoff)
    status = state.status()
    if state.ledger.limits:
        if any(r["task"] == task.name for r in state.ledger.active.values()):
            raise ValueError("Запишите расходы и закройте резервы задачи.")
    if not status and (state.ledger.limits or requires_work(task, team)):
        raise ValueError("Для результата нужен профиль задания и допуск.")
    for row in status:
        if row["status"] == "blocked":
            raise ValueError(row["reason"])
        if row["status"] not in ("finished", "withdrawn"):
            raise ValueError(f"Для итога завершите {row['work']} через qualify finish.")
    effectiveness.require_acceptance(state, team)


def registry(repo, task, rev, ledger=None):
    team = teams.snapshot(task)
    roster = staffing.Roster(task, team) if team and "staffing" in team.config else None

    directory = employees.Directory(api.STATE)

    @lru_cache(maxsize=1)
    def topics():
        return api.current_catalog(repo, rev, task)[1]

    @lru_cache(maxsize=None)
    def identity(role, agent):
        raw = api.profiles(repo, task, rev, [role])[role]
        path = api.check_path(task / "roles" / f"{role}.toml")
        member = role in roster.members if roster else path.is_file()
        if member and (not path.is_file() or path.read_text(encoding="utf-8") != raw):
            raise ValueError(f"Профиль {role} расходится со снимком задачи.")
        term = 0
        active = api.active_methods(task, role, roster)
        if roster:
            person = directory.current.get(agent)
            if person or role in roster.named_roles or roster.rules.get("employee_required"):
                member = bool(member and person and person["role"] == role and roster.people.get(agent) == person)
                active = roster.methods(role, agent) if member else {}
                term = roster.terms.get((role, agent), 0)
            else:
                term = roster.terms.get((role, None), 0)
        methods = {}
        for name, item in active.items():
            item = item or api.method_for(topics(), role, name)
            methods[name] = dict(version=item["version"], digest=qualification.digest(item),
                                 develops=item.get("develops", []))
        return dict(member=member, version=qualification.digest(raw), methods=methods, term=term)

    return qualification.Registry(task, identity, ledger or budget.Ledger(api.STATE), directory,
                                  bool(roster and roster.rules.get("employee_required")),
                                  roster.rules["service"] if roster else None)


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
        if args.action not in ("history", "status"):
            ledger.verify(args, result)
        if len(ledger.events) != count:
            api.write_atomic(ledger.path, json.dumps(ledger.events, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps(result, ensure_ascii=False, indent=2))


def trial(repo, task, rev, state, agent, context=None):
    role, criteria = state.trial(agent)
    if state.service:
        issued = state.issued(state.candidates[agent])
        case = teams.read_file(task, issued["case"]).strip()
        if context is not None and case != context:
            raise ValueError("Передайте без изменений задание, которое выдала кадровая служба.")
    if "audit" in state.profiles[state.work] and not state.ledger.limits:
        raise ValueError("Для испытания аудитора нужны лимит и резерв.")
    state.ledger.require_overhead(task.name, f"trial.{state.candidates[agent]['id']}")
    if state.service:
        print(f"Задание кадровой службы {state.service} · № {issued['id']}")
        print(case)
    print("Только для контрольного задания. Рабочего допуска нет.")
    print(json.dumps(criteria, ensure_ascii=False, indent=2))
    if state.identity(role, agent)["member"]:
        api.agent_brief(repo, task, rev, role, subject=agent if state.candidates[agent].get("employee") else None)
    else:
        raw = api.profiles(repo, task, rev, [role])[role]
        print(tomllib.loads(raw)["developer_instructions"].strip())


def qualify(repo, task, rev, args):
    if args.action in ("candidate", "trial", "admit", "finish"):
        require_handoff(task, teams.snapshot(task), None if args.action == "finish" else args.work)
    state = registry(repo, task, rev)
    if args.action == "trial":
        state.select(args.work)
        return trial(repo, task, rev, state, args.agent)
    accepted_review = None
    if args.action == "finish":
        team = teams.snapshot(task)
        accepted_review = governance.gate(state, team, require_handoff(task, team), args.work, args)
    if args.action in ("admit", "finish"):
        state.select(args.work)
        if args.action == "admit" or state.admission:
            workplan.gate(state, args.agent if args.action == "admit" else state.admission["agent"],
                          execution=args.action == "finish")
    count = len(state.log)
    result = state.run(args, accepted_review)
    team = teams.snapshot(task)
    rule = team.config.get("audit") if team else None
    if rule:
        if args.action in ("define", "candidate", "finish", "withdraw") and result["work"] == rule["work"]:
            raise ValueError("Назначение и заключение аудитора оформляйте через audit.")
        if args.action == "candidate" and result["role"] == rule["role"]:
            raise ValueError("Аудитор не участвует в подготовке проверяемых материалов.")
    if args.action == "define":
        require_handoff(task, teams.snapshot(task), result["work"])
    if args.action == "candidate":
        knowledge.examine(api, state, team, args.agent)
    if len(state.log) != count:
        api.write_atomic(task / "qualifications.json", json.dumps(state.log, ensure_ascii=False, indent=2) + "\n")
    print(json.dumps(result, ensure_ascii=False, indent=2))


def run_options(parser):
    parser.add_argument("--work", help="Профиль задания")
    parser.add_argument("--trial", help="Испытать кандидата без рабочего допуска")


def resolve_run(repo, task, rev, args):
    """Восстановить назначение внутри блокировки до выбора адаптера."""
    if not args.work:
        return
    state = registry(repo, task, rev)
    state.select(args.work)
    if args.trial is not None:
        actor = state.candidates.get(args.trial)
        if not actor:
            raise ValueError("Укажите кандидата текущего задания.")
    else:
        actor = state.authorized()
    config = actor.get("runtime")
    if not config:
        raise ValueError("Для этого исполнителя предусмотрена ручная передача.")
    args.role = args.role or actor["role"]
    args.runtime = args.runtime or config["name"]


def prepare_run(repo, task, rev, args, config):
    if args.trial is not None:
        if getattr(args, "method_test", False):
            knowledge.trial_permission(task)
        require_handoff(task, teams.snapshot(task), args.work)
        state = registry(repo, task, rev)
        state.select(args.work)
        actor = state.candidates.get(args.trial)
        if not actor or actor["role"] != args.role or actor.get("runtime") != config:
            raise ValueError("Проверьте кандидата, роль и среду контрольного запуска.")
        trial(repo, task, rev, state, args.trial, args.input_context)
        return state.binding(actor)
    if args.work:
        verification.directive(args.input_context)
    if not args.work and requires_work(task, teams.snapshot(task)):
        raise ValueError("Для запуска нужен допуск. Укажите --work.")
    binding = before_brief(repo, task, rev, args, config)
    api.agent_brief(repo, task, rev, args.role, subject=getattr(args, "subject", None))
    return binding or {}


def before_brief(repo, task, rev, args, config=None):
    role, work = args.role, args.work
    team = teams.snapshot(task)
    if work:
        handoff = require_handoff(task, team, work)
    state = registry(repo, task, rev)
    if work and team and "audit" in team.config:
        rule = team.config["audit"]
        if work == rule["work"]:
            raise ValueError("Для независимого запуска используйте audit run.")
        if work not in team.config.get("handoff", {}).get("preparation", ()):
            audit.gate(state, rule, handoff, work)
    if not work:
        if state.profiles or state.ledger.limits:
            raise ValueError("Укажите задание через --work. Сначала проверьте допуск через qualify.")
        if team and "staffing" in team.config and role in staffing.Roster(task, team).named_roles and config:
            raise ValueError("Укажите задание с допуском сотрудника через --work.")
        if team and (team.config.get("qualification_required") or team.config.get("staffing", {}).get("employee_required")):
            print("Только просмотр профиля. Для рабочего задания нужны qualify и brief --work.")
    else:
        governance.gate(state, team, handoff, work)
        state.select(work)
        if state.finished:
            raise ValueError("Задание уже завершено.")
        grant = state.authorized()
        job = workplan.gate(state, grant["agent"], execution=True)
        if role is None:
            args.role = role = grant["role"]
        if grant["role"] != role:
            raise ValueError("Для задания выбран другой исполнитель.")
        if grant.get("runtime") != config:
            raise ValueError("Для запуска нужна среда из допуска. Проверьте run --runtime и qualify status.")
        if grant.get("employee_version"):
            args.subject = grant["agent"]
            args.recipient = "@" + args.subject
        reservation = state.ledger.require_funding(task.name, work, grant)
        if reservation:
            row = state.ledger.active[reservation]
            print(f"Резерв #{reservation} · budget status · задание {work}")
            for unit, ceiling in row["ceiling"].items():
                free = budget.display(budget.amount(ceiling) - row["used"].get(unit, 0))
                print(f"{unit} · зарезервировано {ceiling} · остаток резерва {free}")
            print("При нехватке остатка остановите работу и передайте менеджеру расчёт дефицита.")
        print(f"Задание {work} · версия {state.rev} · исполнитель {grant['agent']}")
        print(state.req.profile["result"])
        if job:
            print("Критерий приёмки — " + job["acceptance"])
        print("Решение — " + state.req.profile["decision"])
        if state.req.profile.get("methods"):
            library = practice.catalog(team.files if team else {})
            for name in state.req.profile["methods"]:
                item = practice.get(library, name)
                practice.grant(state, item, work)
                print(f"Методика {name} · {item.get('title', item.get('description'))} · {item['version']}")
                procedure = item["practice"]
                for field in ("principle", "terms", "inputs", "limits", "fallback"):
                    print(procedure[field])
                if "source_focus" in procedure:
                    for source in practice.sources(item):
                        print(source["focus"], "·", source["url"])
                    print("Когда пересмотреть вывод —", item["revisit"])
                for step in procedure["steps"]:
                    print(step["id"], "·", step["action"], "·", step["output"], "·", step["check"])
        if state.req.profile.get("conditions"):
            print("Условия — " + json.dumps(state.req.profile["conditions"], ensure_ascii=False))
        return dict(purpose="work", work=work, revision=state.rev, agent=grant["agent"],
                    employee_version=grant.get("employee_version"),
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
    for role, agent, methods in roster.subjects():
        for name, active in methods.items():
            if name in bundled:
                continue
            old = active or api.method_for(topics, role, name)
            if name not in latest or role not in latest[name][1]["instructions"]:
                print(f"Недоступен источник экспертизы {name} для {role}.")
                continue
            current = api.method_for(latest, role, name)
            if not staffing.same_method(current, old):
                yield role, agent, name, current


def check_team_methods(repo, rev, team):
    if not team.workflow.get("methods"):
        return
    choices, _ = api.team_catalog(repo, rev if rev == "local" else api.revision(repo))
    name = team.config["name"]
    if name not in choices:
        print("Источник методик команды недоступен.")
        return
    current = choices[name]()
    prepare_team(current)
    paths = set(team.workflow.get("methods", [])) | set(current.workflow.get("methods", []))
    if any(current.files.get(p) != team.files.get(p) for p in paths):
        print("Методика сценария изменилась. Проверьте новую команду в отдельной задаче.")


def show_staff(repo, task, rev, team, history=False):
    knowledge.alert(api, task, team)
    roster = staffing.Roster(task, team)
    _, topics = api.current_catalog(repo, rev, task)
    roster.status(topics, history)
    if roster.people:
        directory = employees.Directory(api.STATE)
        for agent, profile in roster.people.items():
            try:
                directory.check(agent, profile["digest"])
            except (ValueError, OSError) as error:
                print(f"Сотрудник {agent} · требуется проверка. {error}")
    try:
        latest = latest_methods(repo, rev, task, team)
        for role, agent, name, method in method_updates(roster, topics, latest, api.team_methods(team)["expertise"]):
            print(f"Проверьте обновление {name} для {agent or role} — {method['version']}.")
        if history:
            check_team_methods(repo, rev, team)
    except (ValueError, OSError) as error:
        print(f"Не удалось проверить актуальность. {error}")


def manage_staff(repo, task, rev, args):
    team = teams.snapshot(task)
    if not team or "staffing" not in team.config:
        raise ValueError("В этой задаче нет кадровой службы.")
    if (args.action in ("issue", "trial", "check", "match", "assess", "outcome", "effectiveness", "evaluate")
            and args.issuer != team.config["staffing"]["service"]):
        raise ValueError("Это действие может выполнить только кадровая служба команды.")
    if args.action in workplan.ACTIONS:
        with api.assignment_lock(task):
            if args.action not in ("economy", "explain", "settle") and api.check_path(task / "result.md").exists():
                raise ValueError("Задача уже завершена.")
            result = workplan.run(api, repo, rev, registry(repo, task, rev), team, args, require_handoff)
        print(json.dumps(result, ensure_ascii=False, indent=2))
        return
    if args.action == "effectiveness":
        result = effectiveness.report(api, repo, registry, task, args)
        print(json.dumps(result, ensure_ascii=False, indent=2))
        return
    if args.action in ("methods", "assess"):
        methods = governance.catalog(team.files, domain="staffing")
        if args.action == "methods":
            result = governance.descriptions(methods)
        else:
            if not methods:
                raise ValueError("Нет кадровых методик. Подключите компонент recruiting или собственный пакет.")
            with api.assignment_lock(task):
                data = json.loads(teams.checked(args.file).read_text(encoding="utf-8"))
                verification.facts(task, data)
                verification.equations(data)
                result = governance.assess(methods, data)
            if args.cohort is not None:
                effectiveness.feedback(api, repo, registry, task, rev, args, methods, result)
        print(json.dumps(result, ensure_ascii=False, indent=2))
        return
    if args.action in ("service", "status"):
        if args.action == "service":
            name = team.config["staffing"]["service"]
            raw = api.profiles(repo, task, rev, [name])[name]
            print(tomllib.loads(raw)["developer_instructions"].strip())
            methods = governance.catalog(team.files, domain="staffing")
            if methods:
                print("Сопоставьте первую приёмку и вклад через staff effectiveness. Для предложения ведущего "
                      "используйте staff evaluate. Сохраните расхождения. Не переносите допуск.")
                print("Сверьте условия через staff methods. Перед выбором выполните staff assess.")
                for key, item in methods.items():
                    print(f"{key} · {item['title']}")
        return show_staff(repo, task, rev, team, history=True)

    with api.assignment_lock(task):
        if api.check_path(task / "result.md").exists():
            raise ValueError("Задача уже завершена.")
        if args.action == "evaluate":
            from . import proportional
            result = proportional.review(api, registry(repo, task, rev), team, args)
            print(json.dumps(result, ensure_ascii=False, indent=2))
            return
        if args.action == "match":
            for work in args.works:
                require_handoff(task, team, work)
            result = selection.match(api, repo, rev, registry(repo, task, rev), team, args)
            if not args.full:
                result = selection.concise(result)
            print(json.dumps(result, ensure_ascii=False, indent=2))
            return
        if args.action in ("issue", "outcome"):
            require_handoff(task, team, args.work)
            state = registry(repo, task, rev)
            state.select(args.work)
            if args.action == "issue":
                evaluation = effectiveness.plan(state, team, args)
                event = state.issue(args.agent, args.case, evaluation=evaluation)
            else:
                event = effectiveness.record(state, team, args)
            api.write_atomic(task / "qualifications.json", json.dumps(state.log, ensure_ascii=False, indent=2) + "\n")
            print(json.dumps(event, ensure_ascii=False, indent=2))
            return
        roster = staffing.Roster(task, team)
        directory = employees.Directory(api.STATE)
        roles, topics = api.current_catalog(repo, rev, task)

        bundled = api.team_methods(team)["expertise"]
        current = None

        def candidate(role, name, change, agent):
            nonlocal current
            original = api.method_for(topics, role, name)
            if name in bundled:
                if change == "qualification_update":
                    raise ValueError("Обновляйте методику сценария вместе с командой в отдельной задаче.")
                return original
            if current is None:
                current = latest_methods(repo, rev, task, team)
            latest = api.method_for(current, role, name)
            active = roster.methods(role, agent).get(name) or original
            if change == "qualification_update" and staffing.same_method(active, latest):
                raise ValueError("Инструкции этой роли не изменились.")
            return latest

        if args.action == "review":
            knowledge.alert(api, task, team)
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
                agent = args.employee
                if agent is not None:
                    agent = qualification.text(agent, "employee", qualification.IDENT)
                profile = None
                if args.change == "recruitment" and agent:
                    profile = directory.check(agent)
                elif args.change != "recruitment":
                    people = roster.for_role(args.role)
                    if not agent and len(people) == 1:
                        agent = people[0]
                    if agent and args.change != "release":
                        roster.methods(args.role, agent)
                        directory.check(agent, roster.people[agent]["digest"])
                number, item = roster.propose(
                    roles, candidate, change=args.change, role=args.role, expertise=args.expertise,
                    stage=args.stage, reason=args.reason, goal=args.goal, test=args.test,
                    employee=agent, profile=profile)
            else:
                number = args.number
                item = roster.decide(args, roles, candidate)
                if item.get("employee") and item["change"] != "release" and args.action != "reject":
                    agent = item["employee"]
                    source = item.get("profile") or roster.people[agent]
                    directory.check(agent, source["digest"])
            if item["status"] == "applied" and item["change"] == "recruitment":
                api.add_roles(repo, task, rev, [item["role"]], quiet=True)
            if args.action == "trial":
                budget.Ledger(api.STATE).require_overhead(task.name, f"staff.{number}")
                print("Только для контрольного задания — " + item["test"])
                api.agent_brief(repo, task, rev, item["role"], trial=item, subject=item.get("employee"))
            message = f"#{number} {item['status']}"
        api.write_atomic(roster.path, json.dumps(roster.log, ensure_ascii=False, indent=2) + "\n")
        print(message)
