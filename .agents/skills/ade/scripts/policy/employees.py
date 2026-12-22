"""Версии профилей сотрудников проекта. Запись не даёт членства в команде или допуска."""

from datetime import datetime, timezone
import json

import runtime
from teams import NAME, ROLE, checked, strings
from .qualification import IDENT, digest, text


def commands(parser):
    cmd = parser.add_parser("employee", help="Управлять профилями сотрудников проекта")
    actions = cmd.add_subparsers(dest="action", required=True)
    actions.add_parser("list")
    for action in ("show", "register", "revise"):
        sub = actions.add_parser(action)
        sub.add_argument("agent")
        if action == "show":
            view = sub.add_mutually_exclusive_group()
            view.add_argument("--history", action="store_true")
            view.add_argument("--task", help="Показать назначение, экспертизы и допуски в задаче")
            continue
        if action == "register":
            sub.add_argument("role")
        source = sub.add_mutually_exclusive_group(required=True)
        source.add_argument("--runtime", help="Закрепить текущую конфигурацию среды")
        source.add_argument("--manual", action="store_true", help="Передавать задания вручную")
        sub.add_argument("--access", action="append", default=[])
        sub.add_argument("--cost")
        sub.add_argument("--availability")
        sub.add_argument("--basis", required=True, help="Основание записи или изменения профиля")


class Directory:
    def __init__(self, root):
        self.root = root
        self.path = checked(root / "employees.json")
        self.log = json.loads(self.path.read_text(encoding="utf-8")) if self.path.exists() else []
        self.current = {}
        if not isinstance(self.log, list):
            raise ValueError("Проверьте журнал сотрудников.")
        for row in self.log:
            if not isinstance(row, dict):
                raise ValueError("Проверьте запись сотрудника.")
            agent = text(row.get("agent"), "agent", IDENT)
            role = text(row.get("role"), "role", ROLE)
            old = self.current.get(agent)
            if (row.get("version") != (old["version"] + 1 if old else 1)
                    or old and role != old["role"]
                    or row.get("digest") != digest({k: v for k, v in row.items() if k != "digest"})):
                raise ValueError("Проверьте версию и содержимое профиля сотрудника.")
            self.current[agent] = row

    def get(self, agent):
        if agent not in self.current:
            raise ValueError("Сотрудник отсутствует в проекте. Проверьте employee list.")
        return self.current[agent]

    def check(self, agent, version=None):
        row = self.get(agent)
        if version is not None and version != row["digest"]:
            raise ValueError("Профиль сотрудника изменился. Повторите подбор для новой версии.")
        config = row["runtime"]
        if config and runtime.profile(self.root, config["name"]) != config:
            raise ValueError("Профиль среды изменился. Проверьте конфигурацию сотрудника через employee show.")
        return row

    def run(self, args):
        if args.action == "list":
            return list(self.current.values())
        agent = text(args.agent, "agent", IDENT)
        if args.action == "show":
            row = self.get(agent)
            return [r for r in self.log if r["agent"] == agent] if args.history else row
        if args.action == "register":
            if agent.casefold() in {key.casefold() for key in self.current}:
                raise ValueError("Сотрудник уже зарегистрирован. Для новой версии используйте employee revise.")
            role, version = text(args.role, "role", ROLE), 1
        else:
            old = self.get(agent)
            role, version = old["role"], old["version"] + 1
        config = runtime.profile(self.root, args.runtime) if args.runtime is not None else None
        row = dict(agent=agent, role=role, version=version, runtime=config,
                   access=strings({"access": args.access}, "access", NAME),
                   availability=args.availability, cost=args.cost, basis=text(args.basis, "basis"),
                   at=datetime.now(timezone.utc).isoformat(timespec="seconds"))
        row["digest"] = digest(row)
        self.log.append(row)
        return row
