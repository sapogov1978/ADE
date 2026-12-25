"""Главы, решения заказчика и редакции общего документа задачи."""

import json
import re
import sqlite3
from contextlib import closing
from datetime import UTC, datetime
from fractions import Fraction
from pathlib import Path
from urllib.parse import urlsplit

from workspace import StaleBasis, analyse, basis

import teams

from . import budget, publications, verification
from .qualification import IDENT, digest, levels, proof, text

JOURNAL = "plan-history.json"


def commands(parser):
    cmd = parser.add_parser("plan", help="Согласовать главы, собрать документ и подготовить задания")
    cmd.add_argument("task")
    actions = cmd.add_subparsers(dest="action", required=True)
    for name in ("status", "history", "formats", "handoff"):
        actions.add_parser(name)
    verification.options(actions.add_parser("build"))
    for name in ("outline", "submit"):
        sub = actions.add_parser(name)
        verification.options(sub)
        if name == "submit":
            sub.add_argument("chapter")
        sub.add_argument("file", type=Path)
        sub.add_argument("--base", type=int, required=True)
    review = actions.add_parser("review")
    review.add_argument("chapter")
    review.add_argument("version", type=int)
    review.add_argument("decision", choices=["approve", "revise"])
    review.add_argument("--statement", required=True)
    review.add_argument("--share", action="store_true")
    preview = actions.add_parser("preview")
    preview.add_argument("chapter")
    preview.add_argument("--format", choices=("pdf", "html"), default="html")
    publish = actions.add_parser("publish")
    publish.add_argument("name")
    publish.add_argument("--format", choices=("pdf", "html"), default="html")
    publish.add_argument("--request")
    inspect = actions.add_parser("inspect", help="Сверить выпуск с журналом и текущим планом")
    inspect.add_argument("number", type=int)
    inspect.add_argument("--review", metavar="WORK", help="Проверить заключение по заданию автора")


def encode(data):
    return json.dumps(data, ensure_ascii=False, indent=2, allow_nan=False) + "\n"


def now():
    return datetime.now(UTC).isoformat()


def read(task):
    if teams.checked(task / JOURNAL).exists():
        return json.loads(teams.read_file(task, JOURNAL))
    return dict(outlines=[], chapters={}, editions=[], publications=[])


def fields(row, required, optional=()):
    if not isinstance(row, dict) or not set(required) <= row.keys() <= set(required) | set(optional):
        raise ValueError("Проверьте состав полей. Обязательные поля — " + ", ".join(required))
    return row


def items(values, name, empty=False):
    if not isinstance(values, list) or not (values or empty):
        raise ValueError("Укажите список в поле " + name)
    return values


def ids(values):
    result = [text(v, "depends", IDENT) for v in items(values, "depends", True)]
    if len(set(result)) != len(result):
        raise ValueError("Повторная зависимость.")
    return result


def graph(rows):
    nodes = {}
    for row in rows:
        key = text(row["id"], "id", IDENT)
        if key in nodes:
            raise ValueError("Повторный идентификатор " + key)
        nodes[key] = dict(version=1, dependencies=dict.fromkeys(ids(row["depends"]), 1))
    analyse(nodes)


def resources(data):
    if not isinstance(data, dict) or not data:
        raise ValueError("Укажите суммы по видам ресурсов.")
    return {text(k, "unit", IDENT): budget.amount(v) for k, v in data.items()}


def outline(data, rule):
    fields(data, ["title", "chapters", "limits"], ["public_title", "basis_refs"])
    text(data["title"], "title")
    if "public_title" in data:
        data["public_title"] = text(data["public_title"], "public_title")
    resources(data["limits"])
    for row in items(data["chapters"], "chapters"):
        fields(row, ["id", "title", "work", "depends"])
        text(row["title"], "title")
        if text(row["work"], "work", IDENT) == rule["work"]:
            raise ValueError("Аудитор не может писать главы.")
    graph(data["chapters"])


def problem(task, team):
    config = team.config.get("handoff")
    if config:
        path = teams.checked(task / config["database"])
        with closing(sqlite3.connect(path.resolve().as_uri() + "?mode=ro", uri=True)) as db:
            db.execute("PRAGMA trusted_schema = OFF")
            for (name,) in db.execute("SELECT path FROM handoff_files"):
                if re.fullmatch(r"problem-v[0-9]+\.md", name):
                    return dict(path=name, body=teams.read_file(task, name))


def visuals(row):
    if "flow" in row:
        for step in items(row["flow"], "flow"):
            text(step, "flow")
    if "chart" in row:
        chart = fields(row["chart"], ["unit", "values"])
        text(chart["unit"], "unit")
        if not isinstance(chart["values"], dict) or not chart["values"]:
            raise ValueError("Добавьте значения диаграммы.")
        for label, value in chart["values"].items():
            text(label, "label")
            budget.amount(value)


def chapter(task, data, limits):
    fields(data, ["body", "sources"], ["flow", "chart", "public", "tasks", "cashflow", "assumptions", "basis_refs"])
    text(data["body"], "body")
    visuals(data)
    if "public" in data:
        public = fields(data["public"], ["title", "body"], ["flow", "chart"])
        for key in ("title", "body"):
            text(public[key], key)
        visuals(public)
    files = {}
    for src in items(data["sources"], "sources"):
        fields(src, ["title", "ref", "locator"])
        for key in src:
            text(src[key], key)
        ref = src["ref"]
        if not ref.startswith("https://"):
            if ref == JOURNAL or ref.startswith("publications/"):
                raise ValueError("Укажите первичный источник главы.")
            files[ref] = proof(task, ref)
        elif not urlsplit(ref).hostname or urlsplit(ref).username is not None:
            raise ValueError("Проверьте адрес источника.")
    for job in items(data.get("tasks", []), "tasks", True):
        fields(job, ["id", "result", "inputs", "acceptance", "stop", "required", "depends", "cost"])
        text(job["id"], "id", IDENT)
        for key in ("result", "inputs", "acceptance", "stop"):
            text(job[key], key)
            verification.directive(job[key])
        ids(job["depends"])
        if not levels(job["required"]) or resources(job["cost"]).keys() != limits.keys():
            raise ValueError("Укажите компетенции и стоимость во всех единицах сметы.")
    if data.get("cashflow"):
        text(data.get("assumptions"), "assumptions")
    if data.get("cashflow") and len(limits) != 1:
        raise ValueError("Для денежного потока выберите одну единицу.")
    for line in items(data.get("cashflow", []), "cashflow", True):
        fields(line, ["period", "income", "expense"])
        text(line["period"], "period")
        budget.amount(line["income"])
        budget.amount(line["expense"])
    return files


def status(task, log, handoff, snapshot=None):
    spec = log["outlines"][-1]
    snapshot = snapshot or basis(task)
    hold = None
    try:
        snapshot.check(spec.get("basis_refs", []))
    except StaleBasis as error:
        hold = str(error)
    nodes = {}
    for part in spec["chapters"]:
        key = part["id"]
        versions = log["chapters"].get(key, [])
        latest = versions[-1] if versions else {}
        nodes[key] = dict(version=len(versions), dependencies=latest.get("dependencies", {}))
    # Отметить устаревшие основания до обхода графа действующей структуры.
    for part in spec["chapters"]:
        key = part["id"]
        node = nodes[key]
        node["status"] = "missing"
        if node["version"]:
            row = log["chapters"][key][-1]
            changed = row["part"] != part or row["handoff"] != handoff
            changed |= row.get("outline_refs", []) != spec.get("basis_refs", [])
            try:
                snapshot.check(row["content"].get("basis_refs", []))
            except StaleBasis as error:
                node["hold"] = str(error)
                changed = True
            if hold:
                node["hold"] = hold
                changed = True
            changed |= any(
                job["cost"].keys() != spec["limits"].keys() for job in row["content"].get("tasks", [])
            )
            if row.get("review", {}).get("share"):
                changed |= row["review"]["public_title"] != spec.get("public_title")
            try:
                changed |= any(proof(task, f) != h for f, h in row["files"].items())
            except ValueError:
                changed = True
            decision = row.get("review", {}).get("decision")
            node["status"] = {"approve": "approved", "revise": "revise", None: "review"}[decision]
            if changed:
                node["status"] = "stale"
                node["dependencies"] = {}
        node["version"] = node["version"] if node["status"] == "approved" else -1
    analyse(nodes)
    for key, node in nodes.items():
        if node["stale"]:
            node["status"] = "stale"
        node["version"] = len(log["chapters"].get(key, []))
    return nodes, hold


def assemble(task, log, handoff):
    spec = log["outlines"][-1]
    nodes, hold = status(task, log, handoff)
    if hold:
        raise StaleBasis(hold + " Обновите структуру через plan outline.")
    pending = [key for key, row in nodes.items() if row["status"] != "approved"]
    if pending:
        raise ValueError("Согласуйте главы — " + ", ".join(pending))
    totals = dict.fromkeys(spec["limits"], 0)
    parts, jobs, cash = [], [], []
    for key in nodes:
        row = log["chapters"][key][-1]
        parts.append({k: v for k, v in row.items() if k != "verification"})
        if cash and row["content"].get("cashflow"):
            raise ValueError("Объедините периоды денежного потока в одной главе.")
        cash.extend(row["content"].get("cashflow", []))
        for job in row["content"].get("tasks", []):
            jobs.append(dict(job, chapter=key))
            for unit, cost in resources(job["cost"]).items():
                totals[unit] += cost
    if not jobs:
        raise ValueError("Для сборки нужны задания с критериями приёмки.")
    graph(jobs)
    if {p["work"] for p in spec["chapters"]} & {j["id"] for j in jobs}:
        raise ValueError("Разделите задания подготовки и исполнения.")
    if any(totals[k] > v for k, v in resources(spec["limits"]).items()):
        raise ValueError("Смета превышает лимит плана. Согласуйте изменения.")
    if cash and (len(totals) != 1 or len({l["period"] for l in cash}) != len(cash)):
        raise ValueError("Для денежного потока нужны одна единица и разные периоды.")
    return dict(
        schema=1,
        task=task.name,
        outline={k: v for k, v in spec.items() if k != "verification"},
        chapters=parts,
        tasks=jobs,
        totals={k: budget.display(v) for k, v in totals.items()},
        cashflow=cash,
    )


def current(task, rule, handoff):
    log = read(task)
    if not log["outlines"]:
        return None
    data = assemble(task, log, handoff)
    if not log["editions"] or log["editions"][-1]["digest"] != digest(data):
        raise ValueError("Соберите новую редакцию через plan build.")
    doc = dict(data, edition=len(log["editions"]))
    if teams.read_file(task, rule["plan"]) != encode(doc):
        raise ValueError("Документ изменён. Выполните plan build и проверьте редакцию.")
    return doc


def run(api, state, team, args, handoff, gate):
    task = state.task
    if args.action == "formats" and team:
        return publications.catalog(api.STATE, team)
    rule = team.config.get("audit") if team else None
    if not rule:
        raise ValueError("Для плана подключите команду с проверкой audit.")
    if (
        "/" in rule["plan"]
        or not rule["plan"].endswith(".json")
        or rule["plan"] in (JOURNAL, "qualifications.json", "staffing.json")
    ):
        raise ValueError("Укажите отдельный файл плана JSON в каталоге задачи.")
    action = args.action
    log = read(task)
    if action == "history":
        return log
    if action == "inspect":
        if not 1 <= args.number <= len(log["publications"]):
            raise ValueError("Выберите номер выпуска из plan history.")
        record = log["publications"][args.number - 1]
        doc = current(task, rule, handoff)
        template = publications.catalog(api.STATE, team).get(record["name"])
        issue = publications.inspect(task, doc, template, record, args.number)
        if args.review is not None:
            issue["review"] = publications.review(state, args.review, issue)
        return issue
    if action == "status" and not log["outlines"]:
        return {"outline": 0}
    if action not in ("status", "preview", "publish") and teams.checked(task / "result.md").exists():
        raise ValueError("Задача завершена.")
    snapshot = basis(task)
    if action == "outline":
        if args.base != len(log["outlines"]):
            raise ValueError("Сверьте номер структуры через plan status.")
        data = json.loads(teams.checked(args.file).read_text(encoding="utf-8"))
        outline(data, rule)
        snapshot.check(data.get("basis_refs", []))
        audit = verification.confirm(api.STATE, args, [task.name, args.base, handoff, data], data["limits"])
        if not log["outlines"] and teams.checked(task / rule["plan"]).exists():
            raise ValueError("Сохраните существующий документ отдельно до начала сборки.")
        log["outlines"].append(
            dict(
                data,
                problem=problem(task, team),
                handoff=handoff,
                language=api.project_language(),
                version=args.base + 1,
                verification=audit,
            )
        )
    if not log["outlines"]:
        raise ValueError("Сначала задайте структуру через plan outline.")
    spec = log["outlines"][-1]
    nodes, hold = status(task, log, handoff, snapshot)
    if action == "status":
        return dict(
            outline=spec["version"],
            chapters=nodes,
            editions=len(log["editions"]),
            publications=log["publications"],
            basis_current=spec["handoff"] == handoff and not hold,
            **({"hold": hold} if hold else {}),
        )
    if hold:
        raise StaleBasis(hold + " Обновите структуру через plan outline.")
    if spec["handoff"] != handoff:
        raise ValueError("Изменилась основа проекта. Обновите структуру через plan outline.")
    if action in ("submit", "review", "preview"):
        key = args.chapter
        if key not in nodes:
            raise ValueError("Нет главы " + key)
        part = next(p for p in spec["chapters"] if p["id"] == key)
        versions = log["chapters"].setdefault(key, [])
        if action == "submit":
            if args.base != len(versions):
                raise ValueError("Уже есть другая версия главы. Сверьте plan status.")
            if any(nodes[k]["status"] != "approved" for k in part["depends"]):
                raise ValueError("Сначала согласуйте предыдущие главы.")
            state.select(part["work"])
            if state.finished:
                raise ValueError("Задание завершено. Оформите новую редакцию задания.")
            grant = state.authorized()
            state.ledger.require_funding(task.name, part["work"], grant)
            data = json.loads(teams.checked(args.file).read_text(encoding="utf-8"))
            files = chapter(task, data, spec["limits"])
            snapshot.check(data.get("basis_refs", []))
            figures = dict(costs={j["id"]: j["cost"] for j in data.get("tasks", [])},
                           cashflow=data.get("cashflow", []), chart=data.get("chart"),
                           public_chart=data.get("public", {}).get("chart"))
            audit = verification.confirm(api.STATE, args, [spec, key, args.base, nodes, data, files],
                                         figures, grant["agent"])
            if rule["plan"] in files:
                raise ValueError("План не может быть основанием собственной главы.")
            versions.append(
                dict(
                    part=part,
                    outline_refs=spec.get("basis_refs", []),
                    version=args.base + 1,
                    content=data,
                    files=files,
                    handoff=handoff,
                    dependencies={k: nodes[k]["version"] for k in part["depends"]},
                    author=grant["agent"],
                    verification=audit,
                    role=grant["role"],
                    admission=grant["id"],
                    date=now(),
                )
            )
        else:
            if not versions or nodes[key]["status"] == "stale":
                raise ValueError("Сначала представьте актуальную главу.")
            row = versions[-1]
            if action == "preview":
                return publications.preview(task, spec, row, args.format)
            if row["version"] != args.version or "review" in row:
                raise ValueError("Решение относится только к текущему черновику.")
            if args.share and (
                args.decision != "approve" or "public" not in row["content"] or not spec.get("public_title")
            ):
                raise ValueError("Разрешайте показ только согласованного открытого текста.")
            row["review"] = dict(
                decision=args.decision,
                statement=text(args.statement, "statement"),
                share=args.share,
                public_title=spec.get("public_title") if args.share else None,
                date=now(),
            )
        result = dict(chapter=key, version=len(versions))
    elif action == "build":
        data = assemble(task, log, handoff)
        if {j["id"] for j in data["tasks"]} & {
            rule["work"],
            *team.config.get("handoff", {}).get("preparation", []),
        }:
            raise ValueError("Идентификатор задания уже занят командой.")
        editions = log["editions"]
        balances = {}
        for unit, total in data["totals"].items():
            if Fraction(total) != sum(Fraction(job["cost"][unit]) for job in data["tasks"]):
                raise ValueError("Итог сметы расходится со стоимостью заданий.")
        if data["cashflow"]:
            initial = next(iter(data["totals"].values()))
            balance, expected = -budget.amount(initial), -Fraction(initial)
            for line in data["cashflow"]:
                balance += budget.amount(line["income"]) - budget.amount(line["expense"])
                expected += Fraction(line["income"]) - Fraction(line["expense"])
                balances[line["period"]] = budget.display(balance)
                if Fraction(balances[line["period"]]) != expected:
                    raise ValueError("Остаток расходится с денежным потоком.")
        audit = verification.confirm(api.STATE, args, data, dict(totals=data["totals"], balances=balances),
                                     exclude=[c["author"] for c in data["chapters"]])
        if not editions or editions[-1]["digest"] != digest(data):
            editions.append(dict(digest=digest(data), date=now(), verification=audit))
        number = len(editions)
        body = encode(dict(data, edition=number))
        folder = teams.checked(task / "editions")
        folder.mkdir(exist_ok=True)
        api.write_atomic(folder / f"plan-v{number}.json", body)
        api.write_atomic(task / rule["plan"], body)
        result = dict(edition=number, path=rule["plan"], totals=data["totals"])
    elif action in ("publish", "handoff"):
        doc = current(task, rule, handoff)
        if action == "publish":
            template = publications.catalog(api.STATE, team).get(args.name)
            if not template:
                raise ValueError("Выберите формат из plan formats.")
            result = publications.publish(task, doc, template, args, len(log["publications"]) + 1)
            log["publications"].append(dict(result, date=now(), request=args.request, template=template))
        else:
            gate(state, rule, handoff)
            return dict(
                edition=doc["edition"],
                document=rule["plan"],
                sha256=proof(task, rule["plan"]),
                tasks=doc["tasks"],
                totals=doc["totals"],
            )
    else:
        result = dict(outline=spec["version"], chapters=nodes)
    api.write_atomic(task / JOURNAL, encode(log))
    return result
