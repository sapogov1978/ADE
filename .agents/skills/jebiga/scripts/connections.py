"""Поиск сред без выполнения адаптеров. Доступ к ключу по ссылке из профиля."""

from hashlib import sha256
from http.client import HTTPConnection, HTTPException
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys

import adapter_catalog
from teams import NAME, checked


CATALOG = Path(__file__).resolve().parents[1] / "references/providers.json"
ERRORS = {
    40: "Для запуска нужен ключ API.",
    41: "Поставщик отклонил доступ. Проверьте ключ, модель и регион.",
    42: "Исчерпана квота или превышена частота запросов.",
    43: "Поставщик отклонил запрос. Проверьте модель и параметры подключения.",
    44: "Поставщик вернул неполный или недопустимый ответ.",
    45: "Проверьте имя модели и параметры запроса.",
    46: "Поставщик вернул другую редакцию модели. Укажите её точное имя и повторите проверку допуска.",
    47: "Не удалось получить ответ по HTTPS. Перед повтором проверьте состояние запроса.",
}


def providers():
    return json.loads(checked(CATALOG).read_text(encoding="utf-8"))


def source_file(path):
    """Включить общий код в автономный файл так же, как при сборке выпуска."""
    source = checked(path).read_text(encoding="utf-8")
    line = re.search(r"^from _api import [a-z_, ]+$", source, re.MULTILINE)
    if line and path.stem in providers() and path.parent.name == "adapters":
        helper = checked(path.with_name("_api.py")).read_text(encoding="utf-8")
        source = source[:line.start()] + helper + source[line.end():]
    return source


def matches(source, entry):
    return sha256(source.encode()).hexdigest() == entry["sha256"]


def builtin(repo, name):
    bundled = checked(CATALOG.parents[1] / "assets" / "adapters")
    return (bundled if bundled.is_dir() else checked(repo / "adapters")) / (name + ".py")


def resolve(repo, adapter, credential, region, root):
    catalog = providers()
    options = {}
    if adapter not in catalog and NAME.fullmatch(adapter):
        record = adapter_catalog.load(root, adapter, catalog)
        source, entry = record["source"], adapter_catalog.entry(record)
        options["project_adapter"] = adapter
    else:
        if adapter in catalog:
            path = builtin(repo, adapter)
            if not path.is_file():
                raise ValueError("Укажите путь к отдельному выпуску адаптера в --adapter.")
        else:
            path = Path(adapter).expanduser()
        source = source_file(path)
        name = next((k for k, v in catalog.items() if matches(source, v)), None)
        if adapter in catalog and name != adapter:
            raise ValueError("Файл адаптера отличается от указанного в каталоге.")
        entry = catalog.get(name, {})
    if entry.get("env"):
        options["credential"] = "env:" + entry["env"] if credential is None else credential
        if entry.get("regions") or region is not None:
            options["region"] = region
        validate_options(entry, options)
    elif credential is not None or region is not None:
        raise ValueError("Для этого адаптера нельзя передавать ключ или регион через Core.")
    return source, options


def validate_options(entry, options):
    regions = entry.get("regions")
    if regions and options.get("region") not in regions:
        raise ValueError("Укажите регион ключа через --region. Варианты — " + ", ".join(regions))
    if not regions and "region" in options:
        raise ValueError("Для этого подключения регион не задают.")
    ref = options.get("credential")
    if isinstance(ref, str):
        if entry.get("origin") == "project" and ref.startswith("env:"):
            if ref != "env:" + entry["env"]:
                raise ValueError("Для этого адаптера используйте переменную " + entry["env"] + ".")
            return
        if re.fullmatch(r"env:[A-Z][A-Z0-9_]{0,80}_API_KEY", ref):
            reserved = {"JEBIGA_API_KEY"}
            for provider in providers().values():
                if provider.get("env") != entry["env"]:
                    reserved.add(provider.get("env"))
                    reserved.update(provider.get("alternative_env", []))
            if ref[4:] not in reserved:
                return
        if re.fullmatch(r"vault:[a-z][a-z0-9_]{0,47}", ref):
            return
        if re.fullmatch(r"keychain:[a-z][a-z0-9_]{0,47}", ref):
            if sys.platform != "darwin":
                raise ValueError("Связка ключей доступна на macOS. Укажите ссылку env:ИМЯ_API_KEY.")
            return
    raise ValueError("Укажите ссылку на ключ этого поставщика в виде env:ИМЯ_API_KEY или keychain:имя.")


def validate(config, root):
    catalog = providers()
    if "project_adapter" in config:
        name = config["project_adapter"]
        if name != config["adapter"]:
            raise ValueError("Имя в ответе адаптера расходится с именем при установке.")
        entry = adapter_catalog.entry(adapter_catalog.load(root, name, catalog))
        if (config["version"] != entry["version"] or config["sha256"] != entry["sha256"]
                or ("credential" in config) != bool(entry.get("env"))):
            raise ValueError("Проверьте версию адаптера и доступ к ключу. Обновите профиль через runtime add с --replace.")
    else:
        entry = catalog.get(config["adapter"], {})
    if entry.get("env"):
        if config["sha256"] != entry["sha256"]:
            raise ValueError("Облачный адаптер не соответствует каталогу. Проверьте его версию.")
        if config["delivery"] != "external" or not config["allow_external"]:
            raise ValueError("Выдача ключа требует delivery=external и разрешения --allow-external.")
        validate_options(entry, config)
    elif "credential" in config or "region" in config:
        raise ValueError("Передача ключа этому адаптеру запрещена.")


def credential_state(config):
    ref = config.get("credential")
    if not ref:
        return "not_required"
    if ref.startswith(("keychain:", "vault:")):
        return "unchecked"
    return "present" if os.environ.get(ref[4:], "").strip() else "missing"


def require_key(config):
    if credential_state(config) == "missing":
        raise ValueError(f"Задайте переменную {config['credential'][4:]} в среде запуска JEBIGA.")


def get_key(config):
    require_key(config)
    kind, name = config["credential"].split(":", 1)
    if kind == "env":
        key = os.environ[name]
    elif kind == "vault":
        import vault
        key = vault.read(config["adapter"], name)
    else:
        try:
            result = subprocess.run(["/usr/bin/security", "find-generic-password", "-s",
                                     "JEBIGA." + config["adapter"], "-a", name, "-w"],
                                    timeout=30, check=True, capture_output=True, stdin=subprocess.DEVNULL,
                                    env={"PATH": "/usr/bin:/bin"})
            key = result.stdout.decode().rstrip("\r\n")
        except (OSError, subprocess.SubprocessError, UnicodeError):
            raise ValueError(f"Проверьте доступ к записи JEBIGA.{config['adapter']} в Связке ключей.") from None
    if not re.fullmatch(r"[!-~]+", key):
        raise ValueError("Проверьте формат ключа API.")
    return key


def environment(catalog):
    hosts = [name for name, info in catalog.items() if any(os.environ.get(flag) for flag in info.get("host_flags", []))]
    return dict(platform=sys.platform, host=hosts[0] if len(hosts) == 1 else "unknown", hints=hosts,
                ssh=bool(os.environ.get("SSH_CONNECTION")), ci=bool(os.environ.get("CI")),
                vscode=bool(os.environ.get("VSCODE_PID")))


def local_models():
    server = HTTPConnection("127.0.0.1", 11434, timeout=2)
    try:
        server.request("GET", "/api/tags")
        response = server.getresponse()
        if response.status == 200:
            models = json.loads(response.read(1_048_576))["models"]
            return [m["name"] for m in models if not m.get("remote_model") and not m.get("remote_host")
                    and isinstance(m.get("name"), str) and "cloud" not in m["name"].lower()]
    except (HTTPException, OSError, ValueError, KeyError, TypeError, AttributeError):
        pass
    finally:
        server.close()
    return None


def discover(repo, provider, probe_local, root=None):
    catalog = providers()
    extra, invalid = adapter_catalog.discover(root, catalog) if root else ({}, [])
    catalog.update(extra)
    if provider and provider not in catalog:
        if provider in invalid:
            raise ValueError("Проверьте установленную копию адаптера.")
        raise ValueError("Выберите адаптер из каталога — " + ", ".join(catalog))
    options = {}
    for name, entry in catalog.items():
        if provider and name != provider:
            continue
        if name in extra:
            state = "ready"
        else:
            try:
                path = builtin(repo, name)
                state = ("ready" if matches(source_file(path), entry) else "changed") if path.is_file() else "separate"
            except (ValueError, OSError):
                state = "unreadable"
        option = dict(adapter=state, auth=entry["auth"], api_key_required=bool(entry.get("env")),
                      access_verified=False, origin=entry.get("origin", "core"))
        if name in extra:
            option.update(version=entry["version"], sha256=entry["sha256"])
        if entry.get("env"):
            option.update(env=entry["env"], key=credential_state({"credential": "env:" + entry["env"]}))
        if entry.get("alternative_env"):
            option["alternative_env"] = {key: credential_state({"credential": "env:" + key})
                                         for key in entry["alternative_env"]}
        if entry.get("regions"):
            option["regions"] = entry["regions"]
        if entry.get("cli"):
            option["cli_installed"] = bool(shutil.which(entry["cli"]))
        if probe_local and entry["auth"] == "local":
            option["local_models"] = local_models()
        options[name] = option
    return dict(environment=environment(catalog), providers=options, invalid_adapters=invalid)
