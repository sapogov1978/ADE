"""Установка автономного JEBIGA Core или комплекта со ссылкой на репозиторий."""

import argparse
import json
from pathlib import Path
import re
import sys
from zipfile import BadZipFile, ZipFile

SOURCE = Path(__file__).resolve().parent
SKILL = Path(".agents/skills/jebiga")
FILES = (
    "scripts/jebiga.py", "scripts/teams.py", "scripts/runtime.py", "scripts/connections.py",
    "references/runtime.md", "references/model-setup.md",
    "references/runtime-reference.md", "references/providers.json",
    "scripts/business_benchmarks.py", "scripts/model_knowledge.py", "assets/model-knowledge.json", "references/model-knowledge.md",
    "scripts/resources.py", "scripts/model_catalog.py", "scripts/vault.py", "references/resources.md",
    "scripts/adapter_catalog.py", "assets/adapter.py.tmpl", "references/adapters.md",
    "scripts/workspace.py", "scripts/language_prompt.py", "assets/task.md", "references/extensions.md", "references/workspace.md",
)
CHAT_FILES = ("SKILL.md", "agents/openai.yaml", "references/session.md")
CLAUDE_SKILL = Path(".claude/skills/jebiga/SKILL.md")
MANIFEST = "scripts/policy/module.json"


def module_payload(module):
    """Модуль содержит исполняемый код. Устанавливайте только доверенные выпуски."""
    if module is None:
        return None, {}
    folder = SOURCE / SKILL
    if Path(module).suffix == ".zip":
        with ZipFile(module) as bundle:
            names = bundle.namelist()
            if MANIFEST not in names or len(set(names)) != len(names):
                raise ValueError("Проверьте состав архива модуля.")
            files = {name: bundle.read(name) for name in names}
        marker = files[MANIFEST]
    else:
        if not (folder / MANIFEST).is_file():
            raise ValueError("Укажите путь к архиву модуля.")
        marker = (folder / MANIFEST).read_bytes()
        files = None
    data = json.loads(marker)
    if (not isinstance(data, dict) or type(data.get("api")) is not int or data["api"] != 1
            or not isinstance(data.get("name"), str) or not isinstance(data.get("version"), str)
            or not re.fullmatch(r"[a-z][a-z0-9_]*", data["name"])
            or not re.fullmatch(r"[0-9]+[.][0-9]+[.][0-9]+", data["version"])):
        raise ValueError("Проверьте имя модуля, версию и версию интерфейса.")
    paths = data.get("files")
    if (not isinstance(paths, list) or "scripts/policy/__init__.py" not in paths
            or any(not isinstance(k, str) or k in FILES + CHAT_FILES or not re.fullmatch(
                r"(scripts/policy/[a-z_][a-z0-9_]*[.]py|references/[a-z_][a-z0-9_]*[.]md)", k) for k in paths)
            or len(set(paths)) != len(paths)):
        raise ValueError("Проверьте пути модуля.")
    if files is None:
        if data["name"] != module:
            raise ValueError("Нет такого модуля в этом комплекте.")
        files = {MANIFEST: marker, **{k: (folder / k).read_bytes() for k in paths}}
    if set(files) != {MANIFEST, *paths}:
        raise ValueError("Файлы архива расходятся с описанием модуля.")
    return data, files


def payload(chat=False):
    files = {name: SOURCE / SKILL / name for name in FILES + (CHAT_FILES if chat else ())}
    folder = SOURCE / SKILL / "assets/adapters" if (SOURCE / "CORE").is_file() else SOURCE / "adapters"
    names = json.loads(files["references/providers.json"].read_text(encoding="utf-8"))
    for name in [*names, "_api"]:
        if not re.fullmatch("[a-z_][a-z0-9_]*", name):
            raise ValueError("Проверьте имя адаптера.")
        files["assets/adapters/" + name + ".py"] = folder / (name + ".py")
    for path in files.values():
        if path.is_symlink() or not path.is_file():
            raise ValueError(f"Проверьте исходный файл JEBIGA — {path}")
    return files


def claude_entry(project):
    """Проверить путь до записи файлов проекта. Чужую команду сохраняем."""
    source = SOURCE / CLAUDE_SKILL
    if source.is_symlink() or not source.is_file():
        raise ValueError(f"Нет исходного файла команды /jebiga — {source}")
    content = source.read_bytes()
    for parent in reversed(CLAUDE_SKILL.parents):
        folder = project / parent
        if folder.is_symlink() or (folder.exists() and not folder.is_dir()):
            raise ValueError(f"Проверьте каталог команды /jebiga — {folder}")
    old_command = project / ".claude/commands/jebiga.md"
    if old_command.is_symlink() or old_command.exists():
        raise ValueError(f"Команда /jebiga уже занята — {old_command}")
    target = project / CLAUDE_SKILL
    if target.is_symlink() or (target.exists() and (not target.is_file() or target.read_bytes() != content)):
        raise ValueError(f"Команда /jebiga уже занята. Файл сохранён — {target}")
    return content


def install(project, core=False, module=None, chat=None):
    target = project / SKILL
    state = project / ".jebiga"
    if not project.is_dir():
        raise ValueError("Укажите существующий каталог проекта.")
    if project == SOURCE:
        print("Базовый комплект уже входит в репозиторий JEBIGA.")
        return
    core = core or (SOURCE / "CORE").is_file()
    with_chat = not core if chat is None else chat
    files = {k: path.read_bytes() for k, path in payload(with_chat).items()}
    entry = claude_entry(project) if with_chat else None
    if not core and not module and (SOURCE / SKILL / MANIFEST).is_file():
        module = json.loads((SOURCE / SKILL / MANIFEST).read_bytes())["name"]
    metadata, extra = module_payload(module)
    guard = state / "required-policy"
    extensions = state / "extensions"
    for item in (target.parent.parent, target.parent, target, state, state / "source", state / "core", extensions,
                 target / "scripts", target / "scripts/policy", target / "references", target / MANIFEST, guard):
        if item.is_symlink():
            raise ValueError(f"Установка через символьную ссылку запрещена — {item}")
    if guard.exists():
        if metadata and guard.read_text(encoding="utf-8").strip() != metadata["name"]:
            raise ValueError("Для проекта уже выбран другой модуль правил.")
        if not metadata and not (target / MANIFEST).is_file():
            raise ValueError("Проекту нужен прежний модуль правил.")
    elif state.exists() and not target.exists() and (not metadata or metadata["name"] != "management") and (
            (state / "budget.json").exists() or any((state / "tasks").glob("*/qualifications.json"))
            or any((state / "tasks").glob("*/staffing.json"))):
        raise ValueError("Обнаружены журналы JEBIGA 0.8.0. Подключите модуль management через --module.")
    if extensions.exists() and not extensions.is_dir():
        raise ValueError(f"Ожидался каталог — {extensions}")
    if target.exists():
        if (target / "core").is_symlink() or (target / "core").is_file() != core:
            raise ValueError("В проекте уже установлен другой вариант JEBIGA. Его файлы сохранены.")
        for name, original in files.items():
            file = target / name
            if (any((target / p).is_symlink() for p in Path(name).parents)
                    or file.is_symlink() or not file.is_file()
                    or file.read_bytes() != original):
                raise ValueError(f"Существующий навык отличается. Файлы сохранены — {target}")
    for name, content in extra.items():
        path = target / name
        if path.is_symlink() or (path.exists() and (not path.is_file() or path.read_bytes() != content)):
            raise ValueError(f"Файл модуля отличается. Файл сохранён — {name}")
    link = state / ("core" if core else "source")
    expected = "standalone" if core else str(SOURCE)
    if state.exists():
        if not link.is_file() or link.read_text(encoding="utf-8").strip() != expected:
            raise ValueError(f"Каталог уже занят — {state}")
    else:
        state.mkdir()
        (state / ".gitignore").write_text("*\n", encoding="utf-8")
        link.write_text(expected + "\n", encoding="utf-8")
    extensions.mkdir(exist_ok=True)
    if not target.exists():
        target.mkdir(parents=True)
        if core:
            (target / "core").write_text("standalone\n", encoding="utf-8")
        for name, original in files.items():
            (target / name).parent.mkdir(parents=True, exist_ok=True)
            (target / name).write_bytes(original)
    if metadata:
        guard.write_text(metadata["name"] + "\n", encoding="utf-8")
        for name in sorted(extra, key=lambda k: k == MANIFEST):
            dest = target / name
            if not dest.exists():
                dest.parent.mkdir(parents=True, exist_ok=True)
                dest.write_bytes(extra[name])
        print(f"Модуль правил — {metadata['name']} {metadata['version']}")
    if entry is not None:
        command = project / CLAUDE_SKILL
        if not command.exists():
            command.parent.mkdir(parents=True, exist_ok=True)
            with command.open("xb") as file:
                file.write(entry)
        print("Откройте проект в чате с поддержкой Agent Skills. В Claude Code введите /jebiga.")
    print(f"Базовый комплект JEBIGA — {target}")
    print("Настройка моделей и доступа — python3 .agents/skills/jebiga/scripts/jebiga.py runtime setup")
    if core:
        print("JEBIGA Core готов. Для подключения команды см. .agents/skills/jebiga/references/extensions.md.")
    else:
        print(f"Источник ролей — {SOURCE}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("project", type=Path, help="Каталог целевого проекта")
    parser.add_argument("--setup", action="store_true", help="Открыть настройку реестра после установки")
    parser.add_argument("--core", action="store_true", help="Установить автономный JEBIGA Core")
    parser.add_argument("--chat", action=argparse.BooleanOptionalAction,
                        help="Установить интеграцию чата из исходного репозитория")
    parser.add_argument("--module", help="Имя модуля из комплекта или путь к доверенному архиву")
    args = parser.parse_args()
    try:
        install(args.project.resolve(), args.core, args.module, args.chat)
        if args.setup:
            import subprocess
            cli = args.project.resolve() / SKILL / "scripts/jebiga.py"
            sys.exit(subprocess.call([sys.executable, cli, "runtime", "setup"], cwd=args.project.resolve()))
    except (ValueError, OSError, BadZipFile) as error:
        sys.exit(f"Ошибка JEBIGA. {error}")
