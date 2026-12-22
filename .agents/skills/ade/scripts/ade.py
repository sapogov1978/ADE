"""Карточки задач и выбор ролей из выпусков ADE или репозитория Git."""

import argparse
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import tomllib

SKILL = Path(__file__).resolve().parents[1]
PROJECT = SKILL.parents[2]
STATE = PROJECT / ".ade"
ROLE = re.compile(r"ade_[a-z][a-z0-9_]*")
TASK = re.compile(r"ADE-[0-9]{3,}")
CORE_VERSION = "0.2.0"
ANALYST = "ade_business_analyst"
CORE_ROLE = SKILL / "assets" / f"{ANALYST}.toml"
TOPIC = re.compile(r"[a-z][a-z0-9_]*")
PACKS = {"roles": ("ade-roles/1", "catalogs", ROLE),
         "expertise": ("ade-expertise/1", "expertise-catalogs", TOPIC)}
VERSION = re.compile(r"(?:0|[1-9][0-9]*)\.(?:0|[1-9][0-9]*)\.(?:0|[1-9][0-9]*)")


def check_path(path):
    if path.is_symlink():
        raise ValueError(f"Символьная ссылка вместо файла или каталога ADE — {path}")
    return path


def source():
    check_path(STATE)
    if standalone():
        # В новой копии целевого проекта каталог .ade отсутствует в Git.
        if not STATE.exists():
            STATE.mkdir()
            (STATE / ".gitignore").write_text("*\n", encoding="utf-8")
            (STATE / "core").write_text("standalone\n", encoding="utf-8")
        if not check_path(STATE / "core").is_file():
            raise ValueError("Каталог .ade уже занят. Проверьте установку Core.")
        return PROJECT
    link = check_path(STATE / "source")
    if os.environ.get("ADE_HOME"):
        return Path(os.environ["ADE_HOME"]).expanduser().resolve()
    if link.is_file():
        return Path(link.read_text(encoding="utf-8").strip())
    if (PROJECT / "roles").is_dir() and (PROJECT / "install.py").is_file():
        return PROJECT
    raise ValueError("Укажите локальный каталог ADE в ADE_HOME или выполните install.py.")


def git(repo, *args):
    result = subprocess.run(
        ["git", "-C", str(repo), *args], capture_output=True, encoding="utf-8"
    )
    if result.returncode:
        raise ValueError(f"Не удалось прочитать каталог ADE. {result.stderr.strip()}")
    return result.stdout


def revision(repo):
    if standalone():
        version = latest_version("roles")
        return "roles-" + version if version else "core"
    return git(repo, "rev-parse", "--verify", "HEAD^{commit}").strip()


def describe(name, raw):
    data = tomllib.loads(raw)
    if data.get("name") != name:
        raise ValueError(f"Имя роли должно совпадать с именем файла — {name}")
    for key in ("description", "developer_instructions"):
        if not isinstance(data.get(key), str) or not data[key].strip():
            raise ValueError(f"Заполните поле {key} для {name}.")
    return data["description"]


def standalone():
    return check_path(CORE_ROLE).is_file()


def version_key(value):
    if not isinstance(value, str) or not VERSION.fullmatch(value):
        raise ValueError("Укажите версию каталога в формате X.Y.Z.")
    return tuple(map(int, value.split(".")))


def unique_fields(items):
    fields = dict(items)
    if len(fields) != len(items):
        raise ValueError("Повтор поля или имени в пакете.")
    return fields


def parse_expertise(name, raw):
    data = tomllib.loads(raw)
    instructions = data.get("instructions")
    if (not TOPIC.fullmatch(name) or data.get("name") != name
            or not isinstance(data.get("description"), str) or not data["description"].strip()
            or not isinstance(instructions, dict) or not instructions):
        raise ValueError(f"Проверьте описание экспертизы {name}.")
    for role, text in instructions.items():
        if not ROLE.fullmatch(role) or not isinstance(text, str) or not text.strip():
            raise ValueError(f"Проверьте инструкции {name} для {role}.")
    return data


def latest_version(kind):
    folder = check_path(STATE / PACKS[kind][1])
    versions = (p.stem for p in folder.glob("*.json") if VERSION.fullmatch(p.stem))
    return max(versions, key=version_key, default=None)


def read_pack(path, kind):
    data = json.loads(check_path(path).read_text(encoding="utf-8"), object_pairs_hook=unique_fields)
    fmt, _, pattern = PACKS[kind]
    if not isinstance(data, dict) or data.get("format") != fmt:
        raise ValueError(f"Ожидался формат {fmt}.")
    version_key(data.get("version"))
    entries = data.get(kind)
    if not isinstance(entries, dict) or not entries:
        raise ValueError("В пакете нет профилей.")
    for name, raw in entries.items():
        if name == ANALYST or not pattern.fullmatch(name) or not isinstance(raw, str):
            raise ValueError(f"Недопустимый профиль в пакете — {name}.")
        if kind == "roles":
            describe(name, raw)
        else:
            parse_expertise(name, raw)
    return data


def installed_entries(kind, version):
    version_key(version)
    pack = read_pack(check_path(STATE / PACKS[kind][1]) / f"{version}.json", kind)
    if pack["version"] != version:
        raise ValueError("Версия файла ролей не совпадает с версией задачи.")
    return pack[kind]


def install_pack(path, kind):
    if not standalone():
        raise ValueError("Пакеты предназначены для автономного Core. В режиме Git обновите источник ролей.")
    pack = read_pack(path, kind)
    version = pack["version"]
    previous = latest_version(kind)
    directory = check_path(STATE / PACKS[kind][1])
    if previous:
        if version_key(version) < version_key(previous):
            raise ValueError(f"Уже установлен более новый выпуск {previous}.")
        old = installed_entries(kind, previous)
        removed = old.keys() - pack[kind].keys()
        if removed:
            raise ValueError("В новом каталоге отсутствуют профили — " + ", ".join(sorted(removed)))
        if version == previous:
            if old != pack[kind]:
                raise ValueError("Версия уже существует с другим составом. Выпустите новую версию.")
            print(f"Каталог {kind} {version} уже установлен.")
            return
    directory.mkdir(exist_ok=True)
    # Пока запись не завершена, каталог не виден командам new и list.
    with tempfile.TemporaryDirectory(dir=directory) as temp:
        tmp = Path(temp) / "pack"
        tmp.write_text(json.dumps(pack, ensure_ascii=False), encoding="utf-8")
        os.link(tmp, directory / f"{version}.json")
    print(f"Установлен каталог {kind} {version}. Профилей в выпуске — {len(pack[kind])}.")


def index(repo, rev, kind="roles"):
    entries = git(repo, "ls-tree", "-rz", rev, kind + "/").split("\0")
    profiles = {}
    for entry in entries:
        if not entry.endswith(".toml"):
            continue
        metadata, path = entry.split("\t", 1)
        mode, object_type, blob = metadata.split()
        if object_type != "blob" or mode not in ("100644", "100755"):
            raise ValueError(f"Ожидался обычный файл — {path}")
        name = Path(path).stem
        if not PACKS[kind][2].fullmatch(name) or name in profiles:
            raise ValueError(f"Недопустимое или повторное имя профиля — {path}")
        profiles[name] = blob
    if not profiles and kind == "roles":
        raise ValueError("В версии каталога нет профилей.")
    return profiles


def local_profiles(repo, kind="roles"):
    """Снимок для испытания ролей до коммита. Не меняет индекс Git."""
    result = {}
    for path in check_path(repo / kind).rglob("*.toml"):
        name = path.stem
        if not PACKS[kind][2].fullmatch(name) or name in result:
            raise ValueError(f"Недопустимое или повторное имя профиля — {path}")
        result[name] = check_path(path).read_text(encoding="utf-8")
    if not result and kind == "roles":
        raise ValueError("В каталоге нет профилей.")
    return result


def role_sources(repo, rev, task):
    if rev == "core" or rev.startswith("roles-"):
        if not standalone():
            raise ValueError("Для этой задачи требуется ADE Core.")
        roles = {ANALYST: CORE_ROLE.read_text(encoding="utf-8")}
        if rev != "core":
            for version in rev.removeprefix("roles-").split("+"):
                for name, raw in installed_entries("roles", version).items():
                    roles.setdefault(name, raw)
        return roles
    if rev == "local":
        snapshot = check_path(task / "local-catalog.json")
        return json.loads(snapshot.read_text(encoding="utf-8"))
    return index(repo, rev)


def read_profile(repo, rev, value):
    if rev in ("local", "core") or rev.startswith("roles-"):
        return value
    return git(repo, "cat-file", "blob", value)


def catalog(repo, rev, entries):
    return {name: describe(name, read_profile(repo, rev, value)) for name, value in entries.items()}


def topic_catalog(repo, rev, task=None):
    """Прочитать экспертизы из тех же источников, что и роли."""
    if rev == "local":
        path = check_path(task / "local-expertise.json")
        entries = json.loads(path.read_text(encoding="utf-8")) if path.exists() else {}
    elif rev == "core" or rev.startswith("roles-"):
        if task is None:
            versions = latest_version("expertise")
        else:
            path = check_path(task / "expertise-revision")
            versions = path.read_text(encoding="utf-8").strip() if path.exists() else None
        topics = {}
        for version in (versions.split("+") if versions else ()):
            for name, raw in installed_entries("expertise", version).items():
                topics.setdefault(name, (version, parse_expertise(name, raw)))
        return topics
    else:
        entries = index(repo, rev, "expertise")
    return {key: (rev, parse_expertise(key, read_profile(repo, rev, raw)))
            for key, raw in entries.items()}


def new_task(repo, local=False):
    if local and standalone():
        raise ValueError("Испытания --local-roles доступны в режиме Git.")
    rev = "local" if local else revision(repo)
    entries = local_profiles(repo) if local else role_sources(repo, rev, None)
    roles = catalog(repo, rev, entries)
    if local:
        topics = local_profiles(repo, "expertise")
        for name, raw in topics.items():
            parse_expertise(name, raw)
    elif not standalone():
        topic_catalog(repo, rev)
    version = latest_version("expertise") if standalone() else None
    if version:
        installed_entries("expertise", version)
    template = (SKILL / "assets/task.md").read_text(encoding="utf-8")
    tasks = check_path(STATE / "tasks")
    tasks.mkdir(parents=True, exist_ok=True)
    number = max((int(p.name[4:]) for p in tasks.iterdir() if TASK.fullmatch(p.name)), default=0)
    while True:
        number += 1
        task = tasks / f"ADE-{number:03d}"
        try:
            task.mkdir()
            break
        except FileExistsError:
            continue
    (task / "roles").mkdir()
    if local:
        (task / "local-catalog.json").write_text(json.dumps(entries, ensure_ascii=False), encoding="utf-8")
        (task / "local-expertise.json").write_text(json.dumps(topics, ensure_ascii=False), encoding="utf-8")
    if version:
        (task / "expertise-revision").write_text(version + "\n", encoding="utf-8")
    (task / "revision").write_text(rev + "\n", encoding="utf-8")
    (task / "task.md").write_text(template.replace("ADE-NNN", task.name), encoding="utf-8")
    print((task / "task.md").relative_to(PROJECT))
    return task, rev, roles


def open_task(task_id):
    if not TASK.fullmatch(task_id):
        raise ValueError(f"Недопустимый номер задачи — {task_id}")
    task = check_path(check_path(STATE / "tasks") / task_id)
    rev = check_path(task / "revision").read_text(encoding="utf-8").strip()
    if rev.startswith("roles-"):
        for version in rev.removeprefix("roles-").split("+"):
            version_key(version)
    elif rev not in ("local", "core") and not re.fullmatch(r"[0-9a-f]{40}|[0-9a-f]{64}", rev):
        raise ValueError("Неверная версия каталога в карточке задачи.")
    check_path(task / "roles")
    check_path(task / "task.md")
    return task, rev


def write_atomic(path, text):
    check_path(path)
    with tempfile.TemporaryDirectory(dir=path.parent) as temp:
        updated = Path(temp) / "new"
        updated.write_text(text, encoding="utf-8")
        updated.replace(path)


def extend_task(repo, task, rev):
    if not standalone() or not (rev == "core" or rev.startswith("roles-")):
        raise ValueError("Дополнение каталога задачи доступно в ADE Core.")
    latest = revision(repo)
    current = role_sources(repo, rev, task)
    additions = role_sources(repo, latest, None).keys() - current.keys()
    topics = topic_catalog(repo, latest).keys() - topic_catalog(repo, rev, task).keys()
    if topics:
        path = check_path(task / "expertise-revision")
        old = path.read_text(encoding="utf-8").strip() if path.exists() else ""
        write_atomic(path, (old + "+" if old else "") + latest_version("expertise") + "\n")
        print("Доступны дополнительные экспертизы — " + ", ".join(sorted(topics)))
    if additions:
        extended = latest if rev == "core" else rev + "+" + latest.removeprefix("roles-")
        write_atomic(task / "revision", extended + "\n")
        print("Доступны дополнительные роли — " + ", ".join(sorted(additions)))
    if not additions and not topics:
        print("Новых ролей и экспертиз для этой задачи нет.")


def add_roles(repo, task, rev, names):
    roles = role_sources(repo, rev, task)
    pending = {}
    for name in names:
        if not ROLE.fullmatch(name) or name not in roles:
            raise ValueError(f"В этой версии каталога нет роли {name}.")
        raw = read_profile(repo, rev, roles[name])
        describe(name, raw)
        path = check_path(task / "roles" / f"{name}.toml")
        if path.exists() and path.read_text(encoding="utf-8") != raw:
            raise ValueError(f"Локальный профиль изменён. Сохранён исходный файл {path}.")
        pending[path] = raw
    for path, raw in pending.items():
        if not path.exists():
            with path.open("x", encoding="utf-8") as output:
                output.write(raw)
        print(path.relative_to(PROJECT))


def agent_brief(repo, task, rev, role, names=()):
    """Собрать инструкции для одного агента. Базовый профиль остаётся неизменным."""
    if not ROLE.fullmatch(role):
        raise ValueError("Недопустимое имя роли.")
    profile = check_path(task / "roles" / f"{role}.toml")
    if not profile.is_file():
        raise ValueError(f"Сначала подключите роль {role} через add.")
    base = profile.read_text(encoding="utf-8")
    describe(role, base)
    folder = check_path(task / "expertise")
    path = check_path(folder / f"{role}.json")
    active = json.loads(path.read_text(encoding="utf-8")) if path.exists() else []
    if not isinstance(active, list) or not all(isinstance(n, str) for n in active):
        raise ValueError(f"Проверьте назначения в {path}.")
    selected = list(dict.fromkeys([*active, *names]))
    topics = topic_catalog(repo, rev, task) if selected else {}
    lines = [tomllib.loads(base)["developer_instructions"].strip()]
    for name in selected:
        if name not in topics:
            raise ValueError(f"В задаче нет экспертизы {name}.")
        version, topic = topics[name]
        if role not in topic["instructions"]:
            raise ValueError(f"Экспертиза {name} не предназначена для {role}.")
        lines.append(f"Экспертиза {name} ({version})\n" + topic["instructions"][role].strip())
    if names and selected != active:
        folder.mkdir(exist_ok=True)
        write_atomic(path, json.dumps(selected) + "\n")
    print("\n\n".join(lines))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    new = commands.add_parser("new", help="Создать задачу и показать роли")
    new.add_argument("--local-roles", action="store_true", help="Испытать локальные профили до коммита")
    commands.add_parser("list", help="Показать роли").add_argument("task", nargs="?")
    update = commands.add_parser("install-roles", help="Добавить выпуск ролей в ADE Core")
    update.add_argument("package", type=Path)
    commands.add_parser("install-expertise", help="Добавить выпуск экспертиз в ADE Core").add_argument("package", type=Path)
    for action, help_text in (("equip", "Назначить экспертизы"), ("brief", "Получить инструкции агента")):
        sub = commands.add_parser(action, help=help_text)
        sub.add_argument("task")
        sub.add_argument("role")
        if action == "equip":
            sub.add_argument("topics", nargs="+")
    commands.add_parser("extend", help="Добавить в каталог задачи только новые роли").add_argument("task")
    add = commands.add_parser("add", help="Подключить роли к задаче")
    add.add_argument("task")
    add.add_argument("names", nargs="+")
    args = parser.parse_args()
    repo = source()
    if args.command in ("install-roles", "install-expertise"):
        install_pack(args.package, args.command.removeprefix("install-"))
        return
    if args.command == "new":
        task, rev, roles = new_task(repo, args.local_roles)
    else:
        task = None
        if args.task:
            task, rev = open_task(args.task)
            if args.command in ("equip", "brief"):
                agent_brief(repo, task, rev, args.role, getattr(args, "topics", ()))
                return
            if args.command == "extend":
                extend_task(repo, task, rev)
                return
            if args.command == "add":
                add_roles(repo, task, rev, args.names)
                return
        else:
            rev = revision(repo)
        roles = catalog(repo, rev, role_sources(repo, rev, task))
    if standalone():
        print(f"ADE Core {CORE_VERSION} · Каталог {rev}")
    else:
        print(f"Версия ADE — {rev}")
    for name, description in roles.items():
        print(f"{name} — {description}")
    for name, (version, topic) in topic_catalog(repo, rev, task).items():
        eligible = sorted(topic["instructions"].keys() & roles.keys())
        if eligible:
            print(f"Экспертиза {name} ({version}) для {', '.join(eligible)} — {topic['description']}")


if __name__ == "__main__":
    try:
        main()
    except (ValueError, OSError) as error:
        sys.exit(f"Ошибка ADE. {error}")
