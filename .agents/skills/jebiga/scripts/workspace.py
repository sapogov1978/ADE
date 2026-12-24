"""Общая память проекта, версии зависимостей и локальные сообщения участников."""

from contextlib import contextmanager, nullcontext
from datetime import datetime, timezone
from graphlib import CycleError, TopologicalSorter
from hashlib import sha256
import json
import re
import sqlite3
import sys
from pathlib import Path
from types import SimpleNamespace

from teams import checked


COMMANDS = {"memory", "graph", "message"}
# Модуль регистрирует пространство имён и проверку действительности записи.
GUARDS = {}
ID = re.compile(r"[a-zA-Z0-9][a-zA-Z0-9_.-]{0,127}")
SCHEMA = """
CREATE TABLE entries(
  scope TEXT NOT NULL, name TEXT NOT NULL, version INTEGER NOT NULL,
  kind TEXT NOT NULL, author TEXT NOT NULL, source TEXT NOT NULL,
  body TEXT NOT NULL, dependencies TEXT NOT NULL, created TEXT NOT NULL,
  PRIMARY KEY(scope,name,version)
);
CREATE TABLE messages(
  id INTEGER PRIMARY KEY, task TEXT NOT NULL, sender TEXT NOT NULL, recipient TEXT NOT NULL,
  token TEXT NOT NULL, body TEXT NOT NULL, reference TEXT,
  reply_to INTEGER REFERENCES messages(id), created TEXT NOT NULL, acknowledged TEXT,
  UNIQUE(task,sender,token)
);
CREATE INDEX inbox ON messages(task,recipient,acknowledged);
PRAGMA user_version = 1;
"""


def commands(parser):
    memory = parser.add_parser("memory", help="Сохранить и найти сведения проекта или задачи")
    memory.add_argument("scope", help="project или номер задачи")
    actions = memory.add_subparsers(dest="action", required=True)
    check = actions.add_parser("check", help="Проверить версии и все зависимости перед использованием")
    check.add_argument("refs", nargs="+", metavar="SCOPE:KEY@VERSION")
    for action in ("put", "get", "history", "find"):
        sub = actions.add_parser(action)
        if action == "find":
            sub.add_argument("query", nargs="?", default="")
        else:
            sub.add_argument("name")
        if action == "put":
            sub.add_argument("--base", type=int, default=0)
            sub.add_argument("--author", required=True)
            sub.add_argument("--kind", required=True)
            sub.add_argument("--source", required=True)
            links = sub.add_mutually_exclusive_group()
            links.add_argument("--depends", action="append", metavar="SCOPE:KEY@VERSION")
            links.add_argument("--clear-dependencies", action="store_true")
        if action == "get":
            sub.add_argument("--version", type=int)
    graph = parser.add_parser("graph", help="Показать связи и последствия изменений")
    graph.add_argument("scope")
    graph.add_argument("--impact", metavar="SCOPE:KEY")
    graph.add_argument("--mermaid", action="store_true")
    messages = parser.add_parser("message", help="Локальная переписка участников задачи")
    messages.add_argument("scope")
    actions = messages.add_subparsers(dest="action", required=True)
    send = actions.add_parser("send")
    send.add_argument("--from", dest="sender", required=True)
    send.add_argument("--to", dest="recipient", required=True)
    send.add_argument("--key", required=True, help="Ключ для повторной отправки без дубликата")
    send.add_argument("--ref", metavar="SCOPE:KEY@VERSION")
    send.add_argument("--reply-to", type=int)
    inbox = actions.add_parser("inbox")
    inbox.add_argument("recipient")
    inbox.add_argument("--all", action="store_true")
    actions.add_parser("sent").add_argument("sender")
    ack = actions.add_parser("ack")
    ack.add_argument("recipient")
    ack.add_argument("id", type=int)


def now():
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def identifier(value):
    if not ID.fullmatch(value):
        raise ValueError("Нужен идентификатор из латинских букв, цифр, точек, дефисов или подчёркиваний.")
    return value


@contextmanager
def database(root, write=False):
    path = checked(root / "workspace.sqlite")
    for suffix in ("-wal", "-journal", "-shm"):
        checked(root / (path.name + suffix))
    if write:
        root.mkdir(exist_ok=True)
    try:
        db = sqlite3.connect(path if write or path.exists() else ":memory:", isolation_level=None)
        try:
            db.row_factory = sqlite3.Row
            db.execute("PRAGMA foreign_keys=ON")
            db.execute("BEGIN IMMEDIATE" if write else "BEGIN")
            version = db.execute("PRAGMA user_version").fetchone()[0]
            if version == 0 and not db.execute("SELECT 1 FROM sqlite_master").fetchone():
                for statement in SCHEMA.strip().split(";"):
                    if statement.strip():
                        db.execute(statement)
            elif version != 1:
                raise ValueError("Неизвестная схема workspace.sqlite. Данные сохранены.")
            yield db
            db.commit()
        finally:
            db.close()
    except sqlite3.Error as error:
        raise ValueError(f"Не удалось открыть или обновить память проекта. {error}") from error


def entry(row):
    item = dict(row)
    item["dependencies"] = json.loads(item["dependencies"])
    return item


def latest(db, scope):
    # Только модуль, который ведёт запись, читает её содержимое при проверке.
    query = """SELECT scope, name, version, kind, dependencies,
                      CASE WHEN kind GLOB 'managed.*' THEN body END AS managed_body FROM entries
               JOIN (SELECT scope, name, MAX(version) AS version FROM entries
                     WHERE ?='project' OR scope IN ('project',?) GROUP BY scope,name)
               USING(scope,name,version) ORDER BY scope,name"""
    nodes = {}
    root = None
    for row in db.execute(query, (scope, scope)):
        node = nodes[row["scope"] + ":" + row["name"]] = entry(row)
        body = node.pop("managed_body")
        if not node["kind"].startswith("managed."):
            continue
        guard = GUARDS.get(node["kind"].removeprefix("managed."))
        if not guard:
            node["invalid"] = "Отсутствует модуль проверки записи."
            continue
        if root is None:
            root = Path(db.execute("PRAGMA database_list").fetchone()[2]).parent
        try:
            guard(root, node["scope"], body)
        except (ValueError, OSError) as error:
            node["invalid"] = str(error)
    return nodes


def analyse(nodes):
    try:
        order = TopologicalSorter({k: v["dependencies"] for k, v in nodes.items()}).static_order()
        for key in order:
            if key not in nodes:
                raise ValueError("Утеряна зависимость " + key)
            node = nodes[key]
            node["stale"] = [dep for dep, version in node["dependencies"].items()
                             if nodes[dep]["version"] != version or nodes[dep]["stale"]]
            if node.get("invalid"):
                node["stale"].append(key)
    except CycleError as error:
        raise ValueError("Цикл зависимостей — " + " → ".join(error.args[1])) from error


def reference(value, scope):
    key, _, version = value.rpartition("@")
    area, _, name = key.partition(":")
    if area not in ("project", scope) or not ID.fullmatch(name) or not re.fullmatch(r"[1-9][0-9]{0,17}", version):
        raise ValueError("Укажите область, ключ и версию записи проекта или этой задачи, например project:goal@1.")
    return key, int(version)


class StaleBasis(ValueError):
    """Основание отсутствует или требует пересмотра."""


class Basis:
    """Один снимок графа для проверки всех оснований операции."""

    def __init__(self, db, scope):
        self.scope = scope
        self.nodes = latest(db, scope)
        analyse(self.nodes)

    def check(self, refs):
        if not isinstance(refs, list) or not all(isinstance(ref, str) for ref in refs):
            raise ValueError("Укажите список ссылок на версии записей.")
        seen = set()
        for ref in refs:
            key, version = reference(ref, self.scope)
            if key in seen:
                raise ValueError("Повтор зависимости " + key)
            seen.add(key)
            node = self.nodes.get(key)
            if not node:
                raise StaleBasis("Отсутствует основание " + ref)
            if version != node["version"]:
                raise StaleBasis(f"Устарело основание {ref}. Текущая версия — {key}@{node['version']}.")
            if node.get("invalid"):
                raise StaleBasis(f"Устарело основание {ref}. " + node["invalid"])
            if node["stale"]:
                raise StaleBasis(f"Устарело основание {ref}. Сверьте зависимости — " + ", ".join(node["stale"]))


def basis(task):
    with database(task.parents[1]) as db:
        return Basis(db, task.name)


def memory(db, args, body, *, owner=None):
    scope = args.scope
    if args.action == "check":
        Basis(db, scope).check(args.refs)
        return {"current": True, "refs": args.refs}
    if args.action in ("find", "get"):
        nodes = Basis(db, scope).nodes

        def described(row):
            item = entry(row)
            node = nodes[scope + ":" + item["name"]]
            item["current"] = item["version"] == node["version"] and not node["stale"]
            return item

    if args.action == "find":
        query = """SELECT * FROM entries JOIN
                   (SELECT name,MAX(version) AS version FROM entries WHERE scope=? GROUP BY name)
                   USING(name,version) WHERE scope=? ORDER BY name"""
        return [described(row) for row in db.execute(query, (scope, scope))
                if any(args.query.casefold() in row[field].casefold() for field in ("name", "kind", "body", "source"))]
    name = identifier(args.name)
    rows = db.execute("SELECT * FROM entries WHERE scope=? AND name=? ORDER BY version DESC", (scope, name))
    if args.action == "history":
        return [entry(row) for row in rows]
    if args.action == "get":
        for row in rows:
            if args.version is None or args.version == row["version"]:
                return described(row)
        raise ValueError("Запись или версия отсутствует.")
    head = rows.fetchone()
    prefix = name.partition(".")[0]
    if owner is None:
        if (args.kind.startswith("managed.") or (head and head["kind"].startswith("managed."))
                or ("." in name and prefix in GUARDS)):
            raise ValueError("Изменяйте запись через модуль, который её ведёт.")
    elif (owner not in GUARDS or not name.startswith(owner + ".") or args.kind != "managed." + owner
          or (head and head["kind"] != args.kind)):
        raise ValueError("Проверьте владельца записи в памяти.")
    current = head["version"] if head else 0
    if current != args.base:
        raise ValueError(f"Текущая версия {current}. Сверьте изменения до записи через --base.")
    if not args.source.strip():
        raise ValueError("Укажите источник записи.")
    nodes = latest(db, scope)
    key = scope + ":" + name
    links = nodes.get(key, {}).get("dependencies", {})
    if args.depends or args.clear_dependencies:
        links = {}
        for ref in args.depends or []:
            parent, version = reference(ref, scope)
            if parent in links:
                raise ValueError("Повтор зависимости " + parent)
            links[parent] = version
    nodes[key] = dict(version=current + 1, dependencies=links)
    analyse(nodes)
    if nodes[key]["stale"]:
        raise ValueError("Сверьте исходные записи и укажите текущие версии через --depends.")
    db.execute("INSERT INTO entries VALUES(?,?,?,?,?,?,?,?,?)",
               (scope, name, current + 1, identifier(args.kind), identifier(args.author), args.source.strip(),
                body, json.dumps(links, sort_keys=True), now()))
    return dict(key=key, version=current + 1, dependencies=links)


def graph(db, args):
    nodes = latest(db, args.scope)
    analyse(nodes)
    if args.impact:
        if args.impact not in nodes:
            raise ValueError("Узел отсутствует в графе.")
        edges = {}
        for key, node in nodes.items():
            for dep in node["dependencies"]:
                edges.setdefault(dep, []).append(key)
        pending, seen = [args.impact], set()
        while pending:
            key = pending.pop()
            if key not in seen:
                seen.add(key)
                pending.extend(edges.get(key, []))
        nodes = {key: node for key, node in nodes.items() if key in seen}
    if not args.mermaid:
        return nodes
    names = {key: f"n{i}" for i, key in enumerate(nodes)}
    lines = ["flowchart LR"]
    for key, node in nodes.items():
        lines.append(f'    {names[key]}["{key}@{node["version"]}"]')
        if node["stale"]:
            lines.append(f'    style {names[key]} fill:#ffd9b3,color:#111')
        for dep in node["dependencies"]:
            if dep in names:
                lines.append(f"    {names[dep]} --> {names[key]}")
    return "\n".join(lines)


def message(db, args, body, members):
    if args.action == "sent":
        if args.sender not in members:
            raise ValueError("Отправитель не участвует в задаче.")
        return [dict(r) for r in db.execute("SELECT * FROM messages WHERE task=? AND sender=? ORDER BY id",
                                            (args.scope, args.sender))]
    task, recipient = args.scope, args.recipient
    if recipient not in members:
        raise ValueError("Получатель не участвует в задаче.")
    if args.action == "inbox":
        rows = db.execute("""SELECT * FROM messages WHERE task=? AND recipient=?
                             AND (? OR acknowledged IS NULL) ORDER BY id""", (task, recipient, args.all))
        return [dict(row) for row in rows]
    if args.action == "ack":
        positive(args.id)
        changed = db.execute("""UPDATE messages SET acknowledged=COALESCE(acknowledged,?)
                                WHERE task=? AND recipient=? AND id=?""", (now(), task, recipient, args.id))
        if changed.rowcount != 1:
            raise ValueError("Нет сообщения с таким номером для этого получателя.")
        return dict(id=args.id, recipient=recipient, acknowledged=True)
    if args.sender not in members or args.sender == recipient:
        raise ValueError("Нужны два разных участника задачи.")
    identifier(args.key)
    previous = db.execute("SELECT * FROM messages WHERE task=? AND sender=? AND token=?",
                          (task, args.sender, args.key)).fetchone()
    if previous:
        if (previous["recipient"], previous["body"], previous["reference"], previous["reply_to"]) != (
                recipient, body, args.ref, args.reply_to):
            raise ValueError("Ключ уже использован для другого сообщения.")
        return dict(id=previous["id"], duplicate=True)
    if args.ref is not None:
        key, version = reference(args.ref, task)
        if not db.execute("SELECT 1 FROM entries WHERE scope=? AND name=? AND version=?",
                          (*key.split(":"), version)).fetchone():
            raise ValueError("Нет указанной версии записи.")
    if args.reply_to is not None:
        positive(args.reply_to)
        if not db.execute("SELECT 1 FROM messages WHERE task=? AND id=? AND recipient=? AND sender=?",
                          (task, args.reply_to, args.sender, recipient)).fetchone():
            raise ValueError("Ответ должен относиться к сообщению от этого участника в этой задаче.")
    row = db.execute("""INSERT INTO messages(task,sender,recipient,token,body,reference,reply_to,created)
                        VALUES(?,?,?,?,?,?,?,?)""", (task, args.sender, recipient, args.key, body, args.ref,
                                                      args.reply_to, now()))
    return dict(id=row.lastrowid, duplicate=False)


def notice_key(topic, recipient):
    return sha256(json.dumps([identifier(topic), recipient]).encode()).hexdigest() + "."


def latest_notice(db, scope, source, topic, recipient):
    return db.execute(
        """SELECT id,body,reference,acknowledged FROM messages WHERE task=? AND sender=? AND recipient=?
           AND token GLOB ? ORDER BY id DESC LIMIT 1""",
        (scope, "!" + identifier(source), recipient, notice_key(topic, recipient) + "*")
    ).fetchone()


def notify(db, scope, source, topic, recipient, members, body, *, ref=None, clear=False):
    """Доставить новое состояние темы. Повторная сверка сохраняет подтверждение получателя."""
    sender = "!" + identifier(source)
    if recipient not in members or not body.strip():
        raise ValueError("Проверьте получателя и содержание уведомления.")
    previous = latest_notice(db, scope, source, topic, recipient)
    if previous is None and clear:
        return None
    if previous and (previous["body"], previous["reference"]) == (body, ref):
        return dict(id=previous["id"], duplicate=True)
    key = notice_key(topic, recipient) + str(previous["id"] if previous else 0)
    args = SimpleNamespace(scope=scope, action="send", sender=sender, recipient=recipient, key=key,
                           ref=ref, reply_to=None)
    return message(db, args, body, {*members, sender})


def positive(value):
    if not 0 < value < 2**63:
        raise ValueError("Неверный номер сообщения.")


def run(root, args, open_task, participants, lock):
    task = None
    if args.command == "message" or args.scope != "project":
        task, _ = open_task(args.scope)
    action = getattr(args, "action", "")
    body = sys.stdin.read().strip() if action in ("put", "send") else None
    if body == "":
        raise ValueError("Передайте непустой текст через стандартный ввод.")
    guard = nullcontext()
    if action == "put":
        root.mkdir(exist_ok=True)
        guard = lock(root, "project.lock", timeout=5)
    elif args.command == "message":
        guard = lock(task, timeout=5)
    with guard, database(root, action in ("put", "send", "ack")) as db:
        if args.command == "memory":
            result = memory(db, args, body)
        elif args.command == "graph":
            result = graph(db, args)
        else:
            result = message(db, args, body, participants(task))
    print(result if isinstance(result, str) else json.dumps(result, ensure_ascii=False, indent=2))


def summary(root, scope):
    if not checked(root / "workspace.sqlite").exists():
        return
    with database(root) as db:
        nodes = latest(db, scope)
        analyse(nodes)
        stale = [k for k, n in nodes.items() if n["stale"]]
        unread = dict(db.execute("""SELECT recipient,COUNT(*) FROM messages WHERE task=?
                                   AND acknowledged IS NULL GROUP BY recipient""", (scope,)))
        print(f"Записей памяти — {len(nodes)}. Требуют сверки — {json.dumps(stale, ensure_ascii=False)}")
        print("Входящие — " + json.dumps(unread, ensure_ascii=False))


def delivery(root, scope, role):
    if not checked(root / "workspace.sqlite").exists():
        return
    with database(root) as db:
        ids = [row[0] for row in db.execute("""SELECT id FROM messages WHERE task=? AND recipient=?
                                             AND acknowledged IS NULL ORDER BY id""", (scope, role))]
        if ids:
            print("Неподтверждённые сообщения — " + json.dumps(ids))
