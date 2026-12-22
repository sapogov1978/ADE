"""Локальная карточка задачи и выбор профилей из Git."""

import argparse
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import tomllib

SKILL = Path(__file__).resolve().parents[1]
PROJECT = SKILL.parents[2]
STATE = PROJECT / ".ade"
ROLE = re.compile(r"ade_[a-z][a-z0-9_]*")
TASK = re.compile(r"ADE-[0-9]{3,}")


def check_path(path):
    if path.is_symlink():
        raise ValueError(f"Символьная ссылка вместо файла или каталога ADE — {path}")
    return path


def source():
    check_path(STATE)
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
    return git(repo, "rev-parse", "--verify", "HEAD^{commit}").strip()


def describe(name, raw):
    data = tomllib.loads(raw)
    if data.get("name") != name:
        raise ValueError(f"Имя роли должно совпадать с именем файла — {name}")
    for key in ("description", "developer_instructions"):
        if not isinstance(data.get(key), str) or not data[key].strip():
            raise ValueError(f"Заполните поле {key} для {name}.")
    return data["description"]


def index(repo, rev):
    entries = git(repo, "ls-tree", "-rz", rev, "roles/").split("\0")
    roles = {}
    for entry in entries:
        if not entry.endswith(".toml"):
            continue
        metadata, path = entry.split("\t", 1)
        mode, kind, blob = metadata.split()
        if kind != "blob" or mode not in ("100644", "100755"):
            raise ValueError(f"Ожидался обычный файл — {path}")
        name = Path(path).stem
        if not ROLE.fullmatch(name) or name in roles:
            raise ValueError(f"Недопустимое или повторное имя роли — {path}")
        roles[name] = blob
    if not roles:
        raise ValueError("В версии каталога нет профилей.")
    return roles


def local_profiles(repo):
    """Снимок для испытания ролей до коммита. Не меняет индекс Git."""
    result = {}
    for path in check_path(repo / "roles").rglob("*.toml"):
        name = path.stem
        if not ROLE.fullmatch(name) or name in result:
            raise ValueError(f"Недопустимое или повторное имя роли — {path}")
        result[name] = check_path(path).read_text(encoding="utf-8")
    if not result:
        raise ValueError("В каталоге нет профилей.")
    return result


def role_sources(repo, rev, task):
    if rev == "local":
        snapshot = check_path(task / "local-catalog.json")
        return json.loads(snapshot.read_text(encoding="utf-8"))
    return index(repo, rev)


def read_profile(repo, rev, value):
    return value if rev == "local" else git(repo, "cat-file", "blob", value)


def catalog(repo, rev, entries):
    return {name: describe(name, read_profile(repo, rev, value)) for name, value in entries.items()}


def new_task(repo, local=False):
    rev = "local" if local else revision(repo)
    entries = local_profiles(repo) if local else index(repo, rev)
    roles = catalog(repo, rev, entries)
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
    (task / "revision").write_text(rev + "\n", encoding="utf-8")
    (task / "task.md").write_text(template.replace("ADE-NNN", task.name), encoding="utf-8")
    print((task / "task.md").relative_to(PROJECT))
    return rev, roles


def open_task(task_id):
    if not TASK.fullmatch(task_id):
        raise ValueError(f"Недопустимый номер задачи — {task_id}")
    task = check_path(check_path(STATE / "tasks") / task_id)
    rev = check_path(task / "revision").read_text(encoding="utf-8").strip()
    if rev != "local" and not re.fullmatch(r"[0-9a-f]{40}|[0-9a-f]{64}", rev):
        raise ValueError("Неверная версия каталога в карточке задачи.")
    check_path(task / "roles")
    check_path(task / "task.md")
    return task, rev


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


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    new = commands.add_parser("new", help="Создать задачу и показать роли")
    new.add_argument("--local-roles", action="store_true", help="Испытать локальные профили до коммита")
    commands.add_parser("list", help="Показать роли").add_argument("task", nargs="?")
    add = commands.add_parser("add", help="Подключить роли к задаче")
    add.add_argument("task")
    add.add_argument("names", nargs="+")
    args = parser.parse_args()
    repo = source()
    if args.command == "new":
        rev, roles = new_task(repo, args.local_roles)
    else:
        task = None
        if args.task:
            task, rev = open_task(args.task)
            if args.command == "add":
                add_roles(repo, task, rev, args.names)
                return
        else:
            rev = revision(repo)
        roles = catalog(repo, rev, role_sources(repo, rev, task))
    print(f"Версия ADE — {rev}")
    for name, description in roles.items():
        print(f"{name} — {description}")


if __name__ == "__main__":
    try:
        main()
    except (ValueError, OSError) as error:
        sys.exit(f"Ошибка ADE. {error}")
