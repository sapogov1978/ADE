"""Реестр проверок. Записи используют общую память и её граф зависимостей."""

from datetime import date
import json
from pathlib import Path
import re
from types import SimpleNamespace
from urllib.parse import urlsplit

import teams
import workspace
from . import governance, plan, practice, verification
from .qualification import IDENT, digest, proof, text

KIND = "managed.fact"
CONFIDENCE = ("very_low", "low", "medium", "high", "very_high")


def commands(parser):
    cmd = parser.add_parser("fact", help="Проверить утверждения, источники и зависимые решения")
    cmd.add_argument("task")
    actions = cmd.add_subparsers(dest="action", required=True)
    for action in ("methods", "list", "get", "history", "open", "submit", "review"):
        sub = actions.add_parser(action)
        if action not in ("methods", "list"):
            sub.add_argument("key")
        if action in ("open", "submit", "review"):
            sub.add_argument("file", type=Path)
            sub.add_argument("--base", type=int, required=True)


def day(value):
    result = date.fromisoformat(text(value, "дата"))
    if result.isoformat() != value:
        raise ValueError("Укажите дату в формате YYYY-MM-DD.")
    return result


def current_files(task, report):
    for src in report["sources"]:
        if not day(src["checked"]) <= date.today() <= day(src["valid_until"]):
            raise ValueError("Перепроверьте срок действия источника " + src["title"])
        if proof(task, src["snapshot"]) != src["sha256"]:
            raise ValueError("Изменилась копия источника " + src["snapshot"])


def guard(root, scope, body):
    """Граф проверяет только сохранённые данные. Сетевые запросы здесь исключены."""
    record = json.loads(body)
    if record["status"] != "resolved":
        raise ValueError("Нет действующего заключения по утверждению — " + record["status"])
    task = teams.checked(teams.checked(root / "tasks") / scope)
    check_conditions(task, record)
    current_files(task, record["report"])


def check_conditions(task, record):
    for name, checksum in record["conditions"].items():
        if proof(task, name) != checksum:
            raise ValueError("Изменилось основание выбора методики — " + name)


def rows(db, task, key=None):
    sql = "SELECT * FROM entries WHERE scope=? AND kind=?"
    params = [task.name, KIND]
    if key is not None:
        sql += " AND name=?"
        params.append("fact." + key)
    for row in db.execute(sql + " ORDER BY name,version", params):
        yield dict(json.loads(row["body"]), version=row["version"], at=row["created"],
                   ref=f"{task.name}:{row['name']}@{row['version']}")


def require_refs(task, refs):
    snapshot = workspace.basis(task)
    for ref in refs:
        key, _ = workspace.reference(ref, task.name)
        if not key.startswith(task.name + ":fact.") or snapshot.nodes.get(key, {}).get("kind") != KIND:
            raise ValueError("Проверьте ссылку на заключение.")
    snapshot.check(refs)


def gate(task):
    snapshot = workspace.basis(task)
    snapshot.check([f"{k}@{v['version']}" for k, v in snapshot.nodes.items() if v["kind"] == KIND])


def source(task, row):
    fields = ("title", "link", "snapshot", "locator", "quote", "origin", "checked", "valid_until", "stance", "reason")
    plan.fields(row, fields, ["version"])
    for key in row:
        text(row[key], key)
    if row["stance"] not in ("supports", "refutes", "context"):
        raise ValueError("Укажите отношение источника к утверждению.")
    name = row["snapshot"]
    if not name.startswith("evidence/") or not name.endswith((".txt", ".md", ".csv", ".json")):
        raise ValueError("Поместите текстовую копию источника в evidence/ внутри задачи.")
    url = row["link"]
    if url != name:
        address = urlsplit(url)
        host = (address.hostname or "").lower().rstrip(".")
        if (address.scheme != "https" or not host or "." not in host or address.username is not None
                or address.port == 0
                or re.search(r"[\s<>\\\x00-\x1f]", url)
                or host.endswith((".invalid", ".example", ".localhost", ".test"))
                or host in ("example.org", "example.net", "example.com")
                or host.endswith((".example.org", ".example.net", ".example.com"))):
            raise ValueError("Укажите адрес HTTPS исходного документа или путь к локальному источнику.")
    if not day(row["checked"]) <= date.today() <= day(row["valid_until"]):
        raise ValueError("Источник устарел или дата проверки ещё не наступила.")
    checksum = proof(task, name)
    content = teams.read_file(task, name)
    if row["quote"] not in content or proof(task, name) != checksum:
        raise ValueError("Сверьте дословную цитату с копией " + name)
    return dict(row, sha256=checksum)


def verdict(stances):
    values = set(stances)
    if "supports" in values and "refutes" in values:
        return "conflict"
    if "refutes" in values:
        return "refuted"
    if "supports" in values:
        return "confirmed"
    return "inconclusive"


def participant(state, team, work, claim, method, handoff, review=False):
    work = text(work, "work", IDENT)
    handoff(state.task, team, work)
    actor = practice.grant(state, method, work, review=review)
    profile = state.req.profile
    if profile["decision"] != claim["decision"] or profile["required"].get("fact_checking", 0) < (3 if review else 2):
        raise ValueError("Сверьте решение и уровень fact_checking для " + work)
    return dict(actor, revision=state.rev, role=state.admission["role"])


def open_claim(task, data, library):
    plan.fields(data, ["statement", "decision", "impact", "risk", "method", "scope", "conditions"], ["basis_refs"])
    for key in ("statement", "decision", "impact", "scope"):
        text(data[key], key)
    if data["risk"] not in ("low", "medium", "high"):
        raise ValueError("Укажите цену ошибки в risk — low, medium или high.")
    refs = plan.items(data.get("basis_refs", []), "basis_refs", True)
    data["basis_refs"] = [text(ref, "basis_refs") for ref in refs]
    method = practice.get(library, text(data["method"], "method", teams.NAME))
    conditions = data["conditions"]
    practice.exact(conditions, [*method["when"], *method["exclude"]])
    for key, item in conditions.items():
        expected = "confirmed" if key in method["when"] else "absent"
        if verification.fact_status(item) != expected:
            raise ValueError("Не выполнено условие выбора методики — " + key)
    files = verification.facts(task, {"selection": {"facts": conditions}})
    return dict(claim=data, method_digest=digest(method), conditions=files, status="open")


def submit(task, data, claim, method):
    plan.fields(data, ["work", "finding", "effect", "limits", "confidence", "grounds", "search", "sources",
                       "steps", "verdict"], ["single_source"])
    for key in ("finding", "effect", "limits", "grounds", "search"):
        text(data[key], key)
    if data["confidence"] not in CONFIDENCE:
        raise ValueError("Укажите степень уверенности.")
    steps = {step["id"]: step for step in method["practice"]["steps"]}
    practice.exact(data["steps"], steps)
    answers = set()
    for key, step in steps.items():
        answer = text(data["steps"][key], key)
        if answer in (step["action"], step["check"], step["output"]) or answer in answers:
            raise ValueError("Опишите отдельный результат каждого шага.")
        answers.add(answer)
    sources = [source(task, r) for r in plan.items(data["sources"], "sources", True)]
    result = verdict(s["stance"] for s in sources)
    if result != data["verdict"]:
        raise ValueError("Свидетельства дают другой результат — " + result)
    decisive = [s for s in sources if s["stance"] != "context"]
    verified = result in ("confirmed", "refuted")
    if verified and claim["risk"] == "high":
        if len(decisive) < 2:
            text(data.get("single_source"), "single_source")
        elif not any(all(a[k].strip().casefold().split("#")[0] != b[k].strip().casefold().split("#")[0]
                         for k in ("origin", "sha256", "link")) for a in decisive for b in decisive):
            raise ValueError("Не считайте копии одного источника независимыми подтверждениями.")
    verification.equations([data[k] for k in ("finding", "effect", "steps")])
    status = "pending" if verified else result
    return dict(data, sources=sources), status


def review(task, record, data):
    plan.fields(data, ["work", "revision", "decision", "stances", "reason", "countercheck", "verdict"])
    if data["decision"] not in ("approve", "reject") or data["revision"] != record["revision"]:
        raise ValueError("Проверьте решение и редакцию исследования.")
    for key in ("reason", "countercheck"):
        text(data[key], key)
    report = record["report"]
    current_files(task, report)
    stances = plan.items(data["stances"], "stances")
    if len(stances) != len(report["sources"]) or any(s not in ("supports", "refutes", "context") for s in stances):
        raise ValueError("Нужна оценка каждой цитаты по порядку.")
    if data["verdict"] != verdict(stances):
        raise ValueError("Вывод рецензента расходится с его оценками.")
    if data["decision"] == "approve" and stances != [s["stance"] for s in report["sources"]]:
        raise ValueError("Выводы расходятся. Верните проверку через reject.")
    return "resolved" if data["decision"] == "approve" else "disputed"


def run(api, state, team, args, handoff):
    task = state.task
    library = governance.catalog(team.files if team else {}, domain="facts")
    if not library:
        raise ValueError("Подключите компонент fact_checking при сборке команды.")
    if args.action == "methods":
        return governance.descriptions(library)
    key = None if args.action == "list" else text(args.key, "key", IDENT)
    write = args.action in ("open", "submit", "review")
    if write and teams.checked(task / "result.md").exists():
        raise ValueError("Задача завершена.")
    with workspace.database(api.STATE, write=write) as db:
        history = list(rows(db, task, key))
        if args.action == "history":
            return history
        if not write:
            current = {r["ref"].split("@")[0]: r for r in history}
            snapshot = workspace.Basis(db, task.name)
            for name, record in current.items():
                node = snapshot.nodes[name]
                record.update(current=not node["stale"], stale=node["stale"], issue=node.get("invalid"))
            if args.action == "list":
                return list(current.values())
            if not history:
                raise ValueError("Утверждение отсутствует.")
            return history[-1]
        previous = history[-1] if history else {}
        if args.base != previous.get("version", 0):
            raise ValueError("Сверьте текущую версию утверждения через fact get.")
        data = json.loads(teams.checked(args.file).read_text(encoding="utf-8"), object_pairs_hook=api.unique_fields)
        author = team.config["entry"]
        if args.action == "open":
            record = open_claim(task, data, library)
        else:
            if not previous:
                raise ValueError("Сначала зарегистрируйте утверждение через fact open.")
            claim = previous["claim"]
            check_conditions(task, previous)
            method = practice.get(library, claim["method"])
            if digest(method) != previous["method_digest"]:
                raise ValueError("Методика изменилась. Пересмотрите проверку.")
            if not isinstance(data, dict):
                raise ValueError("Передайте объект JSON.")
            actor = participant(state, team, data.get("work"), claim, method, handoff, args.action == "review")
            author = actor["agent"]
            record = dict(claim=claim, method_digest=digest(method), conditions=previous["conditions"])
            if args.action == "submit":
                if previous["status"] == "pending":
                    raise ValueError("Сначала завершите независимую проверку этой версии.")
                report, status = submit(task, data, claim, method)
                record.update(author=actor, report=report, status=status,
                              revision=digest([task.name, key, args.base, claim, actor, method, report]))
            else:
                if previous["status"] != "pending":
                    raise ValueError("Нет исследования для независимой проверки.")
                original = previous["author"]
                if original["agent"].casefold() == author.casefold():
                    raise ValueError("Автор не может проверить собственное исследование.")
                if participant(state, team, original["work"], claim, method, handoff) != original:
                    raise ValueError("Изменился допуск автора. Повторите проверку.")
                record.update(author=original, report=previous["report"], revision=previous["revision"],
                              reviewer=actor, review=data, status=review(task, previous, data))
        writer = SimpleNamespace(action="put", scope=task.name, name="fact." + key, base=args.base,
                                 kind=KIND, author=author, source=record["claim"]["decision"],
                                 depends=record["claim"]["basis_refs"], clear_dependencies=True)
        saved = workspace.memory(db, writer, json.dumps(record, ensure_ascii=False), owner="fact")
        return dict(record, version=saved["version"], ref=f"{saved['key']}@{saved['version']}")
