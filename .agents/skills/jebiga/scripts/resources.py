"""Реестр проекта. Обновление запрашивает только метаданные, не выполняет задания."""

from datetime import datetime, timedelta, timezone
from fnmatch import fnmatchcase
from functools import lru_cache
from hashlib import sha256
from http.client import HTTPException
import json
import os
from pathlib import Path
import re
import sys

import connections
import model_catalog as catalog
import model_knowledge
from teams import checked
import vault

FILE = "resources.json"
ACTIONS = ("setup", "refresh", "resources", "knowledge")
ERRORS = (OSError, HTTPException, ValueError, KeyError, TypeError, IndexError, AttributeError, ArithmeticError)


def commands(actions):
    model_knowledge.commands(actions)
    start = actions.add_parser("setup", help="Настроить реестр и доступ к поставщикам")
    start.add_argument("--provider", action="append", choices=sorted(connections.providers()), default=[])
    start.add_argument("--detected", action="store_true", help="Подключить службы с доступными переменными ключей")
    start.add_argument("--allow-external", action="store_true")
    start.add_argument("--region", choices=sorted(catalog.REGIONS))
    start.add_argument("--model", action="append", default=[], help="Фильтр имён моделей, допустима *")
    start.add_argument("--reasoning", action="append", default=[], help="Фильтр режимов, default сохраняет режим поставщика")
    start.add_argument("--hours", type=int, default=24)
    start.add_argument("--offline", action="store_true", help="Только локальные модели Ollama")
    start.add_argument("--replace", action="store_true", help="Заменить ранее разрешённый список подключений")
    start.add_argument("--account", default="work")
    start.add_argument("--no-input", action="store_true")
    update = actions.add_parser("refresh", help="Обновить модели, характеристики, тарифы и результаты")
    update.add_argument("--due", action="store_true")
    view = actions.add_parser("resources", help="Прочитать реестр и проверить срок обновления")
    view.add_argument("--provider")
    view.add_argument("--model")
    view.add_argument("--benchmarks", action="store_true")
    view.add_argument("--changes", action="store_true")


def clock():
    return datetime.now(timezone.utc).replace(microsecond=0)


@lru_cache(maxsize=4)
def snapshot(path, stamp):
    data = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(data, dict) or data.get("schema") != 1:
        raise ValueError("Проверьте формат реестра ресурсов.")
    return data


def load(root):
    path = checked(root / FILE)
    if not path.exists():
        return {}
    st = path.stat()
    return snapshot(path, (st.st_ino, st.st_mtime_ns, st.st_size))


def expired(data):
    return bool(data and datetime.fromisoformat(data["next_check"]) <= clock())


def credentials(name, user, interactive):
    item = connections.providers()[name]
    if "env" not in item:
        return {}
    for var in [item["env"], *item.get("alternative_env", [])]:
        if os.environ.get(var, "").strip():
            return {"credential": "env:" + var}
    ref = ("keychain:" if sys.platform == "darwin" else "vault:") + user
    if interactive:
        existing = input(f"{name} · использовать запись JEBIGA.{name} ({user})? [y/N] ").strip().lower()
        if existing not in ("y", "да"):
            ref = vault.prompt(name, user)
    return {"credential": ref} if ref else {}


def inventory(repo, probe):
    """Обнаружение не читает системное хранилище и не проверяет ключи у поставщиков."""
    info = connections.discover(repo, None, probe)
    providers = info["providers"]
    local = providers["ollama"].get("local_models")
    return dict(host=info["environment"]["host"],
                clients=sorted(k for k, v in providers.items() if v.get("cli_installed")),
                keys=sorted(k for k, v in providers.items() if v.get("key") == "present"
                            or "present" in v.get("alternative_env", {}).values()),
                ollama_models=len(local) if local is not None else None)


def settings(args, old, repo):
    if old and not args.replace:
        raise ValueError("Реестр уже настроен. Используйте refresh или подтвердите новый список через --replace.")
    if not 1 <= args.hours <= 720 or not re.fullmatch("[a-z][a-z0-9_]{0,47}", args.account):
        raise ValueError("Проверьте интервал от 1 до 720 часов и имя учётной записи.")
    if set(args.reasoning) - catalog.MODES - {"default", "ultra"}:
        raise ValueError("Неизвестный режим рассуждений.")
    if any(not re.fullmatch(r"[a-zA-Z0-9_*?.:/@-]{1,200}", x) for x in args.model):
        raise ValueError("Проверьте фильтры моделей.")
    options = connections.providers()
    chosen = set(args.provider)
    interactive = sys.stdin.isatty() and sys.stderr.isatty() and not args.no_input
    detected = inventory(repo, interactive and not (args.offline or chosen or args.detected))
    if args.detected:
        chosen.update(detected["keys"])
    if interactive and not chosen and not args.offline:
        print("Установленные клиенты · " + (", ".join(detected["clients"]) or "не найдены"), file=sys.stderr)
        print("Ключи в переменных окружения · " + (", ".join(detected["keys"]) or "не найдены"), file=sys.stderr)
        if detected["ollama_models"] is not None:
            print(f"Локальные модели Ollama · {detected['ollama_models']}", file=sys.stderr)
        print("Поставщики · " + ", ".join(sorted(options)), file=sys.stderr)
        chosen.update(input("Какие подключения разрешить? Через пробел. Enter — только публичные данные\n").split())
    if chosen - options.keys() or args.offline and chosen - {"ollama"}:
        raise ValueError("Проверьте список подключений.")
    if chosen - {"ollama"} and not args.allow_external:
        if not interactive or input("Разрешить обращения к выбранным внешним службам? [y/N] ").lower() not in ("да", "y"):
            raise ValueError("Для выбранных служб нужно разрешение --allow-external.")
    region = args.region
    if "qwen" in chosen and not region and interactive:
        region = input("Регион ключа Qwen (" + ", ".join(sorted(catalog.REGIONS)) + ") ").strip()
    if "qwen" in chosen and region not in catalog.REGIONS:
        raise ValueError("Для Qwen укажите --region.")
    access = {}
    for name in sorted(chosen):
        conf = credentials(name, args.account, interactive)
        if "env" in options[name] and not conf:
            continue
        if name == "qwen":
            conf["region"] = region
        access[name] = conf
    cfg = dict(access=access, hours=args.hours, models=args.model, reasoning=args.reasoning, offline=args.offline)
    return cfg, detected


def codex_models():
    path = Path(os.environ.get("CODEX_HOME") or Path.home() / ".codex") / "models_cache.json"
    info = json.loads(checked(path).read_text(encoding="utf-8"))
    records = {}
    for item in info["models"]:
        model = item["slug"]
        if item.get("visibility") in ("hidden", "hide") or item.get("supported_in_api") is False:
            continue
        modes = {v.get("effort") for v in item.get("supported_reasoning_levels", [])}
        records[model] = dict(provider="codex", model=model, context=item.get("context_window"),
                              modes=sorted(modes & {"minimal", "low", "medium", "high", "xhigh", "max", "ultra"}),
                              cached_at=info.get("fetched_at"), tools=["shell_read_only"], tariff=None)
    return records


def identity(value):
    return sha256(json.dumps(value, sort_keys=True, ensure_ascii=False).encode()).hexdigest()


def deadline(row):
    if not row.get("expires"):
        return None
    stamp = datetime.fromisoformat(row["expires"])
    return stamp.astimezone(timezone.utc) if stamp.tzinfo else stamp.replace(tzinfo=timezone.utc)


def configs(repo, root, name, rows, options, cfg):
    """Один проверенный адаптер на поставщика. Перед выдачей реальная среда повторно подтверждает профиль."""
    import runtime
    source, _ = connections.resolve(repo, name, options.get("credential"), options.get("region"), root)
    if not connections.matches(source, connections.providers()[name]):
        raise ValueError("Проверьте адаптер.")
    base = {}
    profiles = {}
    for model, row in sorted(rows.items()):
        if not runtime.MODEL.fullmatch(model) or cfg["models"] and not any(
                fnmatchcase(model, pattern) for pattern in cfg["models"]):
            continue
        if name == "openrouter" and not re.fullmatch(r"[A-Za-z0-9._-]+/[A-Za-z0-9._:-]+", model):
            continue
        until = deadline(row)
        if until and until <= clock():
            continue
        modes = ["default", *row.get("modes", [])]
        for mode in modes:
            if cfg["reasoning"] and mode not in cfg["reasoning"]:
                continue
            reason = mode if mode != "default" else None
            if mode not in base or name == "ollama":
                base[mode] = runtime.describe(source, model, options.get("region"), reason)
            info = dict(base[mode], model=model)
            if name == "gemini":
                info["engine"] = "generativelanguage.googleapis.com/v1beta/models/" + model + ":generateContent"
            if info["adapter"] != name or (info["delivery"] == "local") != (name == "ollama"):
                raise ValueError("Проверьте способ исполнения.")
            profile = "resource_" + identity([name, model, mode, options.get("region")])[:20]
            if runtime.path_for(root, profile).exists():
                raise ValueError("Имя зарезервировано в проекте.")
            config = dict(name=profile, **info, **options, sha256=sha256(source.encode()).hexdigest(),
                          timeout=300, allow_external=name != "ollama")
            if reason:
                config["reasoning"] = reason
            connections.validate(config, root)
            profiles[profile] = config
    return profiles


def diff(old, data):
    changes = []
    for source in sorted(set(old) | set(data)):
        before, after = old.get(source, {}), data.get(source, {})
        for model in sorted(before.keys() | after.keys()):
            if before.get(model) == after.get(model):
                continue
            kind = "added" if model not in before else "removed" if model not in after else "changed"
            changes.append(dict(provider=source, model=model, change=kind))
    return changes


def refresh(root, repo, cfg, old):
    import runtime
    at = clock()
    errors, public, accounts, profiles, results = {}, {}, {}, {}, []
    if not cfg["offline"]:
        fresh = {}
        for source in catalog.SOURCES:
            try:
                loaded = catalog.public(source)
                if not loaded:
                    raise ValueError("Пустой источник.")
                fresh[source] = model_knowledge.entry(source, loaded, at.isoformat())
                if source in catalog.BENCHMARKS:
                    results.extend(dict(**item, source=source) for item in loaded)
                elif source == "litellm":
                    public.update(loaded)
                else:
                    public[source] = loaded
            except ERRORS:
                errors[source + ".public"] = "Источник недоступен или изменил формат."
        model_knowledge.update(root, fresh)
    for name, options in cfg["access"].items():
        if name not in connections.providers() or cfg["offline"] and name != "ollama":
            raise ValueError("Неизвестный или запрещённый поставщик.")
        try:
            rows = codex_models() if name == "codex" else catalog.account(name, options, public.get(name, {}))
            profiles.update(configs(repo, root, name, rows, options, cfg))
            accounts[name] = rows
        except ERRORS:
            errors[name] = "Проверьте доступ, модель, регион и наличие адаптера."
    previous = old.get("accounts", {})
    changes = diff(previous, accounts)
    # Сбой источника не является свидетельством удаления его моделей.
    for name in errors:
        if name in previous:
            changes = [row for row in changes if row["provider"] != name]
    next_check = at + timedelta(hours=cfg["hours"])
    for config in profiles.values():
        until = deadline(accounts[config["adapter"]][config["model"]])
        if until and until < next_check:
            next_check = until
    data = dict(schema=1, settings=cfg, checked_at=at.isoformat(), next_check=next_check.isoformat(),
                public=public, accounts=accounts, profiles=profiles, errors=errors,
                changes=changes, benchmarks=results, sources={} if cfg["offline"] else catalog.SOURCES)
    previous_public = old.get("public", {})
    # Сравниваем доступные каталоги независимо от сбоя другой службы.
    data["public_changes"] = diff({k: v for k, v in previous_public.items() if k in public}, public)
    if old:
        # Оставляем предыдущий снимок для разбора сбоев. Он не даёт права на запуск.
        runtime.save(root / "resources.previous.json", old)
    runtime.save(root / FILE, data)
    return data


def summary(data):
    if not data:
        return dict(configured=False, next="runtime setup")
    return dict(configured=True, checked_at=data["checked_at"], next_check=data["next_check"],
                enabled=sorted(data["settings"]["access"]),
                expired=expired(data), errors=data["errors"], sources=data["sources"],
                public={k: len(v) for k, v in data["public"].items()},
                accounts={k: len(v) for k, v in data["accounts"].items()},
                profiles=len(data["profiles"]), changes=len(data["changes"]),
                public_changes=len(data["public_changes"]), benchmarks=len(data["benchmarks"]))


def manage(root, repo, args):
    data = load(root)
    if args.action == "setup":
        cfg, detected = settings(args, data, repo)
        return dict(summary(refresh(root, repo, cfg, data)), detected=detected)
    elif args.action == "refresh":
        if not data:
            raise ValueError("Сначала выполните runtime setup.")
        if not args.due or expired(data):
            data = refresh(root, repo, data["settings"], data)
    elif data and expired(data):
        data = refresh(root, repo, data["settings"], data)
    if args.action == "knowledge":
        return model_knowledge.public(root, args, data)
    report = summary(data)
    if data and args.action == "resources":
        if args.provider or args.model:
            for section in ("public", "accounts"):
                report[section] = {key: {m: r for m, r in rows.items() if not args.model or fnmatchcase(m, args.model)}
                                   for key, rows in data[section].items() if not args.provider or key == args.provider}
            report["profiles"] = [v for v in data["profiles"].values()
                                  if (not args.provider or args.provider == v["adapter"])
                                  and (not args.model or fnmatchcase(v["model"], args.model))]
        if args.benchmarks:
            report["benchmarks"] = data["benchmarks"]
        if args.changes:
            report.update(changes=data["changes"], public_changes=data["public_changes"])
    return report


def tariff(root, config):
    data = load(root)
    if not data or expired(data):
        return None
    rate = metadata(root, config).get("tariff")
    if not rate or rate.get("gap"):
        return None
    return dict(id="catalog_" + identity([config["model"], rate])[:20], tariff=rate, at=data["checked_at"])


def auto(root, repo, lock):
    data = load(root)
    if expired(data):
        with lock(root, "project.lock"):
            data = load(root)
            if expired(data):
                refresh(root, repo, data["settings"], data)


def metadata(root, config):
    data = load(root)
    if not data or expired(data):
        return {}
    name, model = config["adapter"], config["model"]
    if config.get("project_adapter") or name in data["errors"]:
        return {}
    return data["accounts"].get(name, {}).get(model) or data["public"].get(name, {}).get(model, {})


def references(root, config, evidence=None):
    """Сведения об одноимённой модели служат только для предварительной оценки."""
    if config.get("project_adapter"):
        return []
    if evidence is None:
        evidence = model_knowledge.index(root)
    vendor = {v: k for k, v in catalog.VENDORS.items()}.get(config["adapter"], config["adapter"])
    rows = evidence.get(vendor + "/" + config["model"], [])
    mode = config.get("reasoning")
    return [row for row in rows if not mode or row.get("mode") in (None, mode)]
