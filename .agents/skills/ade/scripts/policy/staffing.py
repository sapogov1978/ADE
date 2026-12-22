"""Разрешения и журнал назначений одной задачи. Решения о подборе принимает служба команды."""

from datetime import datetime, timezone
import json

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
    actions.add_parser("status", help="Показать состав, назначения и решения")
    actions.add_parser("service", help="Получить инструкции кадровой службы")
    review = actions.add_parser("review", help="Подготовить заявки на проверку изменившихся методик")
    review.add_argument("--stage", required=True)
    policy = actions.add_parser("policy", help="Записать решение пользователя о режиме для этой задачи")
    policy.add_argument("permission", choices=PERMISSIONS)
    policy.add_argument("mode", choices=MODES)
    policy.add_argument("--decision", required=True)
    propose = actions.add_parser("propose", help="Предложить одно изменение")
    propose.add_argument("change", choices=(*PERMISSIONS, "release", "retire", "rollback"))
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
        for item in self.log:
            if item["change"] == "policy":
                self.modes[item["permission"]] = item["mode"]
            elif item["status"] == "applied":
                role = item["role"]
                if item["change"] == "release":
                    del self.members[role]
                    self.verified.pop(role, None)
                elif item["change"] == "recruitment":
                    self.members[role] = {}
                elif item["change"] == "retire":
                    del self.members[role][item["expertise"]]
                    del self.verified[role][item["expertise"]]
                else:
                    name = item["expertise"]
                    versions = self.verified.setdefault(role, {}).setdefault(name, [])
                    if item["change"] == "rollback":
                        versions.pop()
                        versions[-1] = item
                    else:
                        versions.append(item)
                    self.members[role][name] = item["candidate"]
                    self.last_verified[role, name] = item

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
            if (key in item.get("permissions", [permission(item["change"])])
                    and item.get("status") in ("pending", "testing")):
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
        name = item["expertise"]
        if (name in self.members[role]) != (change != "training"):
            raise ValueError("Для новой экспертизы выберите training. Для действующей выберите qualification_update.")
        if change == "retire":
            if name in self.required.get(role, []):
                raise ValueError("Нельзя снять начальную экспертизу команды.")
            item["version"] = self.members[role][name]["version"]
            return
        if change == "rollback":
            versions = self.verified.get(role, {}).get(name, [])
            if len(versions) < 2:
                raise ValueError("У назначения нет предыдущей проверенной редакции.")
            method = versions[-2]["candidate"]
        else:
            method = candidate(role, name, change)
        if "candidate" in item and item["candidate"] != method:
            raise ValueError("Редакция изменилась. Отклоните заявку и повторите проверку.")
        item.update(candidate=method, version=method["version"])

    def has_open_request(self, role):
        return any(r.get("role") == role and r["status"] in ("pending", "testing") for r in self.log)

    def propose(self, roles, candidate, *, change, role, stage, goal, reason, expertise=None, test=None):
        permissions = [permission(change)]
        if self.modes[permissions[0]] == "fixed":
            raise ValueError("Режим fixed запрещает это изменение.")
        item = dict(change=change, role=role, stage=required(stage), goal=required(goal),
                    reason=required(reason), at=now())
        if change in ("training", "qualification_update", "rollback"):
            item.update(expertise=required(expertise), test=required(test))
        elif change == "retire" and test is None:
            item.update(expertise=required(expertise))
        elif expertise is not None or test is not None:
            raise ValueError("Оформите обучение отдельной заявкой.")
        if self.has_open_request(role):
            raise ValueError("Сначала завершите открытую заявку по этой роли.")
        self.validate(item, roles, candidate)
        previous = self.last_verified.get((role, expertise))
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
        for role, name, latest in updates:
            if self.modes["qualification_update"] == "fixed":
                print(f"{role} · {name} — обновление запрещено.")
                continue
            if self.has_open_request(role):
                print(f"{role} · {name} — сначала завершите открытую заявку.")
                continue
            previous = self.last_verified.get((role, name))
            if not previous:
                print(f"{role} · {name} — служба должна предложить контрольное задание.")
                continue
            if self.reviewed(role, name, latest):
                print(f"{role} · {name} — редакция уже рассмотрена. Для повтора используйте propose.")
                continue
            number, item = self.propose(
                roles, candidate, change="qualification_update", role=role, expertise=name,
                stage=stage, goal=previous["goal"], test=previous["test"],
                reason=f"Изменились инструкции {name} для {role}.")
            print(f"#{number} {item['status']} · {role} · {name} · {item['version']}")

    def reviewed(self, role, name, latest):
        for entry in reversed(self.log):
            if entry.get("role") != role or entry.get("expertise") != name:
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
        elif args.action == "check" and status == "testing" and item.get("trial"):
            item.update(status="applied" if args.result == "pass" else "failed",
                        evidence=required(args.evidence), checked=now())
        else:
            raise ValueError("Проверьте этап заявки. До проверки получите инструкции через trial.")
        return item
