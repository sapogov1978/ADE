"""Разрешения и журнал назначений одной задачи. Решения о подборе принимает служба команды."""

from datetime import datetime, timezone
import json
from pathlib import Path

from teams import checked, ROLE


PERMISSIONS = ("recruitment", "training", "qualification_update")
MODES = ("fixed", "approval", "automatic")


def same_method(left, right):
    """Версия пакета может измениться без изменения методики для этой роли."""
    return (left["instructions"] == right["instructions"]
            and set(left.get("develops", ())) == set(right.get("develops", ())))


def commands(parser):
    staff = parser.add_parser("staff", help="Управлять назначениями в задаче")
    staff.add_argument("task")
    actions = staff.add_subparsers(dest="action", required=True)
    from . import workplan
    workplan.commands(actions)
    actions.add_parser("status", help="Показать состав, назначения и решения")
    actions.add_parser("service", help="Получить инструкции кадровой службы")
    actions.add_parser("methods", help="Показать кадровые методики команды")
    assess = actions.add_parser("assess", help="Подобрать кадровые методики по наблюдениям")
    assess.add_argument("file", type=Path, help="Файл JSON с наблюдениями по работам")
    assess.add_argument("--cohort", help="Показать опыт проекта по сопоставимым работам")
    assess.add_argument("--issuer", required=True, help="Кадровая служба команды")
    match = actions.add_parser("match", help="Подобрать сотрудников сразу для нескольких заданий")
    match.add_argument("--full", action="store_true", help="Показать все конфигурации и причины исключения")
    match.add_argument("works", nargs="+", metavar="ЗАДАНИЕ")
    match.add_argument("--issuer", required=True, help="Кадровая служба команды")
    develop = actions.add_parser("develop", help="Подготовить новую экспертизу для пробела из staff match")
    develop.add_argument("work")
    develop.add_argument("employee")
    develop.add_argument("--issuer", required=True)
    develop.add_argument("--service-task", required=True, help="Задача с допусками методолога и рецензента")
    develop.add_argument("--proposal", type=Path, help="Ответ методолога в JSON")
    develop.add_argument("--review", type=Path, help="Заключение рецензента в JSON")
    develop.add_argument("--auto", action="store_true", help="Опросить две допущенные локальные модели")
    develop.add_argument("--test", help="Отдельное контрольное задание кадровой службы для обучения")
    match.add_argument("--apply", metavar="РЕДАКЦИЯ", help="Выполнить предложенный кадровый шаг")
    issue = actions.add_parser("issue", allow_abbrev=False, help="Выдать контрольное задание сотруднику")
    issue.add_argument("work")
    issue.add_argument("agent")
    issue.add_argument("--issuer", required=True, help="Кадровая служба команды")
    issue.add_argument("--case", required=True, help="Файл задания внутри каталога задачи")
    issue.add_argument("--plan", type=Path, help="Выбор методик до испытания, JSON в формате staff assess")
    issue.add_argument("--cohort", help="Группа сопоставимых работ для оценки подбора")
    outcome = actions.add_parser("outcome", help="Записать результат первой приёмки после допуска")
    outcome.add_argument("work")
    outcome.add_argument("verdict", choices=("accepted", "rework", "failed"))
    outcome.add_argument("--admission", type=int, required=True)
    outcome.add_argument("--issuer", required=True)
    outcome.add_argument("--reviewer", required=True, help="Независимый сотрудник, проверивший результат")
    outcome.add_argument("--proof", required=True, help="Протокол приёмки в задаче")
    outcome.add_argument("--quote", required=True, help="Точная цитата из протокола")
    outcome.add_argument("--result", help="Проверенный файл первой попытки при отказе или доработке")
    outcome.add_argument("--cause", choices=("skill", "input", "criteria", "tools", "review", "unknown"))
    evaluate = actions.add_parser("evaluate", help="Рассмотреть предложение ведущего о вкладе участника")
    evaluate.add_argument("file", type=Path)
    evaluate.add_argument("--issuer", required=True)
    evaluate.add_argument("--base", type=int, required=True)
    report = actions.add_parser("effectiveness", help="Сопоставить решения службы с результатами работы")
    report.add_argument("--project", action="store_true", help="Включить задачи проекта с той же службой")
    report.add_argument("--issuer", required=True)
    from . import verification
    verification.options(report)
    review = actions.add_parser("review", help="Подготовить заявки на проверку изменившихся методик")
    review.add_argument("--stage", required=True)
    policy = actions.add_parser("policy", help="Записать решение пользователя о режиме для этой задачи")
    policy.add_argument("permission", choices=PERMISSIONS)
    policy.add_argument("mode", choices=MODES)
    policy.add_argument("--decision", required=True)
    propose = actions.add_parser("propose", help="Предложить одно изменение")
    propose.add_argument("change", choices=(*PERMISSIONS, "release", "retire", "rollback"))
    propose.add_argument("role")
    propose.add_argument("--employee", help="Идентификатор сотрудника проекта")
    propose.add_argument("expertise", nargs="?")
    for key in ("stage", "reason", "goal"):
        propose.add_argument("--" + key, required=True)
    propose.add_argument("--test", help="Контрольное задание и критерий успеха")
    for name in ("approve", "reject", "trial", "check"):
        command = actions.add_parser(name)
        command.add_argument("number", type=int)
        if name in ("trial", "check"):
            command.add_argument("--issuer", required=True)
        if name in ("approve", "reject"):
            command.add_argument("--decision", required=True)
        if name == "check":
            command.add_argument("result", choices=("pass", "fail"))
            command.add_argument("--evidence", required=True)


def now():
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def required(value):
    if not value or not value.strip():
        raise ValueError("Заполните обоснование, решение или результат проверки.")
    return value.strip()


def permission(change):
    return {"release": "recruitment", "retire": "training",
            "rollback": "qualification_update"}.get(change, change)


class Roster:
    """Восстановить действующие назначения из начального состава и применённых решений."""

    def __init__(self, task, team):
        self.path = checked(task / "staffing.json")
        self.rules = team.config["staffing"]
        self.initial = team.participants
        self.required = team.config.get("expertise", {})
        self.members = {role: dict.fromkeys(self.required.get(role, [])) for role in self.initial}
        self.people = {}
        self.personal = {}
        self.named_roles = set()
        self.terms = {}
        self.verified = {}
        self.last_verified = {}
        self.modes = {key: self.rules[key] for key in PERMISSIONS}
        self.log = json.loads(self.path.read_text(encoding="utf-8")) if self.path.exists() else []
        if not isinstance(self.log, list) or not all(isinstance(item, dict) for item in self.log):
            raise ValueError(f"Проверьте журнал назначений — {self.path}")
        try:
            self.restore()
        except (IndexError, KeyError, TypeError) as error:
            raise ValueError(f"Проверьте журнал назначений — {self.path}") from error

    def restore(self):
        for number, item in enumerate(self.log, 1):
            if item["change"] == "policy":
                self.modes[item["permission"]] = item["mode"]
            elif item["status"] == "applied":
                role = item["role"]
                agent = item.get("employee")
                key = (role, agent)
                if item["change"] == "release":
                    if agent:
                        del self.people[agent]
                        del self.personal[agent]
                    if role not in self.initial and not self.for_role(role):
                        del self.members[role]
                    self.verified.pop(key, None)
                elif item["change"] == "recruitment":
                    self.terms[key] = number
                    self.members.setdefault(role, {})
                    if agent:
                        self.named_roles.add(role)
                        self.people[agent] = item["profile"]
                        self.personal.setdefault(agent, dict.fromkeys(self.required.get(role, [])))
                elif item["change"] == "retire":
                    del self.methods(role, agent)[item["expertise"]]
                    del self.verified[key][item["expertise"]]
                else:
                    name = item["expertise"]
                    versions = self.verified.setdefault(key, {}).setdefault(name, [])
                    if item["change"] == "rollback":
                        versions.pop()
                        versions[-1] = item
                    else:
                        versions.append(item)
                    self.methods(role, agent)[name] = item["candidate"]
                    self.last_verified[key, name] = item

    @property
    def addresses(self):
        return {"@" + agent for agent in self.people}

    def for_role(self, role):
        return [agent for agent, row in self.people.items() if row["role"] == role]

    def methods(self, role, agent):
        if agent is None:
            return self.members[role]
        if agent not in self.people or self.people[agent]["role"] != role:
            raise ValueError("Этот сотрудник не назначен на указанную роль.")
        return self.personal[agent]

    def subjects(self):
        for role in self.members:
            for agent in self.for_role(role) or [None]:
                yield role, agent, self.methods(role, agent)

    def require_member(self, role, methods=()):
        if role not in self.members or set(methods) - self.members[role].keys():
            raise ValueError("Назначение отсутствует. Используйте staff с номером задачи и действием propose.")

    def status(self, topics, history=False):
        print("Кадровая служба — " + self.rules["service"])
        print("Режимы — " + ", ".join(f"{k}={v}" for k, v in self.modes.items()))
        if "max_members" in self.rules:
            print(f"Лимит участников — {self.rules['max_members']}")
        for role, agent, methods in self.subjects():
            if agent:
                profile = self.people[agent]
                config = profile["runtime"]
                engine = f"{config['name']} · {config['model']}" if config else "ручная передача"
                print(f"Сотрудник {agent} · версия {profile['version']} · {engine}")
            names = [f"{name} ({info['version'] if info else topics[name][0]})"
                     for name, info in methods.items()]
            print(f"Участник {role} — " + (", ".join(names) or "базовая роль"))
            if history:
                available = sorted(name for name, (_, method) in topics.items()
                                   if name not in methods and role in method["instructions"])
                if available:
                    print(f"Совместимые экспертизы для {role} — " + ", ".join(available))
        for i, item in enumerate(self.log, 1):
            if history or item.get("status") in ("pending", "testing"):
                fields = {k: v for k, v in item.items() if k != "candidate"}
                print(f"#{i} " + json.dumps(fields, ensure_ascii=False))

    def policy(self, args):
        key = args.permission
        if self.rules[key] == "fixed" or args.mode == self.modes[key]:
            raise ValueError("Режим закреплён командой или уже действует.")
        decision = required(args.decision)
        for item in self.log:
            if (key in item.get("permissions", [permission(item["change"])])
                    and item.get("status") in ("pending", "testing")):
                item.update(status="cancelled", closed=now())
        self.log.append(dict(change="policy", permission=key, mode=args.mode, decision=decision, at=now()))

    def validate(self, item, roles, candidate):
        change, role = item["change"], item["role"]
        if not ROLE.fullmatch(role) or role == self.rules["service"] or role not in roles:
            raise ValueError(f"Нужна доступная роль исполнителя — {role}.")
        agent = item.get("employee")
        people = self.for_role(role)
        if change == "recruitment":
            if agent:
                profile = item["profile"]
                if profile["agent"] != agent or profile["role"] != role:
                    raise ValueError("Роль сотрудника расходится с заявкой.")
                if self.people.get(agent) == profile:
                    raise ValueError("Эта версия сотрудника уже входит в команду.")
            elif self.rules.get("employee_required"):
                raise ValueError("Для найма укажите зарегистрированного сотрудника через --employee.")
            elif role in self.members or role in self.named_roles:
                raise ValueError("Роль уже входит в команду или требует выбора сотрудника.")
            count = len(self.people) + sum(not self.for_role(r) for r in self.members)
            extra = role not in self.members or (bool(people) and agent not in people)
            if "max_members" in self.rules and count + int(extra) > self.rules["max_members"]:
                raise ValueError("Достигнут лимит участников команды.")
            return
        self.require_member(role)
        if not agent and role in self.named_roles:
            raise ValueError("Укажите действующего сотрудника через --employee.")
        methods = self.methods(role, agent)
        if change == "release":
            if role in self.initial and not agent:
                raise ValueError("Сохраните начальный состав команды.")
            return
        name = item["expertise"]
        if (name in methods) != (change != "training"):
            raise ValueError("Для новой экспертизы выберите training. Для действующей выберите qualification_update.")
        if change == "retire":
            if name in self.required.get(role, []):
                raise ValueError("Нельзя снять начальную экспертизу команды.")
            item["version"] = methods[name]["version"]
            return
        if change == "rollback":
            versions = self.verified.get((role, agent), {}).get(name, [])
            if len(versions) < 2:
                raise ValueError("У назначения нет предыдущей проверенной редакции.")
            method = versions[-2]["candidate"]
        else:
            method = candidate(role, name, change, agent)
        if "candidate" in item and item["candidate"] != method:
            raise ValueError("Редакция изменилась. Отклоните заявку и повторите проверку.")
        item.update(candidate=method, version=method["version"])

    def has_open_request(self, role):
        return any(r.get("role") == role and r["status"] in ("pending", "testing") for r in self.log)

    def propose(self, roles, candidate, *, change, role, stage, goal, reason, expertise=None, test=None, employee=None, profile=None):
        permissions = [permission(change)]
        if self.modes[permissions[0]] == "fixed":
            raise ValueError("Режим fixed запрещает это изменение.")
        item = dict(change=change, role=role, stage=required(stage), goal=required(goal),
                    reason=required(reason), at=now())
        if employee:
            item["employee"] = employee
            if change == "recruitment":
                item["profile"] = profile
        if change in ("training", "qualification_update", "rollback"):
            item.update(expertise=required(expertise), test=required(test))
        elif change == "retire" and test is None:
            item.update(expertise=required(expertise))
        elif expertise is not None or test is not None:
            raise ValueError("Оформите обучение отдельной заявкой.")
        if self.has_open_request(role):
            raise ValueError("Сначала завершите открытую заявку по этой роли.")
        self.validate(item, roles, candidate)
        previous = self.last_verified.get(((role, employee), expertise))
        if previous and "candidate" in item:
            item["previous_version"] = previous["version"]
            # Снятие и повторное назначение не должны обходить запрет на обновление.
            if change == "training" and not same_method(previous["candidate"], item["candidate"]):
                permissions.append("qualification_update")
        modes = {self.modes[key] for key in permissions}
        if "fixed" in modes:
            raise ValueError("Режим fixed запрещает смену редакции при повторном обучении.")
        mode = "approval" if "approval" in modes else "automatic"
        item.update(mode=mode, permissions=permissions)
        item["status"] = "pending" if mode == "approval" else self.next_status(item)
        self.log.append(item)
        return len(self.log), item

    def review(self, roles, candidate, stage, updates):
        """Повторить проверку только при наличии контрольного задания и новой редакции."""
        stage = required(stage)
        for role, agent, name, latest in updates:
            if self.modes["qualification_update"] == "fixed":
                print(f"{role} · {name} — обновление запрещено.")
                continue
            if self.has_open_request(role):
                print(f"{role} · {name} — сначала завершите открытую заявку.")
                continue
            previous = self.last_verified.get(((role, agent), name))
            if not previous:
                print(f"{role} · {name} — служба должна предложить контрольное задание.")
                continue
            if self.reviewed(role, agent, name, latest):
                print(f"{role} · {name} — редакция уже рассмотрена. Для повтора используйте propose.")
                continue
            number, item = self.propose(
                roles, candidate, change="qualification_update", role=role, expertise=name, employee=agent,
                stage=stage, goal=previous["goal"], test=previous["test"],
                reason=f"Изменились инструкции {name} для {role}.")
            print(f"#{number} {item['status']} · {role} · {name} · {item['version']}")

    def reviewed(self, role, agent, name, latest):
        for entry in reversed(self.log):
            if entry.get("role") != role or entry.get("employee") != agent or entry.get("expertise") != name:
                continue
            if entry["status"] in ("failed", "rejected", "applied") and "candidate" in entry:
                if same_method(entry["candidate"], latest):
                    return True
        return False

    @staticmethod
    def next_status(item):
        return "testing" if "candidate" in item else "applied"

    def decide(self, args, roles, candidate):
        if not 1 <= args.number <= len(self.log):
            raise ValueError("Нет заявки с таким номером.")
        item = self.log[args.number - 1]
        status = item.get("status")
        if status not in ("pending", "testing"):
            raise ValueError("Заявка закрыта или отсутствует.")
        if args.action == "reject":
            item.update(status="rejected", rejection=required(args.decision), closed=now())
            return item
        self.validate(item, roles, candidate)
        if args.action == "approve" and status == "pending":
            item.update(status=self.next_status(item), decision=required(args.decision), approved=now())
        elif args.action == "trial" and status == "testing":
            item["trial"] = now()
            item["issuer"] = args.issuer
        elif (args.action == "check" and status == "testing" and item.get("trial")
              and item.get("issuer") == args.issuer):
            item.update(status="applied" if args.result == "pass" else "failed",
                        evidence=required(args.evidence), checked=now())
        else:
            raise ValueError("Проверьте этап заявки. До проверки получите инструкции через trial.")
        return item
