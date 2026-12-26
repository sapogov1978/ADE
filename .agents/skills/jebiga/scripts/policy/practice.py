"""Пакеты методик в снимке команды. Данные пакета не выполняются как код."""

import json
import tomllib
from datetime import date
from pathlib import Path
from urllib.parse import urlsplit

import teams

from . import evidence, verification
from .qualification import IDENT, digest, levels, proof, text


def commands(parser):
    cmd = parser.add_parser("method", help="Получить процедуру, проверить допуск и результат")
    cmd.add_argument("task")
    actions = cmd.add_subparsers(dest="action", required=True)
    actions.add_parser("list")
    for action in ("show", "grant", "template", "check"):
        sub = actions.add_parser(action)
        sub.add_argument("name")
        if action == "show":
            sub.add_argument("--step")
        if action == "grant":
            sub.add_argument("work")
        if action == "check":
            sub.add_argument("scope")
            sub.add_argument("--context", required=True)
            sub.add_argument("--for-review", action="store_true")


def exact(row, keys):
    if not isinstance(row, dict) or row.keys() != set(keys):
        raise ValueError("Проверьте поля методики — " + ", ".join(keys))


def link(url):
    address = urlsplit(url)
    if address.scheme != "https" or not address.hostname or address.username is not None:
        raise ValueError("Для источника методики нужен открытый адрес HTTPS.")
    return url


def validate(item):
    if "evidence" in item:
        evidence.validate(item["evidence"])
    data = item.get("practice")
    fields = ("skill", "principle", "terms", "inputs", "limits", "fallback", "technique", "example",
              "counterexample", "pass")
    if isinstance(data, dict) and "source_focus" in data:
        fields += ("source_focus",)
    exact(data, (*fields, "steps", "references"))
    for key in fields:
        text(data[key], key)
    skill = text(data["skill"], "skill", teams.NAME)
    if levels(item.get("required", {})).get(skill, 0) < 2:
        raise ValueError("Укажите проверяемую компетенцию методики уровня 2 или выше.")
    if date.fromisoformat(text(item.get("checked"), "checked")) > date.today():
        raise ValueError("Дата проверки в будущем.")
    for key in ("steps", "references"):
        if not isinstance(data[key], list) or not data[key]:
            raise ValueError("Заполните " + key)
    links = {link(text(item.get("source"), "source"))}
    for ref in data["references"]:
        exact(ref, ("url", "focus"))
        text(ref["focus"], "focus")
        url = link(text(ref["url"], "url"))
        if url in links:
            raise ValueError("Повтор источника методики.")
        links.add(url)
    ids = set()
    for step in data["steps"]:
        exact(step, ("id", "action", "output", "check"))
        code = text(step["id"], "id", teams.NAME)
        if code in ids:
            raise ValueError("Повтор шага " + code)
        ids.add(code)
        for field in ("action", "output", "check"):
            text(step[field], field)


def catalog(files):
    result = {}
    for path, raw in files.items():
        if not path.endswith((".methodology", ".expertise")):
            continue
        item = tomllib.loads(raw)
        if "practice" not in item:
            if ("signal" in item or path.endswith(".methodology")) and str(item.get("version", "")).startswith("2."):
                raise ValueError("Для версии 2 нужна процедура practice.")
            continue
        name = text(item.get("name"), "name", teams.NAME)
        if name in result or name != Path(path).stem:
            raise ValueError("Проверьте имя пакета " + name)
        text(item.get("version"), "version", teams.VERSION)
        text(item.get("trial"), "trial")
        validate(item)
        if any(row["practice"]["skill"] == item["practice"]["skill"] for row in result.values()):
            raise ValueError("Две разные методики требуют отдельных компетенций.")
        result[name] = item
    return result


def get(library, name):
    if name not in library:
        raise ValueError("В снимке команды нет пакета " + name)
    return library[name]


def sources(item):
    """Собрать источники пакета без изменения сохранённой редакции."""
    focus = item["practice"].get("source_focus", "Основной источник")
    if item.get("domain") == "staffing":
        label = item.get("title") or item.get("description") or item["name"]
        focus = f'{urlsplit(item["source"]).hostname} · {label}'
    return [dict(url=item["source"], focus=focus), *item["practice"]["references"]]


def summary(item):
    result = dict(name=item["name"], version=item["version"], required=item["required"],
                  title=item.get("title", item.get("description")), source=item["source"],
                  checked=item["checked"], age_days=(date.today() - date.fromisoformat(item["checked"])).days)
    if item.get("domain") in ("staffing", "facts", "finance", "marketing", "publishing", "engineering"):
        result["sources"] = sources(item)
    return result


def template(item):
    result = {
        "work": "", "review_work": "", "inputs": "", "limits": "", "conclusion": "", "calculations": [],
        "steps": [{"id": step["id"], "result": "", "file": "", "quote": ""}
                  for step in item["practice"]["steps"]],
    }
    if "evidence" in item:
        result.update(target="", runs={row["id"]: "" for row in item["evidence"]["runs"]})
    return result


def bind(profile, methods):
    for item in methods:
        skill = item["practice"]["skill"]
        for key, value in item["required"].items():
            profile["required"][key] = max(profile["required"].get(key, 0), value)
        profile.setdefault("conditions", {})[skill] = digest(item)
        profile.setdefault("reasons", {})[skill] = item["trial"] + " " + item["practice"]["pass"]


def grant(state, item, work, *, completed=False, review=False):
    state.select(text(work, "work", IDENT))
    record = state.authorized()
    profile = state.req.profile
    skill = item["practice"]["skill"]
    if review and profile["required"].get(skill, 0) < 3:
        raise ValueError(f"Для независимой проверки требуется {skill} уровня 3.")
    if (profile.get("conditions", {}).get(skill) != digest(item)
            or any(profile["required"].get(k, 0) < v for k, v in item["required"].items())):
        raise ValueError(f"Для {work} подтвердите компетенцию {skill} по этой редакции через qualify define --method.")
    if state.finished:
        if not completed or proof(state.task, state.finished["proof"]) != state.finished["checksum"]:
            raise ValueError("Задание завершено или его результат изменился.")
    else:
        state.ledger.require_funding(state.task.name, work, record)
    return {"agent": record["agent"], "grant": record["id"], "work": work}


def check(state, item, scope, context, *, preview=False, author=None):
    """Сверить фактический результат и независимое заключение с одной редакцией."""
    scope = text(scope, "scope", IDENT)
    text(context, "context")
    base = f"method-results/{scope}/{item['name']}"
    path = base + ".json"
    files = {path: proof(state.task, path)}
    report = json.loads(teams.read_file(state.task, path))
    exact(report, template(item))
    for field in ("inputs", "limits", "conclusion"):
        text(report[field], field)
    writer = grant(state, item, report["work"], completed=True)
    reviewer = grant(state, item, report["review_work"], completed=True, review=True)
    if author is not None and writer != author:
        raise ValueError("Отчёт подготовил другой исполнитель или изменился допуск.")
    if writer["agent"].casefold() == reviewer["agent"].casefold():
        raise ValueError("Для результата методики нужен независимый проверяющий.")
    expected = item["practice"]["steps"]
    if not isinstance(report["steps"], list) or len(report["steps"]) != len(expected):
        raise ValueError("Проверьте полноту процедуры.")
    for row, step in zip(report["steps"], expected):
        exact(row, ("id", "result", "file", "quote"))
        if row["id"] != step["id"]:
            raise ValueError("Ожидается шаг " + step["id"])
        text(row["result"], "result")
        source = text(row["file"], "file")
        if source.startswith("method-results/"):
            raise ValueError("Укажите первичное доказательство.")
        files[source] = proof(state.task, source)
        if text(row["quote"], "quote") not in teams.read_file(state.task, source):
            raise ValueError("Нет цитаты в доказательстве шага " + step["id"])
    if "evidence" in item:
        evidence.validate_runs(state.task, item["evidence"], report, files)
        evidence.unique(report["steps"], "result")
        evidence.unique(report["steps"], "quote", files)
    verification.equations(report)
    values = verification.calculations(report["calculations"])
    if item.get("calculation_required") and not values:
        raise ValueError("Для этой методики нужен расчёт по исходным данным.")
    if item.get("domain") == "finance" and not values:
        raise ValueError("Для финансовой методики нужен расчёт по исходным данным.")
    revision = digest([state.task.name, scope, context, item, writer, reviewer, report, files])
    if preview:
        result = {"revision": revision, "author": writer, "reviewer": reviewer, "recalculate": list(values),
                  "checks": {step["id"]: step["check"] for step in expected}}
        if "evidence" in item:
            result["target_sha256"] = files[report["target"]]
            result["check_template"] = {s["id"]: dict(finding="", file="", quote="", sha256="") for s in expected}
        return result
    path = base + ".review.json"
    files[path] = proof(state.task, path)
    review = json.loads(teams.read_file(state.task, path))
    exact(review, ("revision", "reviewer", "decision", "checks", "calculations"))
    if verification.calculations(review["calculations"]) != values:
        raise ValueError("Проверьте независимый пересчёт, единицы измерения и состав показателей.")
    if (review["revision"] != revision or review["reviewer"] != reviewer["agent"]
            or review["decision"] != "approve"):
        raise ValueError("Сверьте решение, проверяющего и редакцию отчёта методики.")
    exact(review["checks"], [step["id"] for step in expected])
    if "evidence" in item:
        evidence.validate_review(state.task, expected, review["checks"], files)
    else:
        for step in expected:
            note = text(review["checks"][step["id"]], step["id"])
            if note == step["check"]:
                raise ValueError("Запишите результат проверки вместо контрольного вопроса.")
    verification.equations(review)
    return {"revision": revision, "author": writer, "reviewer": reviewer, "files": files}


def run(state, team, args):
    library = catalog(team.files if team else {})
    if args.action == "list":
        return {key: summary(item) for key, item in library.items()}
    item = get(library, args.name)
    if args.action == "show":
        if not args.step:
            return item
        procedure = item["practice"]
        inputs = procedure["inputs"]
        for step in procedure["steps"]:
            if step["id"] == args.step:
                return {**summary(item), "step": step, "inputs": inputs,
                        **{key: procedure[key] for key in ("terms", "technique", "limits", "fallback")}}
            inputs = step["output"]
        raise ValueError("Неизвестный шаг методики.")
    if args.action == "template":
        return template(item)
    if args.action == "grant":
        return grant(state, item, args.work)
    return check(state, item, args.scope, args.context, preview=args.for_review)
