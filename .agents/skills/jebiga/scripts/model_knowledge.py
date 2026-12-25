"""Открытая справка. Источники не получают идентификаторы проекта или данные вызовов."""

from datetime import datetime
from fnmatch import fnmatchcase
from functools import lru_cache
from hashlib import sha256
import json
from pathlib import Path

import model_catalog as catalog
from teams import checked

BUNDLE = Path(__file__).resolve().parents[1] / "assets" / "model-knowledge.json"
FILE = "public-models.json"


def commands(actions):
    view = actions.add_parser("knowledge", help="Сверить открытые сведения и опыт проекта")
    view.add_argument("--provider")
    view.add_argument("--model", help="Имя модели или шаблон с *")
    view.add_argument("--domain", choices=sorted(catalog.DOMAINS), help="Направление открытых испытаний")
    view.add_argument("--benchmark", choices=sorted(catalog.BENCHMARKS))
    view.add_argument("--role", help="Ограничить опыт одной ролью")
    view.add_argument("--full", action="store_true", help="Вывести все записи")
    view.add_argument("--public-only", action="store_true", help="Пропустить чтение журналов проекта")


def entry(source, raw, at):
    if source in catalog.BENCHMARKS:
        rows = raw
    else:
        providers = raw if source == "litellm" else {source: raw}
        fields = ("provider", "model", "context", "output", "modes", "tools", "expires", "tariff")
        rows = [{k: item[k] for k in fields if item.get(k) is not None}
                for models in providers.values() for item in models.values()]
    if not rows:
        raise ValueError("Источник не содержит результатов.")
    digest = sha256(json.dumps(rows, sort_keys=True, allow_nan=False).encode()).hexdigest()
    return dict(url=catalog.SOURCES[source], checked_at=at, digest=digest, rows=rows)


@lru_cache(maxsize=6)
def read(path, stamp):
    data = json.loads(path.read_text(encoding="utf-8"))
    if data["schema"] != 1:
        raise ValueError("Неизвестная версия открытого справочника.")
    return data["sources"]


def sources(root):
    result = {}
    for file, origin in [(BUNDLE, "bundle"), (checked(root / FILE), "refresh")]:
        if file.is_file():
            stat = file.stat()
            for source, info in read(file, (stat.st_ino, stat.st_mtime_ns, stat.st_size)).items():
                if source not in catalog.SOURCES or info["url"] != catalog.SOURCES[source]:
                    continue
                if source in result and datetime.fromisoformat(result[source]["checked_at"]) > datetime.fromisoformat(info["checked_at"]):
                    continue
                result[source] = dict(info, origin=origin)
    return result


def update(root, fresh):
    """При частичном сбое сохраняет дату последней успешной проверки каждого источника."""
    import runtime
    if fresh:
        path = checked(root / FILE)
        previous = {k: {f: v for f, v in entry.items() if f != "origin"}
                    for k, entry in sources(root).items() if entry["origin"] == "refresh"}
        runtime.save(path, dict(schema=1, sources={**previous, **fresh}))


def public(root, args, registry):
    output = {}
    domain = getattr(args, "domain", None)
    if domain and args.benchmark and args.benchmark not in catalog.DOMAINS[domain]:
        raise ValueError("Выбранное испытание относится к другому направлению.")
    for name, info in sources(root).items():
        if domain and name not in catalog.DOMAINS[domain]:
            continue
        if args.benchmark and name != args.benchmark:
            continue
        rows = [row for row in info["rows"]
                if (not args.provider or row.get("provider") == args.provider or
                    (row.get("route") or "").startswith(args.provider + "/"))
                and (not args.model or fnmatchcase(row["model"], args.model)
                     or fnmatchcase(row.get("route") or "", args.model))]
        if not rows and (args.provider or args.model):
            continue
        meta = {k: v for k, v in info.items() if k != "rows"}
        if name in catalog.BENCHMARKS:
            meta["domain"] = catalog.DOMAIN[name]
        if name + ".public" in registry.get("errors", {}):
            meta["refresh_failed"] = True
        limit = len(rows) if args.full else 10 if domain or args.model or args.benchmark or args.provider else 0
        output[name] = dict(**meta, count=len(rows), records=rows[:limit], omitted=max(0, len(rows) - limit))
    return dict(public=output, reference_only=True,
                next_check=registry.get("next_check") if registry.get("sources") else None)


def index(root):
    """Совпадение названия через шлюз не доказывает совпадение условий измерения."""
    by_route = {}
    for source, info in sources(root).items():
        if source not in catalog.BENCHMARKS:
            continue
        for row in info["rows"]:
            if source == "aider" and row.get("route"):
                routes = [(row["route"], "route")]
            elif source == "vectara":
                vendor, _, name = row["model"].partition("/")
                direct = {"google": "gemini", "anthropic": "anthropic", "qwen": "dashscope", "x-ai": "xai"}
                routes = [("openrouter/" + row["model"], "model_id")]
                if vendor in direct:
                    routes.append((direct[vendor] + "/" + name, "model_id"))
            elif source in catalog.business.SOURCES:
                routes = catalog.business.routes(source, row)
            else:
                continue
            for route, basis in routes:
                by_route.setdefault(route, []).append(dict(**row, source=source, basis=basis, domain=catalog.DOMAIN[source],
                                                          checked_at=info["checked_at"], origin=info["origin"]))
    return by_route
