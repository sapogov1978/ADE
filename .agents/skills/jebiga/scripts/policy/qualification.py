"""Требования к заданиям, проверка доказательств и допуск исполнителей по ADR-0003."""

from datetime import datetime, timezone
from graphlib import CycleError, TopologicalSorter
from hashlib import file_digest, sha256
import json
from pathlib import Path
import re
import tomllib

import runtime
import workspace
from teams import NAME, ROLE, checked, read_file, relative, strings


IDENT = re.compile(r"[A-Za-z0-9][A-Za-z0-9_.-]*")


def commands(parser):
    cmd = parser.add_parser("qualify", help="Проверить квалификацию для отдельного задания")
    cmd.add_argument("task")
    actions = cmd.add_subparsers(dest="action", required=True)
    define = actions.add_parser("define", help="Сохранить профиль задания и редакцию каталога")
    define.add_argument("profile", type=Path)
    define.add_argument("--catalog", type=Path, required=True)
    define.add_argument("--method", action="append", default=[], help="Добавить требования пакета из снимка команды")
    define.add_argument("--specialization", help="Файл решения о специализации в каталоге задачи")
    actions.add_parser("status", help="Показать допуски по всем заданиям")
    withdraw = actions.add_parser("withdraw", help="Снять задание по решению заказчика")
    withdraw.add_argument("work")
    withdraw.add_argument("--basis-ref", required=True)
    withdraw.add_argument("--reason", required=True)
    for action in ("candidate", "trial", "record", "compare", "admit", "finish", "history"):
        sub = actions.add_parser(action)
        sub.add_argument("work")
        if action in ("candidate", "trial", "record", "admit"):
            sub.add_argument("agent")
        if action == "candidate":
            sub.add_argument("role", nargs="?", help="Для сотрудника берётся из его профиля")
            sub.add_argument("--runtime", help="Проверяемый профиль среды и модели")
            sub.add_argument("--basis", required=True, help="Основание выбора и границы ответственности")
            sub.add_argument("--access", action="append", default=[])
            sub.add_argument("--availability")
            sub.add_argument("--cost")
        if action == "record":
            sub.add_argument("--run-id", help="Номер контрольного запуска в выбранной среде")
            sub.add_argument("skill")
            sub.add_argument("level", type=int, choices=(1, 2, 3))
            sub.add_argument("outcome", choices=("pass", "fail"))
            sub.add_argument("--observed", required=True)
            sub.add_argument("--reviewer", required=True)
            sub.add_argument("--method", help="Дополнительная связь с назначенной экспертизой")
        if action in ("record", "finish"):
            sub.add_argument("--proof", required=True, help="Путь к файлу доказательства внутри задачи")
        if action in ("admit", "finish"):
            sub.add_argument("--reason", required=True)
        if action == "admit":
            sub.add_argument("--basis-ref", action="append", default=[], help="Дополнительное основание допуска с версией")
        if action == "finish":
            from .verification import options
            options(sub)
            sub.add_argument("--review-of", metavar="ЗАДАНИЕ", help="Закрыть проверку по уже принятому протоколу")


def text(value, field, pattern=None):
    if not isinstance(value, str) or not value.strip() or (pattern and not pattern.fullmatch(value)):
        raise ValueError(f"Проверьте поле {field}.")
    return value.strip()


def levels(data):
    if not isinstance(data, dict) or any(not NAME.fullmatch(k) or type(v) is not int or v not in (1, 2, 3)
                                         for k, v in data.items()):
        raise ValueError("Укажите имена компетенций и уровни от 1 до 3.")
    return data


def digest(value):
    return sha256(json.dumps(value, sort_keys=True, ensure_ascii=False).encode()).hexdigest()


def proof(task, file):
    path = task
    for part in relative(file).split("/"):
        path = checked(path / part)
    if not path.is_file() or not path.stat().st_size or path.name == "qualifications.json":
        raise ValueError(f"Нужен непустой файл доказательства в задаче — {file}")
    with path.open("rb") as stream:
        return file_digest(stream, "sha256").hexdigest()


def bind_specialization(task, profile, catalog, methods, filename):
    categories = {item["evidence"]["specialization"] for item in methods
                  if "specialization" in item.get("evidence", {})}
    if not categories and filename is None:
        return
    if len(categories) != 1 or not filename:
        raise ValueError("Укажите одно решение через --specialization для методик одной специализации.")
    decision = tomllib.loads(read_file(task, filename))
    specs = [item["evidence"] for item in methods if "specialization" in item.get("evidence", {})]
    areas = {spec["area"] for spec in specs if "area" in spec}
    inputs = {k for spec in specs for k in spec.get("inputs", [])}
    keys = {"skill", "reason", "source", "quote"}
    if inputs:
        keys.add("inputs")
    if "area" in decision and len(areas) == 1:
        keys.add("area")
    if decision.keys() != keys:
        raise ValueError("Проверьте поля решения о специализации — " + ", ".join(sorted(keys)))
    source = text(decision["source"], "source")
    if source == filename or text(decision["quote"], "quote") not in read_file(task, source):
        raise ValueError("Подтвердите специализацию отдельным источником и точной цитатой.")
    binding = {path: proof(task, path) for path in (filename, source)}
    if inputs:
        materials = decision["inputs"]
        if not isinstance(materials, dict) or materials.keys() != inputs:
            raise ValueError("Укажите исходные материалы — " + ", ".join(sorted(inputs)))
        for key, path in materials.items():
            path = text(path, key)
            checksum = proof(task, path)
            if checksum in binding.values():
                raise ValueError("Приложите отдельный материал — " + key)
            binding[path] = checksum
    for key, allowed in (("skill", categories), ("area", areas)):
        if key in decision:
            skill = text(decision[key], key, NAME)
            entry = catalog.get(skill)
            if not isinstance(entry, dict) or entry.get("category") not in allowed:
                raise ValueError("Специализация не соответствует категории методики.")
            profile["required"][skill] = max(2, profile["required"].get(skill, 0))
            profile["reasons"][skill] = text(decision["reason"], "reason")
    profile["specialization"] = binding


def read_definition(path, catalog_path, methods=(), *, task=None, extra_methods=(), specialization=None):
    from .verification import directive
    profile = tomllib.loads(checked(path).read_text(encoding="utf-8"))
    requested = strings(profile, "methods", NAME)
    if requested or extra_methods:
        from teams import snapshot
        from . import practice
        if task is None:
            raise ValueError("Для методик профиля нужен снимок команды.")
        team = snapshot(task)
        library = practice.catalog(team.files if team else {})
        names = dict.fromkeys([*requested, *extra_methods])
        methods = [*methods, *(practice.get(library, name) for name in names)]
    if methods:
        from .practice import bind
        levels(profile.get("required", {}))
        profile.setdefault("required", {})
        if not all(isinstance(profile.get(k, {}), dict) for k in ("conditions", "reasons")):
            raise ValueError("Проверьте условия и основания профиля.")
        bind(profile, methods)
    allowed = {"task", "decision", "result", "role", "required", "preferred", "conditions",
               "reasons", "access", "independent_of", "runtime", "basis_refs", "review_work", "methods"}
    if profile.keys() - allowed:
        raise ValueError("Неизвестные поля профиля — " + ", ".join(sorted(profile.keys() - allowed)))
    text(profile.get("task"), "task", IDENT)
    text(profile.get("decision"), "decision")
    text(profile.get("result"), "result")
    directive(profile["result"])
    if "role" in profile:
        text(profile["role"], "role", ROLE)
    strings(profile, "access", NAME)
    strings(profile, "independent_of", IDENT)
    if "review_work" in profile:
        if text(profile["review_work"], "review_work", IDENT) == profile["task"]:
            raise ValueError("Для независимой проверки укажите другое задание.")
    if "runtime" in profile:
        rule = profile["runtime"]
        if (not isinstance(rule, dict) or rule.keys() - {"tools", "local_only", "max_trial_ms"}
                or type(rule.get("local_only", False)) is not bool
                or type(rule.get("max_trial_ms", 1)) is not int or rule.get("max_trial_ms", 1) < 1):
            raise ValueError("Проверьте требования к среде исполнения.")
        strings(rule, "tools", NAME)
    if not levels(profile.get("required")):
        raise ValueError("Задайте хотя бы одну обязательную компетенцию.")
    levels(profile.get("preferred", {}))
    for key in ("conditions", "reasons"):
        entries = profile.get(key, {})
        if not isinstance(entries, dict):
            raise ValueError(f"Проверьте раздел {key}.")
        for name, value in entries.items():
            text(name, key, NAME)
            text(value, name)
    data = tomllib.loads(checked(catalog_path).read_text(encoding="utf-8"))
    if set(data) != {"competencies"} or not isinstance(data["competencies"], dict):
        raise ValueError("В каталоге нужен раздел competencies.")
    catalog = data["competencies"]
    bind_specialization(task, profile, catalog, methods, specialization)
    used = {}
    pending = set(profile["required"]) | set(profile.get("preferred", {}))
    while pending:
        name = pending.pop()
        if name in used or name not in catalog:
            continue
        item = used[name] = catalog[name]
        deps = item.get("requires") if isinstance(item, dict) else None
        if isinstance(deps, dict):
            for group in deps.values():
                if isinstance(group, dict):
                    pending.update(group)
    try:
        json.dumps(used, allow_nan=False)
    except (TypeError, ValueError) as error:
        raise ValueError("Проверьте типы значений в каталоге компетенций.") from error
    return profile, used


class Requirements:
    """Раскрыть каждый корень отдельно. Ошибка предпочтения не блокирует обязательный минимум."""

    def __init__(self, profile, catalog):
        self.profile = profile
        self.catalog = catalog
        self.required = {}
        self.preferred = {}
        self.errors = {}
        self.paths = {}
        self.reasons = {}
        edges = {}
        for group in ("required", "preferred"):
            for name, level in profile.get(group, {}).items():
                key = group + "." + name
                self.reasons[key] = profile.get("reasons", {}).get(name, profile["result"])
                try:
                    needs, paths, definitions = self.expand(name, level)
                except ValueError as error:
                    self.errors[key] = str(error)
                    continue
                self.paths[key] = paths
                if group == "preferred":
                    self.preferred[name] = needs
                else:
                    for skill, minimum in needs.items():
                        self.required[skill] = max(minimum, self.required.get(skill, 0))
                        edges.setdefault(skill, set()).update(definitions[skill]["dependencies"])
        try:
            TopologicalSorter(edges).prepare()
        except CycleError as error:
            self.errors["required.cycle"] = "Цикл зависимостей — " + " → ".join(error.args[1])

    def expand(self, root, level):
        needs, paths, definitions = {}, {}, {}

        def visit(name, minimum, trail):
            chain = (*trail, name)
            route = " → ".join(chain)
            if name in trail:
                raise ValueError("Цикл зависимостей — " + route)
            if needs.get(name, 0) >= minimum:
                return
            item = self.catalog.get(name)
            if not isinstance(item, dict):
                raise ValueError("Неизвестная компетенция — " + route)
            if item.keys() - {"category", "description", "levels", "requires"}:
                raise ValueError("Неизвестные поля компетенции — " + route)
            for key in ("category", "description"):
                text(item.get(key), name + "." + key)
            criteria = item.get("levels")
            if not isinstance(criteria, list) or len(criteria) != 3:
                raise ValueError("Задайте критерии трёх уровней — " + route)
            for criterion in criteria:
                text(criterion, name + ".levels")
            by_level = item.get("requires", {})
            if not isinstance(by_level, dict) or by_level.keys() - {"1", "2", "3"}:
                raise ValueError("Проверьте зависимости — " + route)
            deps = {}
            for number in range(1, minimum + 1):
                for dep, value in levels(by_level.get(str(number), {})).items():
                    deps[dep] = max(value, deps.get(dep, 0))
            needs[name], paths[name] = minimum, route
            conditions = self.profile.get("conditions", {}).get(name)
            if conditions is None:
                conditions = [self.profile["decision"], self.profile["result"]]
            definitions[name] = dict(description=item["description"], criteria=criteria[:minimum],
                                     dependencies=deps, conditions=conditions)
            for dep, value in deps.items():
                visit(dep, value, chain)

        try:
            visit(root, level, ())
            TopologicalSorter({name: item["dependencies"] for name, item in definitions.items()}).prepare()
        except CycleError as error:
            raise ValueError("Цикл зависимостей — " + " → ".join(error.args[1])) from error
        except RecursionError as error:
            raise ValueError(f"Слишком глубокая цепочка зависимостей — {root}") from error
        return needs, paths, definitions

    def report(self):
        return dict(required=self.required, preferred=self.preferred, paths=self.paths,
                    reasons=self.reasons, errors=self.errors)

    def skills(self):
        return set(self.required).union(*self.preferred.values())


def read_log(task):
    path = checked(task / "qualifications.json")
    if not path.exists():
        return []
    data = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(data, list) or not data:
        raise ValueError("Проверьте журнал квалификации.")
    for i, row in enumerate(data, 1):
        if (not isinstance(row, dict) or row.get("id") != i or row.get("task") != task.name
                or row.get("action") not in ("define", "candidate", "issue", "record", "admit", "finish",
                                             "audit_decision", "outcome", "withdraw")
                or not row.get("work") or not row.get("revision")
                or row.get("digest") != digest({k: v for k, v in row.items() if k != "digest"})):
            raise ValueError(f"Проверьте запись {i} в журнале квалификации.")
    return data


class Registry:
    """Журнал одной задачи. Для каждого задания действует последний профиль."""

    def __init__(self, task, identity, ledger, directory, employee_required, service=None):
        self.service = service
        self.employee_required = employee_required
        self.directory = directory
        self.task = task
        self.identity = identity
        self.ledger = ledger
        self.log = read_log(task)
        self.profiles = {e["work"]: e for e in self.log if e["action"] == "define"}
        self.issues = {e["digest"]: e for e in self.log if e["action"] == "issue"}
        # В старых журналах выдача заменяла испытание по всем умениям задания.
        self.last_issue = {(e["work"], e["agent"], skill): e["id"]
                           for e in self.issues.values() for skill in e.get("skills", [None])}
        self.outcomes = {e["issue"]: e for e in self.log if e["action"] == "outcome"}

    def event(self, action, work, **values):
        item = dict(id=len(self.log) + 1, task=self.task.name, work=work, action=action,
                    at=datetime.now(timezone.utc).isoformat(timespec="seconds"), **values)
        item["digest"] = digest(item)
        self.log.append(item)
        return item

    def define(self, path, catalog_path, names=(), specialization=None):
        profile, catalog = read_definition(path, catalog_path, task=self.task, extra_methods=names,
                                           specialization=specialization)
        if "basis_refs" in profile:
            workspace.basis(self.task).check(profile["basis_refs"])
        work = profile["task"]
        req = Requirements(profile, catalog)
        old = self.profiles.get(work)
        if old and old["profile"] == profile and old["catalog"] == catalog:
            row = old
        else:
            row = self.event("define", work, revision=old["revision"] + 1 if old else 1,
                             profile=profile, catalog=catalog)
        return dict(work=work, revision=row["revision"], **req.report())

    def select(self, work):
        if work not in self.profiles:
            raise ValueError(f"Нет профиля задания {work}.")
        row = self.profiles[work]
        self.work, self.rev = work, row["revision"]
        self.req = Requirements(row["profile"], row["catalog"])
        self.candidates, self.records = {}, {}
        self.admission = self.finished = self.withdrawal = None
        for event in self.log:
            if event["action"] == "record" and (event["work"] == work or event.get("employee")):
                key = event["agent"], event["skill"]
                self.records.setdefault(key, []).append(event)
            if event["work"] != work or event["revision"] != self.rev:
                continue
            if event["action"] == "candidate":
                self.candidates[event["agent"]] = event
            elif event["action"] == "admit":
                self.admission = event
            elif event["action"] == "finish":
                self.finished = event
            elif event["action"] == "withdraw":
                self.withdrawal = event

    def candidate(self, args):
        agent = text(args.agent, "agent", IDENT)
        person = self.directory.current.get(agent)
        if person:
            self.directory.check(agent)
            if args.role and args.role != person["role"]:
                raise ValueError("Сотруднику назначена другая роль.")
            if args.runtime or args.access or args.availability is not None or args.cost is not None:
                raise ValueError("Используйте конфигурацию сотрудника. Для её изменения предусмотрена employee revise.")
            fields = {key: person[key] for key in ("role", "runtime", "access", "availability", "cost")}
            fields.update(employee=person["digest"], employee_version=person["version"])
        else:
            if self.employee_required or not args.role:
                raise ValueError("Сначала зарегистрируйте сотрудника через employee register.")
            fields = dict(role=text(args.role, "role", ROLE),
                          access=strings({"access": args.access}, "access", NAME),
                          runtime=runtime.profile(self.task.parents[1], args.runtime) if args.runtime else None,
                          availability=args.availability, cost=args.cost)
        self.identity(fields["role"], agent)
        if any(row.get("agent") == agent and row.get("role") != fields["role"] for row in self.log):
            raise ValueError("В этой задаче идентификатор агента уже связан с другой ролью.")
        return self.event("candidate", self.work, revision=self.rev, agent=agent,
                          basis=text(args.basis, "basis"), **fields)

    def check_runtime(self, actor):
        config = actor.get("runtime")
        if actor.get("employee"):
            person = self.directory.check(actor["agent"], actor["employee"])
            if any(person[key] != actor[key] for key in ("role", "runtime", "access")):
                raise ValueError("Конфигурация кандидата отличается от профиля сотрудника.")
        elif actor["agent"] in self.directory.current:
            raise ValueError("У кандидата появился профиль сотрудника. Повторите подбор.")
        rule = self.req.profile.get("runtime")
        if config is None:
            if rule is not None:
                raise ValueError("Для этого задания нужен профиль среды исполнения.")
            return
        if runtime.profile(self.task.parents[1], config["name"]) != config:
            raise ValueError("Среда или модель изменилась. Повторите подбор и испытание.")
        if rule:
            if rule.get("local_only") and config["delivery"] != "local":
                raise ValueError("Условие задания запрещает передачу данных внешней службе.")
            missing = set(rule.get("tools", [])) - set(config["tools"])
            if missing:
                raise ValueError("В среде отсутствуют инструменты — " + ", ".join(sorted(missing)))

    def trial_profile(self, actor):
        identity = self.identity(actor["role"], actor["agent"])
        signature = {"employee": actor["employee"], "term": identity["term"]} if actor.get("employee") else {}
        return dict(purpose="trial", work=self.work, revision=self.rev, agent=actor["agent"], **signature,
                    candidate=actor["id"], role=actor["role"], role_version=identity["version"],
                    methods=identity["methods"])

    def issue(self, agent, case, *, evaluation=None):
        _, trial = self.trial(agent)
        if not self.service or agent.casefold() == self.service.casefold():
            raise ValueError("Нужна отдельная кадровая служба.")
        case = relative(case)
        checksum = proof(self.task, case)
        text((self.task / case).read_text(encoding="utf-8"), "case")
        return self.event("issue", self.work, revision=self.rev, issuer=self.service, agent=agent,
                          role=self.candidates[agent]["role"],
                          case=case, checksum=checksum, binding=self.trial_profile(self.candidates[agent]),
                          skills=sorted(trial["criteria"]),
                          **({"evaluation": evaluation} if evaluation else {}))

    def issued(self, actor):
        row = next((e for e in reversed(self.log) if e["action"] == "issue" and e["work"] == self.work
                    and e["agent"] == actor["agent"]), None)
        if (not row or row["issuer"] != self.service or row["binding"] != self.trial_profile(actor)
                or proof(self.task, row["case"]) != row["checksum"]):
            raise ValueError("Кадровая служба должна выдать актуальное задание через staff issue.")
        return row

    def binding(self, actor):
        result = self.trial_profile(actor)
        if self.service:
            result["issue"] = self.issued(actor)["digest"]
        return result

    def trial(self, agent):
        self.check_basis()
        if agent not in self.candidates or self.finished:
            raise ValueError("Нужен кандидат для текущей версии открытого задания.")
        actor = self.candidates[agent]
        role = actor["role"]
        self.check_runtime(actor)
        if self.service and not self.identity(role, agent)["member"]:
            raise ValueError("Сначала назначьте сотрудника и его экспертизы. Рабочий допуск оформите после испытания.")
        if any(key.startswith("required.") for key in self.req.errors):
            raise ValueError("Исправьте обязательные требования перед испытанием.")
        criteria = self.trial_criteria(actor)
        if not criteria:
            raise ValueError("Квалификация подтверждена. Выполните qualify compare без повторного испытания.")
        conditions = self.req.profile.get("conditions", {})
        return role, dict(work=self.work, revision=self.rev, agent=agent, criteria=criteria,
                          runtime=actor.get("runtime"), required={k: self.req.required[k] for k in criteria},
                          conditions={k: conditions[k] for k in criteria if k in conditions})

    def trial_criteria(self, actor):
        """Выделить пробелы до выдачи задания и до запуска модели."""
        identity = self.identity(actor["role"], actor["agent"])
        criteria = {}
        for name, minimum in self.req.required.items():
            row, gap = self.evidence(actor, identity, name, minimum)
            if gap or self.outcomes.get(row.get("issue"), {}).get("verdict") == "failed":
                criteria[name] = self.req.catalog[name]["levels"][:minimum]
        return criteria

    @staticmethod
    def methods(identity, skill, explicit):
        methods = identity["methods"]
        if explicit and explicit not in methods:
            raise ValueError(f"Экспертиза {explicit} не назначена.")
        return {name: method for name, method in methods.items()
                if name == explicit or skill in method["develops"]}

    def record(self, args):
        actor = self.candidates[args.agent]
        self.check_runtime(actor)
        issue = self.issued(actor) if self.service else None
        config = actor.get("runtime")
        run = None
        if config:
            if not args.run_id:
                raise ValueError("Для этой среды укажите --run-id контрольного запуска.")
            row = runtime.receipt(self.task, args.run_id, config, self.binding(actor))
            run = dict(id=args.run_id, digest=digest(row), elapsed_ms=row["elapsed_ms"], usage=row["usage"])
        elif args.run_id:
            raise ValueError("У кандидата не указана среда исполнения.")
        reviewer = text(args.reviewer, "reviewer", IDENT)
        if issue and reviewer != self.service:
            raise ValueError("Итог испытания регистрирует кадровая служба команды.")
        if issue and proof(self.task, args.proof) == issue["checksum"]:
            raise ValueError("Для оценки нужен протокол с ответом кандидата, а не условие испытания.")
        if reviewer.casefold() == args.agent.casefold():
            raise ValueError("Самооценка не подтверждает квалификацию.")
        skill = args.skill
        if skill not in self.req.skills():
            raise ValueError("Компетенция отсутствует в требованиях или её зависимости не определены.")
        if issue and "skills" in issue and skill not in issue["skills"]:
            raise ValueError("Эта компетенция не входит в контрольное задание.")
        _, _, definitions = self.req.expand(skill, args.level)
        signatures = {str(n): digest(self.req.expand(skill, n)[2]) for n in range(1, args.level + 1)}
        role = actor["role"]
        identity = self.identity(role, actor["agent"])
        methods = self.methods(identity, skill, args.method)
        return self.event("record", self.work, revision=self.rev, agent=args.agent, role=role,
                          runtime=config, run=run, employee=actor.get("employee"),
                          role_version=identity["version"], skill=skill, level=args.level,
                          conditions=definitions[skill]["conditions"], criteria=definitions[skill]["criteria"],
                          signatures=signatures, method=args.method, methods=methods,
                          reviewer=reviewer, outcome=args.outcome, issue=issue["digest"] if issue else None,
                          observed=text(args.observed, "observed"), proof=args.proof,
                          checksum=proof(self.task, args.proof))

    def evidence(self, actor, identity, name, minimum):
        """Выбрать последнюю оценку для этих условий. У допуска остаётся собственный номер."""
        signatures = {}
        fallback = shared = None
        for row in reversed(self.records.get((actor["agent"], name), ())):
            local = row["work"] == self.work
            if local and fallback is None:
                fallback = row
            if row.get("employee") != actor.get("employee") or row.get("runtime") != actor.get("runtime"):
                continue
            level = min(minimum, row["level"])
            if level not in signatures:
                signatures[level] = digest(self.req.expand(name, level)[2])
            if row["signatures"].get(str(level)) != signatures[level]:
                continue
            # Не возвращаемся к старому успеху после неудачи в тех же условиях.
            if row["outcome"] == "fail":
                return (shared, None) if shared else (row, "последняя проверка не пройдена")
            gap = self.gap(actor, identity, name, minimum, row)
            if local:
                # Новая оценка по другому заданию не заменяет действующее доказательство.
                return (shared, None) if shared and gap else (row, gap)
            if not gap and shared is None:
                shared = row
        if shared:
            return shared, None
        if fallback:
            return fallback, self.gap(actor, identity, name, minimum, fallback)
        return None, "нет доказательства"

    def original_issue(self, actor, identity, check):
        """Проверить исходное испытание отдельно от права провести новое."""
        issue = self.issues.get(check.get("issue"))
        if not issue or issue["issuer"] != self.service or check["reviewer"] != self.service:
            raise ValueError("Нет выдачи контрольного задания кадровой службой.")
        binding = issue["binding"]
        if (issue["agent"] != actor["agent"] or issue["role"] != actor["role"]
                or issue["work"] != check["work"] or issue["revision"] != check["revision"]
                or issue["id"] >= check["id"] or binding.get("employee") != actor.get("employee")
                or (actor.get("employee") and binding.get("term") != identity["term"])
                or binding["role_version"] != identity["version"]
                or ("skills" in issue and check["skill"] not in issue["skills"])):
            raise ValueError("Проверьте назначение и исходное испытание сотрудника.")
        if any(self.last_issue.get((issue["work"], actor["agent"], skill), 0) > issue["id"]
               for skill in (None, check["skill"])):
            raise ValueError("Нужен результат последнего испытания этой компетенции.")
        if proof(self.task, issue["case"]) != issue["checksum"]:
            raise ValueError("Изменилось контрольное задание.")
        outcome = self.outcomes.get(issue["digest"])
        if outcome and outcome["verdict"] != "accepted" and (
                not self.admission or self.admission["digest"] != outcome["grant"]):
            raise ValueError("После отказа или возврата пересмотрите квалификацию сотрудника.")

    def gap(self, actor, identity, name, minimum, check):
        if actor.get("runtime") != check.get("runtime") or actor.get("employee") != check.get("employee"):
            return "испытание относится к другой конфигурации исполнителя"
        if check["outcome"] != "pass":
            return "последняя проверка не пройдена"
        if check["level"] < minimum:
            return f"уровень {check['level']} ниже {minimum}"
        if actor["role"] != check["role"] or identity["version"] != check["role_version"]:
            return "роль изменилась"
        try:
            if check["methods"] != self.methods(identity, name, check["method"]):
                return "методика изменилась"
            if self.service:
                self.original_issue(actor, identity, check)
            if actor.get("runtime"):
                run = check["run"]
                file = runtime.receipt_path(self.task, run["id"])
                if digest(json.loads(file.read_text(encoding="utf-8"))) != run["digest"]:
                    return "результат контрольного запуска изменился"
                limit = self.req.profile.get("runtime", {}).get("max_trial_ms")
                if limit and run["elapsed_ms"] > limit:
                    return "превышено время контрольного запуска"
            if check["signatures"][str(minimum)] != digest(self.req.expand(name, minimum)[2]):
                return "условия, критерии или зависимости изменились"
            if proof(self.task, check["proof"]) != check["checksum"]:
                return "файл доказательства изменился"
        except (OSError, ValueError) as error:
            return str(error)
        return None

    def counterparts(self):
        """Связь действует в обе стороны, в том числе при ручном назначении."""
        partner = self.req.profile.get("review_work")
        peers = {key for key, row in self.profiles.items() if row["profile"].get("review_work") == self.work}
        if partner:
            peers.add(partner)
        return peers

    def current_grant(self, work):
        if work not in self.profiles:
            return None
        latest = next((e for e in reversed(self.log) if e["work"] == work and e["action"] in ("admit", "withdraw")
                       and e["revision"] == self.profiles[work]["revision"]), None)
        return latest if latest and latest["action"] == "admit" else None

    def method_evidence(self, work, peer):
        """Проверить все процедуры, закреплённые за парой заданий, по их снимку."""
        from teams import snapshot
        from . import practice
        names = self.profiles[work]["profile"].get("methods")
        if not names:
            return {}
        team = snapshot(self.task)
        library = practice.catalog(team.files if team else {})
        reader = Registry(self.task, self.identity, self.ledger, self.directory, self.employee_required, self.service)
        evidence = {}
        for name in names:
            item = practice.get(library, name)
            receipt = practice.check(reader, item, work, work)
            if receipt["author"]["work"] != work or receipt["reviewer"]["work"] != peer:
                raise ValueError("Сверьте задания автора и проверяющего в отчёте " + name)
            evidence[name] = digest(receipt)
        return evidence

    def verified_peer(self, finished, peer):
        grant = self.current_grant(peer)
        if grant:
            self.check_permission(peer, grant.get("basis_refs", []))
        if finished.get("method_evidence", {}) != self.method_evidence(finished["work"], peer):
            raise ValueError("Изменились материалы проверки методик задания " + finished["work"])
        review = finished.get("verification") or {}
        if (not grant or grant["id"] >= finished["id"] or review.get("reviewer") != grant["agent"]
                or review.get("decision") != "confirm"):
            raise ValueError(f"Изменилось основание проверки {peer}. Пересмотрите результат {finished['work']}.")
        return grant

    def accepted_protocol(self, args, grant):
        source = args.review_of
        definition = self.profiles.get(source)
        if (not definition or definition["profile"].get("review_work") != self.work
                or self.req.profile.get("review_work") or args.review or args.for_review or args.prepared_by):
            raise ValueError("Укажите только связанную работу и принятый протокол.")
        author = self.current_grant(source)
        if not author:
            raise ValueError("Проверьте допуск автора работы " + source)
        self.check_permission(source, author.get("basis_refs", []))
        closed = next((e for e in reversed(self.log) if e["work"] == source and e["action"] == "finish"
                       and e["revision"] == definition["revision"]), None)
        if not closed or proof(self.task, closed["proof"]) != closed["checksum"]:
            raise ValueError("Сначала примите действующую редакцию результата " + source)
        if self.verified_peer(closed, self.work)["digest"] != grant["digest"]:
            raise ValueError("Изменился допуск проверяющего.")
        check = closed["verification"]
        expected = {k: v for k, v in check.items() if k not in ("author_profile", "reviewer_profile")}
        proof(self.task, args.proof)
        def unique(items):
            if len(dict(items)) != len(items):
                raise ValueError("Повтор поля в протоколе проверки.")
            return dict(items)

        received = json.loads(read_file(self.task, args.proof), object_pairs_hook=unique)
        if digest(received) != digest(expected):
            raise ValueError("Протокол отличается от принятой редакции.")
        return check, closed["digest"]

    def assess(self, actor):
        agent, role = actor["agent"], actor["role"]
        identity = self.identity(role, actor["agent"])
        profile = self.req.profile
        gaps = {key: error for key, error in self.req.errors.items() if key.startswith("required.")}
        try:
            self.check_basis()
        except workspace.StaleBasis as error:
            gaps["basis_refs"] = str(error)
        try:
            self.check_runtime(actor)
        except (ValueError, OSError) as error:
            gaps["runtime"] = str(error)
        if profile.get("role", role) != role:
            gaps["role"] = "нужна роль " + profile["role"]
        if agent.casefold() in {a.casefold() for a in profile.get("independent_of", [])}:
            gaps["independent_of"] = "нужен независимый исполнитель"
        for peer in sorted(self.counterparts()):
            if peer not in self.profiles:
                gaps["review_work"] = "Нет профиля задания проверки " + peer
                continue
            grant = self.current_grant(peer)
            if grant and grant["agent"].casefold() == agent.casefold():
                gaps["review_work"] = "Назначьте другого сотрудника для " + peer
        missing = set(profile.get("access", [])) - set(actor["access"])
        if missing:
            gaps["access"] = "нет подтверждения доступа — " + ", ".join(sorted(missing))

        evidence = {}

        def failures(needs):
            missing = {}
            for name, minimum in needs.items():
                row, gap = self.evidence(actor, identity, name, minimum)
                if gap:
                    missing[name] = gap
                if row and name not in evidence:
                    evidence[name] = dict(id=row["id"], level=row["level"], proof=row["proof"],
                                          outcome=row["outcome"], run=row.get("run"),
                                          work=row["work"], revision=row["revision"], issue=row.get("issue"))
            return missing

        required_gaps = failures(self.req.required)
        if required_gaps:
            gaps["competencies"] = required_gaps
        preferred = {key: failures(needs) for key, needs in self.req.preferred.items()}
        return dict(agent=agent, role=role, candidate=actor["id"], member=identity["member"],
                    employee_version=actor.get("employee_version"),
                    runtime=actor.get("runtime"),
                    term=identity["term"], basis=actor["basis"], availability=actor["availability"],
                    cost=actor["cost"], gaps=gaps, evidence=evidence, eligible=not gaps,
                    preferred_gaps=preferred, score=sum(not v for v in preferred.values()) if not gaps else 0)

    def compare(self):
        people = [self.assess(person) for person in self.candidates.values()]
        people.sort(key=lambda p: (not p["eligible"], not p["member"], -p["score"], p["agent"]))
        for person in people:
            person["budget"] = self.ledger.evaluation(self.task.name, self.work, person["candidate"])
        best = self.ledger.shortlist(people)
        profile = self.req.profile
        return dict(work=self.work, revision=self.rev, decision=profile["decision"], result=profile["result"],
                    runtime_requirements=profile.get("runtime"),
                    role=profile.get("role"), access=profile.get("access", []),
                    independent_of=profile.get("independent_of", []), conditions=profile.get("conditions", {}),
                    candidates=people, recommended=best, budget_version=self.ledger.version, **self.req.report())

    def admit(self, args):
        refs = getattr(args, "basis_ref", [])
        self.check_permission(self.work, refs)
        report = self.compare()
        chosen = next(p for p in report["candidates"] if p["agent"] == args.agent)
        if not chosen["eligible"]:
            raise ValueError("Допуск запрещён. " + json.dumps(chosen["gaps"], ensure_ascii=False))
        if any(self.outcomes.get(chosen["evidence"][name].get("issue"), {}).get("verdict") == "failed"
               for name in self.req.required):
            raise ValueError("После отказа пересмотрите назначение и проведите новое испытание.")
        if not chosen["member"]:
            raise ValueError("Сначала подключите исполнителя по правилам команды.")
        if chosen["budget"]["state"] not in ("not_configured", "fits"):
            raise ValueError("Проверьте бюджет. " + json.dumps(chosen["budget"], ensure_ascii=False))
        if self.ledger.work_reserve(self.task.name, self.work):
            raise ValueError("Закройте резерв до смены допуска.")
        if args.agent not in report["recommended"]:
            raise ValueError("Проверьте рекомендации по квалификации и смете.")
        return self.event("admit", self.work, revision=self.rev, agent=args.agent, role=chosen["role"],
                          runtime=chosen["runtime"], employee_version=chosen["employee_version"],
                          estimate=chosen["budget"]["estimate"],
                          candidate=chosen["candidate"], term=chosen["term"], reason=text(args.reason, "reason"),
                          evidence={k: chosen["evidence"][k]["id"] for k in self.req.required}, report=report,
                          basis_refs=refs)

    def check_permission(self, work, refs):
        """Разрешение на исполнение может появиться позже профиля и испытаний."""
        snapshot = workspace.basis(self.task)
        sources = self.profiles[work]["profile"].get("basis_refs", []) + refs
        snapshot.check(sources)
        for name in ("scope", "scope." + work):
            key = self.task.name + ":" + name
            node = snapshot.nodes.get(key)
            if not node:
                continue
            ref = f"{key}@{node['version']}"
            if node["kind"] != "authorization":
                raise workspace.StaleBasis(f"Нет действующего разрешения {ref}. Проверьте решение заказчика.")
            if ref not in sources:
                raise workspace.StaleBasis(f"Проверьте решение и оформите допуск с --basis-ref {ref}.")

    def check_withdrawal(self, ref):
        snapshot = workspace.basis(self.task)
        snapshot.check([ref])
        key, _ = workspace.reference(ref, self.task.name)
        if key != f"{self.task.name}:scope.{self.work}" or snapshot.nodes[key]["kind"] != "withdrawal":
            raise ValueError("Нужно решение withdrawal о снятии именно этого задания.")

    def check_basis(self):
        binding = self.req.profile.get("specialization")
        if binding:
            for name, checksum in binding.items():
                if proof(self.task, name) != checksum:
                    raise ValueError("Основание специализации изменилось. Пересмотрите профиль задания.")
            for peer in self.counterparts():
                if peer in self.profiles and self.profiles[peer]["profile"].get("specialization") != binding:
                    raise ValueError("Согласуйте специализацию автора и проверяющего.")
        if self.withdrawal:
            raise ValueError("Задание снято. Для возобновления нужна новая редакция профиля.")
        if "basis_refs" in self.req.profile:
            workspace.basis(self.task).check(self.req.profile["basis_refs"])

    def authorized(self):
        self.check_basis()
        grant = self.admission
        if not grant:
            raise ValueError(f"Для {self.work} нет допуска. Выполните compare и admit.")
        self.check_permission(self.work, grant.get("basis_refs", []))
        actor = self.candidates[grant["agent"]]
        chosen = self.assess(actor)
        if (not chosen["member"] or chosen["term"] != grant["term"] or not chosen["eligible"]
                or actor["id"] != grant["candidate"] or any(
                    chosen["evidence"][name]["id"] != grant["evidence"].get(name) for name in self.req.required)):
            raise ValueError(f"Допуск для {self.work} утратил силу. Повторите compare и admit.")
        return grant

    def status(self):
        result = []
        for name in self.profiles:
            self.select(name)
            row = dict(work=name, revision=self.rev)
            try:
                if self.withdrawal:
                    self.check_withdrawal(self.withdrawal["basis_ref"])
                    row.update(status="withdrawn", reason=self.withdrawal["reason"],
                               basis_ref=self.withdrawal["basis_ref"])
                    result.append(row)
                    continue
                self.check_basis()
                if self.finished:
                    if self.admission:
                        self.check_permission(self.work, self.admission.get("basis_refs", []))
                    if proof(self.task, self.finished["proof"]) != self.finished["checksum"]:
                        raise ValueError(f"Изменился результат {name}. Нужна новая версия задания.")
                    peer = self.req.profile.get("review_work")
                    if peer:
                        self.verified_peer(self.finished, peer)
                    if "review_of" in self.finished:
                        source = self.finished["review_of"]
                        previous = self.profiles[source]
                        author = self.current_grant(source)
                        if not author:
                            raise ValueError("Проверьте допуск автора работы " + source)
                        self.check_permission(source, author.get("basis_refs", []))
                        original = next((r for r in self.log if r["digest"] == self.finished["accepted"]), None)
                        if (not original or original["revision"] != previous["revision"]
                                or proof(self.task, original["proof"]) != original["checksum"]):
                            raise ValueError("Пересмотрите проверку изменённого задания " + source)
                        self.verified_peer(original, self.work)
                    row.update(status="finished", proof=self.finished["proof"])
                else:
                    grant = self.authorized()
                    row.update(status="admitted", agent=grant["agent"], role=grant["role"],
                               runtime=grant.get("runtime"), employee_version=grant.get("employee_version"))
                    if self.ledger.limits:
                        try:
                            row["reservation"] = self.ledger.require_funding(self.task.name, name, grant)
                        except ValueError as error:
                            row.update(reservation=None, funding_issue=str(error))
            except (ValueError, OSError) as error:
                row.update(status="blocked", reason=str(error))
            result.append(row)
        return result

    def run(self, args, accepted_review=None):
        if args.action == "define":
            return self.define(args.profile, args.catalog, args.method, args.specialization)
        if args.action == "status":
            return self.status()
        self.select(args.work)
        if args.action == "history":
            return [entry for entry in self.log if entry["work"] == self.work]
        if args.action == "withdraw":
            if self.finished or self.ledger.work_reserve(self.task.name, self.work):
                raise ValueError("Снять можно только незавершённое задание без открытого резерва.")
            self.check_withdrawal(args.basis_ref)
            if self.withdrawal and self.withdrawal["basis_ref"] == args.basis_ref:
                raise ValueError("Это решение уже применено.")
            return self.event("withdraw", self.work, revision=self.rev, basis_ref=args.basis_ref,
                              reason=text(args.reason, "reason"))
        if args.action == "compare":
            return self.compare()
        self.check_basis()
        if self.finished:
            raise ValueError("Задание завершено. Для новых работ создайте новую версию профиля.")
        if args.action == "candidate":
            return self.candidate(args)
        if args.action == "finish":
            from .verification import document
            grant = self.authorized()
            self.ledger.require_funding(self.task.name, self.work, grant)
            issues = {self.log[i - 1].get("issue") for i in grant["evidence"].values()}
            previous = next((e for e in self.log if e["action"] == "outcome" and e["work"] == self.work
                             and e["issue"] in issues and e["verdict"] != "accepted"), None)
            if previous:
                if previous["verdict"] != "rework" or previous["grant"] != grant["digest"]:
                    raise ValueError("После отказа или смены допуска проведите новое испытание.")
                if (proof(self.task, previous["result"]) != previous["result_checksum"]
                        or proof(self.task, previous["proof"]) != previous["checksum"]):
                    raise ValueError("Восстановите исходный результат и протокол первой приёмки.")
                self.directory.check(previous["reviewer"], previous["reviewer_profile"])
                if proof(self.task, args.proof) == previous["result_checksum"]:
                    raise ValueError("После возврата предъявите исправленный результат в отдельном файле.")
                if not (args.for_review or args.review or accepted_review):
                    raise ValueError("После возврата нужна независимая проверка через --for-review и --review.")
            binding = grant["digest"]
            peer = self.req.profile.get("review_work")
            details = {}
            if peer:
                reviewer = Registry(self.task, self.identity, self.ledger, self.directory, self.employee_required, self.service)
                reviewer.select(peer)
                verifier = reviewer.authorized()
                reviewer.ledger.require_funding(self.task.name, peer, verifier)
                binding = digest([binding, verifier["digest"]])
                evidence = self.method_evidence(self.work, peer)
                if evidence:
                    details["method_evidence"] = evidence
                    binding = digest([binding, evidence])
            if getattr(args, "review_of", None):
                if accepted_review:
                    raise ValueError("Для работы по графику используйте принятую проверку этапа.")
                check, accepted = self.accepted_protocol(args, grant)
                details.update(review_of=args.review_of, accepted=accepted)
            else:
                check = accepted_review or document(self.task.parents[1], self.task, args, grant["agent"], binding)
            if peer and (not check or check.get("reviewer") != verifier["agent"]):
                raise ValueError("Нужен протокол сотрудника с допуском к проверке " + peer)
            return self.event("finish", self.work, revision=self.rev, admission=grant["id"],
                              reason=text(args.reason, "reason"), proof=args.proof,
                              checksum=proof(self.task, args.proof), verification=check, **details)
        if args.agent not in self.candidates:
            raise ValueError("Укажите кандидата для текущей версии задания.")
        if args.action == "record":
            return self.record(args)
        return self.admit(args)
