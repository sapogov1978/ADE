"""Разрешения и журнал назначений одной задачи. Решения о подборе принимает служба команды."""

from datetime import datetime, timezone
import json

from teams import checked, MODES, PERMISSIONS, ROLE


def commands(parser):
    staff = parser.add_parser("staff", help="Управлять назначениями в задаче")
    staff.add_argument("task")
    actions = staff.add_subparsers(dest="action", required=True)
    actions.add_parser("status", help="Показать состав, назначения и решения")
    actions.add_parser("service", help="Получить инструкции кадровой службы")
    policy = actions.add_parser("policy", help="Записать решение пользователя о режиме для этой задачи")
    policy.add_argument("permission", choices=PERMISSIONS)
    policy.add_argument("mode", choices=MODES)
    policy.add_argument("--decision", required=True)
    propose = actions.add_parser("propose", help="Предложить одно изменение")
    propose.add_argument("change", choices=(*PERMISSIONS, "release"))
    propose.add_argument("role")
    propose.add_argument("expertise", nargs="?")
    for key in ("stage", "reason", "goal"):
        propose.add_argument("--" + key, required=True)
    propose.add_argument("--test", help="Контрольное задание и критерий успеха")
    for name in ("approve", "reject", "trial", "check"):
        command = actions.add_parser(name)
        command.add_argument("number", type=int)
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
    return "recruitment" if change == "release" else change


class Roster:
    """Восстановить действующие назначения из начального состава и применённых решений."""

    def __init__(self, task, team):
        self.path = checked(task / "staffing.json")
        self.rules = team.config["staffing"]
        self.initial = team.participants
        self.members = {role: dict.fromkeys(team.config.get("expertise", {}).get(role, []))
                        for role in self.initial}
        self.modes = {key: self.rules[key] for key in PERMISSIONS}
        self.log = json.loads(self.path.read_text(encoding="utf-8")) if self.path.exists() else []
        if not isinstance(self.log, list) or not all(isinstance(item, dict) for item in self.log):
            raise ValueError(f"Проверьте журнал назначений — {self.path}")
        try:
            self.restore()
        except (KeyError, TypeError) as error:
            raise ValueError(f"Проверьте журнал назначений — {self.path}") from error

    def restore(self):
        for item in self.log:
            if item["change"] == "policy":
                self.modes[item["permission"]] = item["mode"]
            elif item["status"] == "applied":
                role = item["role"]
                if item["change"] == "release":
                    del self.members[role]
                elif item["change"] == "recruitment":
                    self.members[role] = {}
                else:
                    self.members[role][item["expertise"]] = item["candidate"]

    def require_member(self, role, methods=()):
        if role not in self.members or set(methods) - self.members[role].keys():
            raise ValueError("Назначение отсутствует. Используйте staff с номером задачи и действием propose.")

    def status(self, topics, history=False):
        print("Кадровая служба — " + self.rules["service"])
        print("Режимы — " + ", ".join(f"{k}={v}" for k, v in self.modes.items()))
        if "max_members" in self.rules:
            print(f"Лимит участников — {self.rules['max_members']}")
        for role, methods in self.members.items():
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
            if permission(item["change"]) == key and item.get("status") in ("pending", "testing"):
                item.update(status="cancelled", closed=now())
        self.log.append(dict(change="policy", permission=key, mode=args.mode, decision=decision, at=now()))

    def validate(self, item, roles, candidate):
        change, role = item["change"], item["role"]
        if not ROLE.fullmatch(role) or role == self.rules["service"] or role not in roles:
            raise ValueError(f"Нужна доступная роль исполнителя — {role}.")
        if change == "recruitment":
            if role in self.members:
                raise ValueError("Роль уже входит в команду.")
            if "max_members" in self.rules and len(self.members) >= self.rules["max_members"]:
                raise ValueError("Достигнут лимит участников команды.")
            return
        self.require_member(role)
        if change == "release":
            if role in self.initial:
                raise ValueError("Сохраните начальный состав команды.")
            return
        name = item.get("expertise")
        if (name in self.members[role]) != (change == "qualification_update"):
            raise ValueError("Для новой экспертизы выберите training. Для действующей выберите qualification_update.")
        method = candidate(role, name, change)
        if "candidate" in item and item["candidate"] != method:
            raise ValueError("Редакция изменилась. Отклоните заявку и повторите проверку.")
        item.update(candidate=method, version=method["version"])

    def propose(self, args, roles, candidate):
        mode = self.modes[permission(args.change)]
        if mode == "fixed":
            raise ValueError("Режим fixed запрещает это изменение.")
        item = dict(change=args.change, role=args.role, mode=mode, stage=required(args.stage),
                    goal=required(args.goal), reason=required(args.reason), at=now())
        if args.change in ("training", "qualification_update"):
            item.update(expertise=required(args.expertise), test=required(args.test))
        elif args.expertise is not None or args.test is not None:
            raise ValueError("Оформите обучение отдельной заявкой.")
        if any(r.get("role") == args.role and r["status"] in ("pending", "testing") for r in self.log):
            raise ValueError("Сначала завершите открытую заявку по этой роли.")
        self.validate(item, roles, candidate)
        item["status"] = "pending" if mode == "approval" else self.next_status(item)
        self.log.append(item)
        return len(self.log), item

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
        elif args.action == "check" and status == "testing" and item.get("trial"):
            item.update(status="applied" if args.result == "pass" else "failed",
                        evidence=required(args.evidence), checked=now())
        else:
            raise ValueError("Проверьте этап заявки. До проверки получите инструкции через trial.")
        return item
