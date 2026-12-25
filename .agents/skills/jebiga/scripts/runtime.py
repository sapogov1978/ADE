"""Открытый протокол исполнения JEBIGA. Запуск только по явной команде."""

from datetime import datetime, timezone
from hashlib import sha256
import json
import os
from pathlib import Path
import re
import signal
import subprocess
import sys
import tempfile
import time
from uuid import uuid4

import adapter_catalog
import connections
import resources
from teams import NAME, VERSION, checked, strings


API = 1
MODEL = re.compile(r"[a-zA-Z0-9][a-zA-Z0-9._:/@+-]{0,199}")
RECEIPT = re.compile(r"[0-9a-f]{32}")
FIELDS = {"adapter", "version", "engine", "model", "delivery", "tools"}


def commands(parser, resolve=False):
    cmd = parser.add_parser("runtime", help="Подключить или проверить среду исполнения")
    actions = cmd.add_subparsers(dest="action", required=True)
    adapter_catalog.commands(actions)
    resources.commands(actions)
    actions.add_parser("list")
    find = actions.add_parser("discover", help="Показать среду запуска, адаптеры и требования к ключам")
    find.add_argument("--provider")
    find.add_argument("--full", action="store_true", help="Показать все профили без сокращения")
    find.add_argument("--probe-local", action="store_true", help="Запросить список моделей локального сервера")
    actions.add_parser("check").add_argument("name")
    add = actions.add_parser("add")
    add.add_argument("name")
    add.add_argument("--adapter", required=True, help="Имя из каталога или путь к доверенному файлу Python")
    add.add_argument("--credential", help="Ссылка на ключ. Укажите env:ИМЯ_API_KEY или keychain:имя")
    add.add_argument("--region", help="Регион обслуживания ключа")
    add.add_argument("--model", required=True)
    add.add_argument("--reasoning", help="Режим рассуждений, который подтверждает адаптер")
    add.add_argument("--allow-external", action="store_true")
    add.add_argument("--replace", action="store_true")
    add.add_argument("--timeout", type=int, default=300)
    run = parser.add_parser("run", help="Передать задание из стандартного ввода выбранному исполнителю")
    run.add_argument("task")
    run.add_argument("role", nargs="?" if resolve else None)
    run.add_argument("--runtime", required=not resolve)
    return run


def now():
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def save(path, data):
    checked(path)
    path.parent.mkdir(exist_ok=True)
    with tempfile.TemporaryDirectory(dir=path.parent) as tmp:
        new = Path(tmp) / "data"
        new.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        new.replace(path)


def path_for(root, name):
    if not NAME.fullmatch(name):
        raise ValueError("Недопустимое имя среды исполнения.")
    return checked(checked(root / "runtimes") / (name + ".json"))


def valid_metadata(data):
    if (not isinstance(data, dict) or data.keys() != FIELDS
            or not all(isinstance(data[key], str) and 0 < len(data[key]) <= 256 for key in FIELDS - {"tools"})
            or not NAME.fullmatch(data["adapter"]) or not VERSION.fullmatch(data["version"])
            or not MODEL.fullmatch(data["model"]) or data["delivery"] not in ("local", "external")):
        raise ValueError("Недопустимое описание среды исполнения.")
    strings(data, "tools", NAME)
    return data


def read_profile(root, name):
    path = path_for(root, name)
    if path.is_file():
        record = json.loads(path.read_text(encoding="utf-8"))
    else:
        data = resources.load(root)
        cfg = data.get("profiles", {}).get(name)
        if not cfg or resources.expired(data):
            raise ValueError(f"Среда {name} недоступна. Проверьте runtime resources.")
        adapter = cfg["adapter"]
        if adapter not in connections.providers():
            raise ValueError("Неизвестный адаптер реестра.")
        code = connections.source_file(connections.builtin(Path(__file__).resolve().parents[4], adapter))
        if not connections.matches(code, connections.providers()[adapter]):
            raise ValueError("Проверьте адаптер реестра.")
        record = dict(profile=cfg, source=code)
    if not isinstance(record, dict) or set(record) != {"profile", "source"}:
        raise ValueError("Проверьте файл среды исполнения.")
    config, source = record["profile"], record["source"]
    required = FIELDS | {"name", "sha256", "timeout", "allow_external"}
    if (not isinstance(config, dict) or config.keys() - {"credential", "region", "project_adapter", "reasoning"} != required
            or config["name"] != name or type(config["timeout"]) is not int or not 1 <= config["timeout"] <= 3600
            or type(config["allow_external"]) is not bool or not isinstance(source, str)
            or config["sha256"] != sha256(source.encode()).hexdigest()):
        raise ValueError("Изменён файл среды исполнения. Проверьте адаптер.")
    valid_metadata({k: config[k] for k in FIELDS})
    if "reasoning" in config:
        effort(config["reasoning"])
    if config["delivery"] == "external" and not config["allow_external"]:
        raise ValueError("Внешняя передача не разрешена.")
    connections.validate(config, root)
    return config, source


def profile(root, name):
    config = read_profile(root, name)[0]
    require_available(root, config)
    return config


def blocked(root, config):
    key = sha256(json.dumps(config, sort_keys=True).encode()).hexdigest()
    return checked(checked(root / "runtimes") / (key + ".blocked"))


def require_available(root, config):
    connections.require_key(config)
    if blocked(root, config).exists():
        raise ValueError(f"Среда не прошла последнюю проверку. Выполните runtime check {config['name']}.")


def invoke(source, payload, timeout, config=None, root=None):
    # Доверенный адаптер работает вне проекта. Каталог не изолирует процесс от ОС.
    env = {key: os.environ[key] for key in ("PATH", "HOME", "USERPROFILE", "SYSTEMROOT", "LANG", "TMPDIR")
           if key in os.environ}
    if config and "credential" in config:
        connections.validate(config, root)
        if payload["action"] != "run" or sha256(source.encode()).hexdigest() != config["sha256"]:
            raise ValueError("Проверьте адаптер перед передачей ключа.")
        env["JEBIGA_API_KEY"] = connections.get_key(config)
    with tempfile.TemporaryDirectory() as folder:
        script = Path(folder) / "adapter.py"
        script.write_text(source, encoding="utf-8")
        with subprocess.Popen([sys.executable, "-I", str(script)], cwd=folder, env=env,
                              stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.DEVNULL,
                              start_new_session=True) as process:
            try:
                out, _ = process.communicate(json.dumps(dict(api=API, **payload)).encode(), timeout=timeout)
            except subprocess.TimeoutExpired:
                if os.name == "posix":
                    try:
                        os.killpg(process.pid, signal.SIGKILL)
                    except ProcessLookupError:
                        pass
                else:
                    process.kill()
                process.wait()
                raise ValueError("Истекло время ожидания адаптера. Проверьте состояние запуска.") from None
    if process.returncode:
        if "JEBIGA_API_KEY" in env and process.returncode in connections.ERRORS:
            raise ValueError(connections.ERRORS[process.returncode])
        raise ValueError("Адаптер завершился с ошибкой. Проверьте его доступность и настройки.")
    try:
        reply = json.loads(out)
    except (ValueError, UnicodeError):
        raise ValueError("Адаптер вернул некорректный JSON.") from None
    if (not isinstance(reply, dict) or type(reply.get("api")) is not int or reply.pop("api") != API
            or reply.get("model") != payload["model"]):
        raise ValueError("Версия протокола или модель ответа расходится с запросом.")
    if "JEBIGA_API_KEY" in env and json.dumps(env["JEBIGA_API_KEY"])[1:-1] in json.dumps(reply):
        raise ValueError("Ответ содержит ключ API. Проверьте адаптер.")
    return reply


def effort(value):
    if not isinstance(value, str) or not re.fullmatch(r"[a-z][a-z0-9_]{0,23}", value):
        raise ValueError("Проверьте режим рассуждений.")
    return value


def describe(source, model, region=None, reasoning=None):
    if not MODEL.fullmatch(model):
        raise ValueError("Недопустимое имя модели.")
    payload = dict(action="describe", model=model)
    if region:
        payload["region"] = region
    if reasoning is not None:
        payload["reasoning"] = effort(reasoning)
    info = invoke(source, payload, 15)
    if info.pop("reasoning", None) != reasoning:
        raise ValueError("Адаптер не подтвердил режим рассуждений.")
    if info.pop("available", None) is not True:
        raise ValueError("Адаптер или модель недоступны.")
    return valid_metadata(info)


def verify(root, config, source, check_key=False):
    marker = blocked(root, config)
    try:
        if describe(source, config["model"], config.get("region"), config.get("reasoning")) != {k: config[k] for k in FIELDS}:
            raise ValueError("Среда изменилась. Обновите профиль и проверьте квалификацию.")
        if check_key and "credential" in config:
            connections.get_key(config)
    except (OSError, ValueError):
        save(marker, dict(failed=now()))
        raise
    marker.unlink(missing_ok=True)


def profiles(root, invalid=None):
    data = resources.load(root)
    if data and not resources.expired(data):
        for config in data["profiles"].values():
            yield dict(config, blocked=blocked(root, config).exists(), key=connections.credential_state(config))
    for path in sorted(checked(root / "runtimes").glob("*.json")):
        try:
            config = read_profile(root, path.stem)[0]
        except (OSError, ValueError):
            if invalid is None:
                yield dict(name=path.stem, invalid=True, blocked=True)
            else:
                invalid.append(path.stem)
            continue
        yield dict(config, blocked=blocked(root, config).exists(), key=connections.credential_state(config))


def discover(root, repo, args):
    info = connections.discover(repo, args.provider, args.probe_local, root)
    info["registry"] = resources.summary(resources.load(root))
    info["invalid_profiles"] = []
    info["profiles"] = [{k: p[k] for k in ("name", "adapter", "model", "delivery", "blocked", "key",
                                          "credential", "region", "reasoning") if k in p}
                        for p in profiles(root, info["invalid_profiles"]) if not args.provider or p["adapter"] == args.provider]
    if len(info["profiles"]) > 20 and not getattr(args, "full", False):
        info["profiles_total"] = len(info["profiles"])
        info["profiles"] = info["profiles"][:20]
        info["full"] = "runtime discover --full"
    return info


def manage(root, repo, args):
    if args.action in resources.ACTIONS:
        return resources.manage(root, repo, args)
    if args.action in ("init", "install", "uninstall"):
        return adapter_catalog.manage(root, args, connections.providers(), save)
    if args.action == "list":
        return list(profiles(root))
    path = path_for(root, args.name)
    if args.action == "check":
        config, source = read_profile(root, args.name)
        verify(root, config, source, check_key=True)
        if "credential" in config:
            return dict(profile=config, available=True, key="present", access_verified=False)
        return dict(profile=config, available=True)
    if args.name in resources.load(root).get("profiles", {}):
        raise ValueError("Имя принадлежит реестру. Выберите другое имя.")
    if path.exists() and not args.replace:
        raise ValueError("Имя уже занято. Для смены среды укажите --replace.")
    if not 1 <= args.timeout <= 3600:
        raise ValueError("Укажите время ожидания от 1 до 3600 секунд.")
    source, options = connections.resolve(repo, args.adapter, args.credential, args.region, root)
    if "credential" in options and not args.allow_external:
        raise ValueError("Для передачи данных поставщику укажите --allow-external.")
    reasoning = getattr(args, "reasoning", None)
    info = describe(source, args.model, options.get("region"), reasoning)
    if reasoning is not None:
        options["reasoning"] = reasoning
    if info["delivery"] == "external" and not args.allow_external:
        raise ValueError("Эта среда передаёт данные внешней службе. Для разрешения укажите --allow-external.")
    config = dict(name=args.name, **info, sha256=sha256(source.encode()).hexdigest(),
                  timeout=args.timeout, allow_external=args.allow_external, **options)
    connections.validate(config, root)
    save(path, dict(profile=config, source=source))
    blocked(root, config).unlink(missing_ok=True)
    return config


def receipt_path(task, number):
    if not RECEIPT.fullmatch(number):
        raise ValueError("Неверный идентификатор запуска.")
    return checked(checked(task / "runs") / (number + ".json"))


def receipt(task, number, profile, binding):
    path = receipt_path(task, number)
    row = json.loads(path.read_text(encoding="utf-8"))
    if (not isinstance(row, dict) or row.get("id") != number or row.get("task") != task.name
            or row.get("status") != "completed" or row.get("binding") != binding
            or row.get("runtime") != profile or row.get("role") != binding["role"]):
        raise ValueError("Для проверки нужен успешный контрольный запуск этого кандидата.")
    return row


def output(reply, number):
    if (reply.keys() != {"model", "id", "result", "usage"} or reply["id"] != number
            or not isinstance(reply["result"], str) or not reply["result"].strip()
            or not isinstance(reply["usage"], dict)
            or any(not NAME.fullmatch(k) or type(v) is not int or v < 0 for k, v in reply["usage"].items())):
        raise ValueError("Проверьте номер запуска, результат и расход ресурсов.")
    return reply["result"], reply["usage"]


def dispatch(task, role, config, source, instructions, context, binding):
    number = uuid4().hex
    path = receipt_path(task, number)
    data = dict(id=number, model=config["model"], task=task.name, role=role,
                purpose=binding.get("purpose", "work"), instructions=instructions, context=context)
    for field in ("region", "reasoning"):
        if field in config:
            data[field] = config[field]
    row = dict(id=number, task=task.name, role=role, runtime=config, binding=binding,
               input_sha256=sha256(json.dumps(data, sort_keys=True).encode()).hexdigest(),
               status="running", started=now())
    rate = resources.tariff(task.parents[1], config)
    if rate:
        row["catalog_rate"] = rate
    save(path, row)
    start = time.monotonic()
    try:
        reply = invoke(source, dict(action="run", **data), config["timeout"], config, task.parents[1])
        if reply.pop("reasoning", None) != config.get("reasoning"):
            raise ValueError("Не подтверждён режим рассуждений.")
        result, usage = output(reply, number)
        row.update(status="completed", result=result, usage=usage)
    except (OSError, ValueError) as error:
        row.update(status="failed")
        raise ValueError(f"Запуск {number} не завершён. {error}") from error
    finally:
        row.update(ended=now(), elapsed_ms=round(1000 * (time.monotonic() - start)))
        save(path, row)
    return row
