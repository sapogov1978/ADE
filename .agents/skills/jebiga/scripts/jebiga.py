"""Карточки задач, каталоги JEBIGA и расширения проекта."""

import argparse
from contextlib import contextmanager, redirect_stdout
from io import StringIO
from hashlib import sha256
import importlib.util
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import time
import tomllib

import runtime
import workspace
import teams
from language_prompt import first_prompt
from teams import ROLE, NAME as TOPIC, VERSION, checked as check_path

SKILL = Path(__file__).resolve().parents[1]
PROJECT = SKILL.parents[2]
STATE = PROJECT / ".jebiga"
TASK = re.compile(r"JEBIGA-[0-9]{3,}")
CORE_VERSION = "0.27.0"
PACKS = {"roles": ("jebiga-roles/1", "catalogs", ROLE),
         "expertise": ("jebiga-expertise/1", "expertise-catalogs", TOPIC)}
EXTENSIONS = {"roles": ".agent", "expertise": ".expertise"}


def source(read_only=False):
    check_path(STATE)
    marker = check_path(STATE / "required-policy")
    if marker.exists() and (not policy or marker.read_text(encoding="utf-8").strip() != policy.NAME):
        raise ValueError("Восстановите модуль правил проекта перед работой.")
    if standalone():
        if read_only:
            return PROJECT
        # В новой копии целевого проекта каталог .jebiga отсутствует в Git.
        if not STATE.exists():
            STATE.mkdir()
            (STATE / "extensions").mkdir()
            (STATE / ".gitignore").write_text("*\n", encoding="utf-8")
            (STATE / "core").write_text("standalone\n", encoding="utf-8")
        if not check_path(STATE / "core").is_file():
            raise ValueError("Каталог .jebiga уже занят. Проверьте установку Core.")
        if policy and not marker.exists():
            write_atomic(marker, policy.NAME + "\n")
        return PROJECT
    link = check_path(STATE / "source")
    if os.environ.get("JEBIGA_HOME"):
        return Path(os.environ["JEBIGA_HOME"]).expanduser().resolve()
    if link.is_file():
        return Path(link.read_text(encoding="utf-8").strip())
    if (PROJECT / "roles").is_dir() and (PROJECT / "install.py").is_file():
        return PROJECT
    raise ValueError("Укажите локальный каталог JEBIGA в JEBIGA_HOME или выполните install.py.")


def git(repo, *args):
    result = subprocess.run(
        ["git", "-C", str(repo), *args], capture_output=True, encoding="utf-8"
    )
    if result.returncode:
        raise ValueError(f"Не удалось прочитать каталог JEBIGA. {result.stderr.strip()}")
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
    return check_path(SKILL / "core").is_file()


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
    teams.strings(data, "develops", TOPIC)
    instructions = data.get("instructions")
    if (not TOPIC.fullmatch(name) or data.get("name") != name
            or not isinstance(data.get("description"), str) or not data["description"].strip()
            or not isinstance(instructions, dict) or not instructions):
        raise ValueError(f"Проверьте описание экспертизы {name}.")
    for role, text in instructions.items():
        if not ROLE.fullmatch(role) or not isinstance(text, str) or not text.strip():
            raise ValueError(f"Проверьте инструкции {name} для {role}.")
    return data


def project_extensions(task=None):
    """Для начатой задачи читаем только её снимок, в том числе до Core 0.3."""
    extra = {kind: {} for kind in EXTENSIONS}
    if task is not None:
        path = check_path(task / "extensions.json")
        if path.exists():
            extra = json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=unique_fields)
            if not isinstance(extra, dict) or extra.keys() != EXTENSIONS.keys():
                raise ValueError(f"Проверьте снимок расширений — {path}")
    else:
        folder = check_path(STATE / "extensions")
        if folder.exists() and not folder.is_dir():
            raise ValueError(f"Ожидался каталог — {folder}")
        for kind, suffix in EXTENSIONS.items():
            for path in sorted(folder.glob("*" + suffix)):
                if not check_path(path).is_file():
                    raise ValueError(f"Ожидался обычный файл — {path}")
                extra[kind][path.name.removesuffix(suffix)] = path.read_text(encoding="utf-8")
    for kind, suffix in EXTENSIONS.items():
        if not isinstance(extra[kind], dict):
            raise ValueError(f"Проверьте раздел {kind} в снимке расширений.")
        for name, raw in extra[kind].items():
            if not PACKS[kind][2].fullmatch(name) or not isinstance(raw, str):
                raise ValueError(f"Проверьте имя и содержимое файла {name}{suffix}.")
    return extra


def check_conflicts(kind, official, extra):
    overlap = official.keys() & extra[kind].keys()
    if overlap:
        files = ", ".join(name + EXTENSIONS[kind] for name in sorted(overlap))
        raise ValueError(f"Имена уже есть в каталоге JEBIGA. Переименуйте расширения — {files}")


def extension_catalog(kind, extra):
    result = {}
    for name, raw in extra[kind].items():
        version = "проект " + sha256(raw.encode("utf-8")).hexdigest()[:12]
        try:
            if kind == "roles":
                result[name] = f"{describe(name, raw)} ({version})"
            else:
                result[name] = (version, parse_expertise(name, raw))
        except ValueError as error:
            raise ValueError(f"Файл {name}{EXTENSIONS[kind]}. {error}") from error
    return result


def include_extensions(roles, topics, extra):
    check_conflicts("roles", roles, extra)
    check_conflicts("expertise", topics, extra)
    local_roles = extension_catalog("roles", extra)
    local_topics = extension_catalog("expertise", extra)
    for name, (_, topic) in local_topics.items():
        unknown = topic["instructions"].keys() - roles.keys() - local_roles.keys()
        if unknown:
            raise ValueError(f"В {name}.expertise неизвестны роли — {', '.join(sorted(unknown))}.")
    return roles | local_roles, topics | local_topics


def save_extensions(task, extra):
    write_atomic(task / "extensions.json", json.dumps(extra, ensure_ascii=False, indent=2) + "\n")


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
        if not pattern.fullmatch(name) or not isinstance(raw, str):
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
    check_conflicts(kind, pack[kind], project_extensions())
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
    return profiles


def local_profiles(repo, kind="roles"):
    """Снимок для испытания ролей до коммита. Не меняет индекс Git."""
    result = {}
    for path in check_path(repo / kind).rglob("*.toml"):
        name = path.stem
        if not PACKS[kind][2].fullmatch(name) or name in result:
            raise ValueError(f"Недопустимое или повторное имя профиля — {path}")
        result[name] = check_path(path).read_text(encoding="utf-8")
    return result


def role_sources(repo, rev, task):
    if rev == "core" or rev.startswith("roles-"):
        if not standalone():
            raise ValueError("Для этой задачи требуется JEBIGA Core.")
        roles = {}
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


def topic_catalog(repo, rev, task=None, *, versions=None):
    """Прочитать экспертизы из тех же источников, что и роли."""
    if rev == "local":
        path = check_path(task / "local-expertise.json")
        entries = json.loads(path.read_text(encoding="utf-8")) if path.exists() else {}
    elif rev == "core" or rev.startswith("roles-"):
        if task is not None:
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


def new_task(repo, local=False, selection=None):
    if local and standalone():
        raise ValueError("Испытания --local-roles доступны в режиме Git.")
    rev = "local" if local else revision(repo)
    entries = local_profiles(repo) if local else role_sources(repo, rev, None)
    roles = catalog(repo, rev, entries)
    version = latest_version("expertise") if standalone() else None
    if local:
        raw_topics = local_profiles(repo, "expertise")
        topics = {name: (rev, parse_expertise(name, raw)) for name, raw in raw_topics.items()}
    else:
        topics = topic_catalog(repo, rev, versions=version)
    extra = project_extensions()
    roles, topics = include_extensions(roles, topics, extra)
    choices, active = team_catalog(repo, rev)
    team = resolve_team(choices, active if selection is None else selection, roles, topics)
    if team and policy and hasattr(policy, "prepare_team"):
        policy.prepare_team(team)
    if team:
        topics.update(extension_catalog("expertise", team_methods(team)))
    if team and "template" in team.workflow:
        template = team.files[team.workflow["template"]]
    else:
        template = (SKILL / "assets/task.md").read_text(encoding="utf-8")
    tasks = check_path(STATE / "tasks")
    tasks.mkdir(parents=True, exist_ok=True)
    number = max((int(p.name.rsplit("-", 1)[1]) for p in tasks.iterdir() if TASK.fullmatch(p.name)), default=0)
    while True:
        number += 1
        task = tasks / f"JEBIGA-{number:03d}"
        try:
            task.mkdir()
            break
        except FileExistsError:
            continue
    (task / "roles").mkdir()
    if local:
        (task / "local-catalog.json").write_text(json.dumps(entries, ensure_ascii=False), encoding="utf-8")
        (task / "local-expertise.json").write_text(json.dumps(raw_topics, ensure_ascii=False), encoding="utf-8")
    if any(extra.values()):
        save_extensions(task, extra)
    if version:
        (task / "expertise-revision").write_text(version + "\n", encoding="utf-8")
    (task / "revision").write_text(rev + "\n", encoding="utf-8")
    (task / "task.md").write_text(template.replace("JEBIGA-NNN", task.name), encoding="utf-8")
    if team:
        team.save(task / "team")
        add_roles(repo, task, rev, team.participants, quiet=True)
        for role, names in team.config.get("expertise", {}).items():
            if names:
                assign(task, role, names)
    print((task / "task.md").relative_to(PROJECT))
    return task, rev, roles, topics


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


class InvalidLanguageCode(ValueError):
    """Неверный формат кода языка."""


def language_tag(value):
    """Принимать только код языка с необязательными письменностью и регионом."""
    match = re.fullmatch(r"([a-z]{2,3})(?:-([a-z]{4}))?(?:-([a-z]{2}|[0-9]{3}))?",
                         value, re.ASCII | re.IGNORECASE)
    if not match:
        raise InvalidLanguageCode("Укажите код языка, например ru, en, pt-BR или sr-Latn.")
    base, script, region = match.groups()
    return "-".join(filter(None, (base.lower(), script and script.title(), region and region.upper())))


def project_language():
    path = check_path(check_path(STATE) / "language")
    if not path.exists():
        return None
    return language_tag(path.read_text(encoding="utf-8").removesuffix("\n"))


def set_language(value):
    tag = language_tag(value)
    STATE.mkdir(exist_ok=True)
    with assignment_lock(STATE, "project.lock"):
        write_atomic(STATE / "language", tag + "\n")
    return tag


def show_language():
    tag = project_language()
    if tag:
        print(f"Язык заказчика — {tag}. Используйте его для всех вопросов, сообщений между участниками, "
              "проверок, согласований, документов и результатов. Сохраняйте код, команды, идентификаторы "
              "и точные цитаты в оригинале.")


def extend_task(repo, task, rev):
    roles = role_sources(repo, rev, task)
    topics = topic_catalog(repo, rev, task)
    saved = project_extensions(task)
    live = project_extensions()
    # Прежние инструкции имеют приоритет, даже если исходный файл удалён.
    extra = {kind: live[kind] | saved[kind] for kind in EXTENSIONS}
    additions = {kind: extra[kind].keys() - saved[kind].keys() for kind in EXTENSIONS}
    revisions = {}
    if rev == "core" or rev.startswith("roles-"):
        latest = revision(repo)
        version = latest_version("expertise")
        next_roles = role_sources(repo, latest, None)
        next_topics = topic_catalog(repo, latest, versions=version)
        if new_roles := next_roles.keys() - roles.keys():
            additions["roles"].update(new_roles)
            revisions[task / "revision"] = latest if rev == "core" else rev + "+" + latest.removeprefix("roles-")
        if new_topics := next_topics.keys() - topics.keys():
            additions["expertise"].update(new_topics)
            path = check_path(task / "expertise-revision")
            old = path.read_text(encoding="utf-8").strip() if path.exists() else ""
            revisions[path] = (old + "+" if old else "") + version
        roles = next_roles | roles
        topics = next_topics | topics
    # Проверяем весь состав до записи версий и снимка задачи.
    combined = include_extensions(roles, topics, extra)
    team = teams.snapshot(task)
    if team:
        validate_team(team, *combined)
    for path, value in revisions.items():
        write_atomic(path, value + "\n")
    if extra != saved:
        save_extensions(task, extra)
    if additions["expertise"]:
        print("Доступны дополнительные экспертизы — " + ", ".join(sorted(additions["expertise"])))
    if additions["roles"]:
        print("Доступны дополнительные роли — " + ", ".join(sorted(additions["roles"])))
    if not any(additions.values()):
        print("Новых ролей и экспертиз для этой задачи нет.")


def profiles(repo, task, rev, names):
    roles = role_sources(repo, rev, task)
    extra = project_extensions(task)
    check_conflicts("roles", roles, extra)
    local = extra["roles"]
    pending = {}
    for name in names:
        if not ROLE.fullmatch(name) or (name not in roles and name not in local):
            raise ValueError(f"В этой версии каталога нет роли {name}.")
        raw = local[name] if name in local else read_profile(repo, rev, roles[name])
        describe(name, raw)
        pending[name] = raw
    return pending


def add_roles(repo, task, rev, names, quiet=False):
    pending = {}
    for name, raw in profiles(repo, task, rev, names).items():
        path = check_path(task / "roles" / f"{name}.toml")
        if path.exists() and path.read_text(encoding="utf-8") != raw:
            raise ValueError(f"Локальный профиль изменён. Сохранён исходный файл {path}.")
        pending[path] = raw
    for path, raw in pending.items():
        if not path.exists():
            with path.open("x", encoding="utf-8") as output:
                output.write(raw)
        if not quiet:
            print(path.relative_to(PROJECT))


def assign(task, role, names):
    folder = check_path(task / "expertise")
    folder.mkdir(exist_ok=True)
    write_atomic(folder / f"{role}.json", json.dumps(names) + "\n")


def active_methods(task, role, roster):
    if roster:
        return roster.members.get(role, {}).copy()
    path = check_path(check_path(task / "expertise") / f"{role}.json")
    names = json.loads(path.read_text(encoding="utf-8")) if path.exists() else []
    if not isinstance(names, list) or not all(isinstance(n, str) for n in names):
        raise ValueError(f"Проверьте назначения в {path}.")
    return dict.fromkeys(names)


@contextmanager
def assignment_lock(task, name="assignment.lock", *, timeout=0):
    lock = check_path(task / name)
    until = time.monotonic() + timeout
    while True:
        try:
            lock.mkdir()
            break
        except FileExistsError as error:
            if time.monotonic() >= until:
                raise ValueError(f"Идёт запись в {name}. Повторите команду позже.") from error
            time.sleep(0.01)
    try:
        yield
    finally:
        lock.rmdir()


def participants(task):
    team = teams.snapshot(task)
    roster = policy.roster(task, team) if policy else None
    if roster:
        return set(roster.members) | set(policy.services(team)) | set(getattr(roster, "addresses", ()))
    return {p.stem for p in check_path(task / "roles").glob("*.toml")
            if ROLE.fullmatch(p.stem) and check_path(p).is_file()}


def agent_brief(repo, task, rev, role, names=(), *, trial=None, subject=None):
    """Собрать инструкции для одного агента. Базовый профиль остаётся неизменным."""
    if not role or not ROLE.fullmatch(role):
        raise ValueError("Недопустимое имя роли.")
    team = teams.snapshot(task)
    roster = policy.roster(task, team) if policy else None
    if roster:
        roster.require_member(role, names)
    profile = check_path(task / "roles" / f"{role}.toml")
    if not profile.is_file():
        raise ValueError(f"Сначала подключите роль {role} через add.")
    base = profile.read_text(encoding="utf-8")
    describe(role, base)
    methods = (roster.methods(role, subject).copy() if roster and subject else active_methods(task, role, roster))
    if trial:
        methods[trial["expertise"]] = trial["candidate"]
    active = list(methods)
    selected = list(dict.fromkeys([*active, *names]))
    if selected:
        topics = topic_catalog(repo, rev, task)
        extra = project_extensions(task)
        check_conflicts("expertise", topics, extra)
        topics.update(extension_catalog("expertise", extra))
        if team:
            bundled = team_methods(team)
            check_conflicts("expertise", topics, bundled)
            topics.update(extension_catalog("expertise", bundled))
    lines = [tomllib.loads(base)["developer_instructions"].strip()]
    for name in selected:
        item = methods.get(name) or method_for(topics, role, name)
        lines.append(f"Экспертиза {name} ({item['version']})\n" + item["instructions"])
    if not roster and names and selected != active:
        assign(task, role, selected)
    if names and policy and policy.requires_work(task, team):
        print("Назначения проверены. Получите инструкции по правилам модуля.")
    else:
        print("\n\n".join(lines))


def team_catalog(repo, rev):
    """Получить источники команд без чтения инструкций и запуска инструментов."""
    choices = {}
    default = ""

    def register(name, reader):
        if not TOPIC.fullmatch(name) or name in choices:
            raise ValueError(f"Недопустимое или повторное имя команды — {name}")
        choices[name] = reader

    def local(folder):
        for path in sorted(check_path(folder).glob("*/*.team")):
            if path.parent.name != path.stem:
                raise ValueError(f"Имя каталога команды расходится с именем файла — {path}")
            register(path.stem, lambda p=path: teams.from_folder(p.parent, p.stem))

    if rev == "local":
        folder = check_path(repo / "teams")
        local(folder)
        if check_path(folder / "default").is_file():
            default = teams.read_file(folder, "default").strip()
    elif not standalone():
        entries = git(repo, "ls-tree", "-rz", rev, "teams/").split("\0")
        blobs = {}
        for entry in filter(None, entries):
            metadata, path = entry.split("\t", 1)
            mode, kind, blob = metadata.split()
            if kind != "blob" or mode not in ("100644", "100755"):
                raise ValueError(f"Ожидался обычный файл — {path}")
            blobs[path] = blob

        def read(path):
            if path not in blobs:
                raise ValueError(f"Нет файла в версии команды — {path}")
            return git(repo, "cat-file", "blob", blobs[path])

        if "teams/default" in blobs:
            default = read("teams/default").strip()
        for path in map(Path, blobs):
            if path.suffix == ".team" and len(path.parts) == 3:
                if path.stem != path.parent.name:
                    raise ValueError(f"Проверьте имя команды — {path}")
                register(path.stem, lambda p=path: teams.load(
                    p.stem, lambda key: read((p.parent / key).as_posix())))

    local(STATE / "teams")
    folder = check_path(STATE / "extensions")
    for path in sorted(folder.glob("*.team")):
        register(path.stem, lambda p=path: teams.from_folder(p.parent, p.stem))
    active = check_path(STATE / "active-team")
    if active.is_file():
        default = active.read_text(encoding="utf-8").strip()
    return choices, default


def team_methods(team):
    extra = {"roles": {}, "expertise": {}}
    for path in team.workflow.get("methods", []):
        if path.endswith(".expertise"):
            name = Path(path).stem
            if name in extra["expertise"]:
                raise ValueError(f"Повтор экспертизы в сценарии — {name}.")
            extra["expertise"][name] = team.files[path]
    return extra


def validate_team(team, roles, topics):
    team.validate(*include_extensions(roles, topics, team_methods(team)))


def resolve_team(choices, name, roles, topics):
    if not name:
        return None
    if name not in choices:
        raise ValueError(f"Нет команды {name}. Выберите доступную команду или выполните use --none.")
    team = choices[name]()
    validate_team(team, roles, topics)
    return team


def current_catalog(repo, rev, task=None):
    roles = catalog(repo, rev, role_sources(repo, rev, task))
    version = latest_version("expertise") if standalone() and task is None else None
    topics = topic_catalog(repo, rev, task, versions=version)
    roles, topics = include_extensions(roles, topics, project_extensions(task))
    team = teams.snapshot(task) if task else None
    if team:
        return include_extensions(roles, topics, team_methods(team))
    return roles, topics


def install_team(repo, archive):
    team = teams.from_archive(archive)
    installed = register_team(repo, revision(repo), team)
    name = team.config["name"]
    if installed:
        print(f"Установлена команда {name}. Для выбора выполните use {name}.")
    else:
        print(f"Команда {name} уже доступна.")


def register_team(repo, rev, team):
    name = team.config["name"]
    validate_team(team, *current_catalog(repo, rev))
    choices, _ = team_catalog(repo, rev)
    if name in choices:
        if choices[name]().files == team.files:
            return False
        raise ValueError(f"Имя команды занято — {name}. Существующие файлы сохранены.")
    folder = check_path(STATE / "teams")
    folder.mkdir(exist_ok=True)
    dest = check_path(folder / name)
    if dest.exists():
        raise ValueError(f"Каталог занят — {dest}")
    with tempfile.TemporaryDirectory(dir=folder) as tmp:
        staged = Path(tmp) / "data"
        team.save(staged)
        staged.rename(dest)
    return True


def method_for(topics, role, name):
    if name not in topics or role not in topics[name][1]["instructions"]:
        raise ValueError(f"Нет совместимой экспертизы {name} для {role}.")
    version, topic = topics[name]
    method = {"version": version, "instructions": topic["instructions"][role].strip()}
    if topic.get("develops"):
        method["develops"] = topic["develops"]
    return method


def legacy_context(task_id):
    """Показать пути прежней задачи без запуска её сценария и доступа на запись."""
    task = check_path(check_path(check_path(PROJECT / ".ade") / "tasks") / task_id)
    if not check_path(task / "revision").is_file() or not check_path(task / "task.md").is_file():
        raise ValueError("Не найдена карточка прежней задачи.")
    print("Архив ADE. Для продолжения используйте прежнюю установку.")
    print(f"Карточка — {(task / 'task.md').relative_to(PROJECT)}")
    if check_path(task / "result.md").is_file():
        print(f"Результат — {(task / 'result.md').relative_to(PROJECT)}")


def show_context(repo, task, rev):
    show_language()
    team = teams.snapshot(task)
    if policy:
        print(f"Модуль правил — {policy.NAME}. Прочитайте {policy.GUIDE}.")
    print(f"Карточка — {(task / 'task.md').relative_to(PROJECT)}")
    if check_path(task / "result.md").is_file():
        print(f"Результат — {(task / 'result.md').relative_to(PROJECT)}")
    if policy:
        policy.context(repo, task, rev, team)
    workspace.summary(STATE, task.name)
    if not team:
        print("Команда не назначена.")
        return
    cfg = team.config
    print(f"Команда {cfg['name']} {cfg['version']} · Сценарий {cfg['workflow']}")
    print("Основной чат — " + cfg["entry"])
    agent_brief(repo, task, rev, cfg["entry"])
    for key in ("methods", "tools"):
        for path in team.workflow.get(key, []):
            print((task / "team" / path).relative_to(PROJECT))
    print(team.workflow["instructions"].strip())


def record_result(task, text):
    if not text:
        raise ValueError("Передайте результат через стандартный ввод.")
    path = check_path(task / "result.md")
    with path.open("x", encoding="utf-8") as output:
        output.write(text + "\n")
    print(path.relative_to(PROJECT))


def execute(repo, args, context=None, expected=None):
    task, rev = open_task(args.task)
    context = sys.stdin.read().strip() if context is None else context.strip()
    if not context:
        raise ValueError("Передайте задание и разрешённый контекст через стандартный ввод.")
    instructions = StringIO()
    with assignment_lock(STATE, "project.lock"), assignment_lock(task), redirect_stdout(instructions):
        if check_path(task / "result.md").exists():
            raise ValueError("Задача уже завершена.")
        if policy and hasattr(policy, "resolve_run") and (not args.role or not args.runtime):
            policy.resolve_run(repo, task, rev, args)
        if not args.role or not args.runtime:
            raise ValueError("Укажите роль и --runtime или задание с назначенным исполнителем.")
        config, source_code = runtime.read_profile(STATE, args.runtime)
        runtime.require_available(STATE, config)
        if policy and hasattr(policy, "prepare_run"):
            args.input_context = context
            binding = policy.prepare_run(repo, task, rev, args, config)
        else:
            if policy:
                args.work = getattr(args, "work", None)
                if policy.requires_work(task, teams.snapshot(task)):
                    raise ValueError("Для этой проверки модуль должен поддерживать запуск через адаптер.")
                policy.before_brief(repo, task, rev, args)
            agent_brief(repo, task, rev, args.role)
            binding = {}
        if (not isinstance(binding, dict) or binding.get("purpose", "work") not in ("trial", "work")
                or not instructions.getvalue().strip()):
            raise ValueError("Модуль не подготовил инструкции и назначение для запуска.")
        if expected and any(binding.get(k) != v for k, v in expected.items()):
            raise ValueError("Назначение изменилось до запуска. Проверьте разрешение.")
        show_language()
        # Не допускаем замены среды, участника или резерва во время проверки.
        runtime.verify(STATE, config, source_code)
    # Во время ответа модели другие участники могут работать с проектом.
    return runtime.dispatch(task, args.role, config, source_code, instructions.getvalue().strip(), context, binding)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    language = commands.add_parser("language", help="Показать или задать язык заказчика для всего проекта")
    selection = language.add_mutually_exclusive_group()
    selection.add_argument("tag", nargs="?", help="Код языка, например ru, en или sr-Latn")
    selection.add_argument("--prompt", action="store_true", help="Добавить первый вопрос, если язык ещё не выбран")
    new = commands.add_parser("new", help="Создать задачу по выбранному сценарию")
    new.add_argument("--local-roles", action="store_true", help="Испытать файлы репозитория до коммита")
    choice = new.add_mutually_exclusive_group()
    choice.add_argument("--team", help="Выбрать команду для этой задачи")
    choice.add_argument("--no-team", dest="team", action="store_const", const="")
    use = commands.add_parser("use", help="Выбрать команду для следующих задач")
    use.add_argument("name", nargs="?")
    use.add_argument("--none", action="store_true", help="Отключить выбор команды")
    commands.add_parser("list", help="Показать каталог и команды").add_argument("task", nargs="?")
    for kind in ("roles", "expertise", "team"):
        commands.add_parser("install-" + kind, help="Установить пакет " + kind).add_argument("package", type=Path)
    for action, help_text in (("equip", "Назначить экспертизы"), ("brief", "Получить инструкции агента"),
                              ("context", "Получить сценарий и инструкции для основного чата"),
                              ("result", "Сохранить итог задачи из стандартного ввода"),
                              ("extend", "Добавить в задачу новые роли и экспертизы"),
                              ("add", "Подключить роли к задаче")):
        sub = commands.add_parser(action, help=help_text)
        sub.add_argument("task")
        if action == "brief" and policy and hasattr(policy, "resolve_run"):
            sub.add_argument("role", nargs="?")
        elif action in ("equip", "brief"):
            sub.add_argument("role")
        if action in ("add", "equip"):
            sub.add_argument("names", nargs="+")
        if action == "brief":
            brief = sub
        if action == "result" and policy and hasattr(policy, "result_options"):
            policy.result_options(sub)
    workspace.commands(commands)
    runner = runtime.commands(commands, resolve=hasattr(policy, "resolve_run"))
    extra = policy.commands(commands, brief) if policy else set()
    if policy and hasattr(policy, "run_options"):
        policy.run_options(runner)
    args = parser.parse_args()
    if args.command == "context" and re.fullmatch(r"ADE-[0-9]{3,}", args.task):
        return legacy_context(args.task)
    if args.command == "runtime" and args.action == "discover":
        info = runtime.discover(STATE, source(read_only=True), args)
        return print(json.dumps(info, ensure_ascii=False, indent=2))
    if args.command == "language":
        source(read_only=args.tag is None)
        tag = project_language() if args.tag is None else set_language(args.tag)
        info = {"language": tag}
        if args.prompt:
            info["prompt"] = None if tag else first_prompt()[0]
        return print(json.dumps(info, ensure_ascii=False))
    repo = source()
    if (args.command in ("run", "brief", "qualify")
            or args.command == "staff" and args.action in ("match", "benchmark")
            or args.command == "runtime" and args.action in ("check", "list")):
        runtime.resources.auto(STATE, repo, assignment_lock)
    if args.command == "runtime":
        STATE.mkdir(exist_ok=True)
        with assignment_lock(STATE, "project.lock"):
            info = runtime.manage(STATE, repo, args)
        if args.action == "knowledge" and not args.public_only:
            if policy and hasattr(policy, "model_experience"):
                info["organization"] = policy.model_experience(repo, args)
            else:
                info["organization"] = {"available": False}
        return print(json.dumps(info, ensure_ascii=False, indent=2))
    if args.command == "run":
        return print(json.dumps(execute(repo, args), ensure_ascii=False, indent=2))
    if args.command in extra:
        return policy.run(repo, args)
    if args.command in workspace.COMMANDS:
        return workspace.run(STATE, args, open_task, participants, assignment_lock)
    if args.command == "install-team":
        return install_team(repo, args.package)
    if args.command in ("install-roles", "install-expertise"):
        return install_pack(args.package, args.command.removeprefix("install-"))
    if args.command == "use":
        if bool(args.name) == args.none:
            parser.error("Укажите имя команды или --none.")
        if args.name:
            rev = revision(repo)
            choices, _ = team_catalog(repo, rev)
            resolve_team(choices, args.name, *current_catalog(repo, rev))
        STATE.mkdir(exist_ok=True)
        write_atomic(STATE / "active-team", (args.name or "") + "\n")
        print("Выбор команды — " + (args.name or "отключён"))
        return

    task = None
    if args.command == "new":
        if not project_language() and sys.stdin.isatty() and sys.stdout.isatty():
            question, hint = first_prompt()
            hint += " (en, fr, sr-Latn, ...)"
            try:
                set_language(input(f"{question} {hint} ").strip())
            except (EOFError, KeyboardInterrupt):
                sys.exit(1)
            except InvalidLanguageCode:
                sys.exit(hint)
        task, rev, roles, topics = new_task(repo, args.local_roles, args.team)
    else:
        if args.task:
            task, rev = open_task(args.task)
            if args.command == "context":
                return show_context(repo, task, rev)
            if args.command != "list":
                if args.command == "result":
                    result_text = sys.stdin.read().strip()
                with assignment_lock(STATE, "project.lock"), assignment_lock(task):
                    if args.command in ("brief", "equip"):
                        show_language()
                    if args.command == "brief":
                        if policy:
                            policy.before_brief(repo, task, rev, args)
                        agent_brief(repo, task, rev, args.role, subject=getattr(args, "subject", None))
                        workspace.delivery(STATE, task.name, args.role)
                        if getattr(args, "recipient", None):
                            workspace.delivery(STATE, task.name, args.recipient)
                        return
                    if args.command == "equip":
                        return agent_brief(repo, task, rev, args.role, args.names)
                    if args.command == "extend":
                        return extend_task(repo, task, rev)
                    if args.command == "add":
                        team = teams.snapshot(task)
                        if policy and (roster := policy.roster(task, team)):
                            for role in args.names:
                                roster.require_member(role)
                        return add_roles(repo, task, rev, args.names)
                    if args.command == "result":
                        if policy:
                            policy.before_result(repo, task, rev)
                            if hasattr(policy, "review_result") and not policy.review_result(task, result_text, args):
                                return
                        return record_result(task, result_text)
        else:
            rev = revision(repo)
        roles, topics = current_catalog(repo, rev, task)
    print(f"JEBIGA Core {CORE_VERSION} · Каталог {rev}")
    if policy:
        print(f"Модуль правил — {policy.NAME}. Прочитайте {policy.GUIDE}.")
    if task:
        team = teams.snapshot(task)
        print("Команда задачи — " + (team.config["name"] if team else "не назначена"))
    else:
        choices, active = team_catalog(repo, rev)
        print("Доступные команды — " + (", ".join(sorted(choices)) or "нет"))
        print("Выбор команды — " + (active or "отключён"))
    if not roles and not topics:
        print("Каталог пуст.")
    for name, description in roles.items():
        print(f"{name} — {description}")
    for name, (version, topic) in topics.items():
        eligible = sorted(topic["instructions"].keys() & roles.keys())
        if eligible:
            print(f"Экспертиза {name} ({version}) для {', '.join(eligible)} — {topic['description']}")


def load_policy():
    folder = check_path(SKILL / "scripts" / "policy")
    if not folder.exists():
        return None
    manifest = check_path(folder / "module.json")
    if not manifest.is_file():
        raise ValueError("Неполная установка модуля правил.")
    data = json.loads(manifest.read_text(encoding="utf-8"))
    if not isinstance(data, dict) or data.get("api") != 1 or not isinstance(data.get("files"), list):
        raise ValueError("Проверьте описание модуля правил.")
    for name in data["files"]:
        if not check_path(SKILL / teams.relative(name)).is_file():
            raise ValueError(f"Восстановите файл модуля — {name}.")
    spec = importlib.util.spec_from_file_location("jebiga_policy", check_path(folder / "__init__.py"))
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    if (getattr(module, "API", None) != 1 or getattr(module, "NAME", None) != data.get("name")
            or not isinstance(getattr(module, "TEAM_FIELDS", None), set)
            or not isinstance(getattr(module, "GUIDE", None), str)
            or not all(callable(getattr(module, key, None)) for key in (
                "connect", "commands", "run", "validate_team", "services", "roster",
                "requires_work", "before_brief", "before_result", "context"))):
        raise ValueError("Несовместимый модуль правил.")
    module.connect(sys.modules[__name__])
    return module


try:
    policy = teams.policy = load_policy()
except (ImportError, OSError, ValueError) as error:
    sys.exit(f"Ошибка JEBIGA. {error}")


if __name__ == "__main__":
    try:
        main()
    except (ValueError, OSError) as error:
        sys.exit(f"Ошибка JEBIGA. {error}")
