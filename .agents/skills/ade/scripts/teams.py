"""Открытые описания команд и сценариев. Чтение файлов не запускает инструменты."""

from dataclasses import dataclass
from pathlib import Path
import re
import stat
import tomllib
from zipfile import BadZipFile, ZipFile


NAME = re.compile(r"[a-z][a-z0-9_]*")
ROLE = re.compile(r"ade_[a-z][a-z0-9_]*")
PERMISSIONS = ("recruitment", "training", "qualification_update")
MODES = ("fixed", "approval", "automatic")
VERSION = re.compile(r"(?:0|[1-9][0-9]*)\.(?:0|[1-9][0-9]*)\.(?:0|[1-9][0-9]*)")


def checked(path):
    if path.is_symlink():
        raise ValueError(f"Символьная ссылка вместо файла или каталога ADE — {path}")
    return path


def relative(name):
    if not isinstance(name, str) or not all(
        re.fullmatch(r"[A-Za-z0-9_][A-Za-z0-9_.-]*", part) for part in name.split("/")
    ):
        raise ValueError(f"Недопустимый путь в команде — {name}")
    return name


def read_file(root, name):
    path = checked(root)
    for part in relative(name).split("/"):
        path = checked(path / part)
    if not path.is_file():
        raise ValueError(f"Отсутствует файл команды — {path}")
    return path.read_text(encoding="utf-8")


def field(data, key, pattern=None):
    value = data.get(key)
    if not isinstance(value, str) or not value.strip() or (pattern and not pattern.fullmatch(value)):
        raise ValueError(f"Проверьте поле {key} в описании команды или сценария.")
    return value


def strings(data, key, pattern=None):
    values = data.get(key, [])
    if (not isinstance(values, list) or
            not all(isinstance(v, str) and (not pattern or pattern.fullmatch(v)) for v in values)
            or len(set(values)) != len(values)):
        raise ValueError(f"Проверьте список {key}.")
    return values


@dataclass
class Team:
    config: dict
    workflow: dict
    files: dict

    @property
    def participants(self):
        return [self.config["entry"], *self.config.get("members", [])]

    @property
    def required_roles(self):
        roles = self.participants
        if "staffing" in self.config:
            roles.append(self.config["staffing"]["service"])
        return roles

    def validate(self, roles, topics):
        missing = set(self.required_roles) - roles.keys()
        if missing:
            raise ValueError("Для команды нужны роли — " + ", ".join(sorted(missing)))
        for role, names in self.config.get("expertise", {}).items():
            for name in names:
                if name not in topics or role not in topics[name][1]["instructions"]:
                    raise ValueError(f"Для {role} нужна совместимая экспертиза {name}.")

    def save(self, folder):
        folder.mkdir()
        for name, text in self.files.items():
            path = folder / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(text, encoding="utf-8")


def load(name, read):
    if not NAME.fullmatch(name):
        raise ValueError(f"Недопустимое имя команды — {name}")
    files = {}

    def manifest(filename, expected, allowed):
        raw = read(filename)
        files[filename] = raw
        data = tomllib.loads(raw)
        if field(data, "name", NAME) != expected or data.keys() - allowed:
            raise ValueError(f"Проверьте имя и поля файла {filename}.")
        field(data, "description")
        return data

    config = manifest(name + ".team", name, {
        "name", "version", "description", "entry", "members", "workflow", "expertise", "staffing",
        "qualification_required"})
    if type(config.get("qualification_required", False)) is not bool:
        raise ValueError("Поле qualification_required принимает true или false.")
    field(config, "version", VERSION)
    entry = field(config, "entry", ROLE)
    members = strings(config, "members", ROLE)
    if entry in members:
        raise ValueError("Не повторяйте ведущую роль в members.")
    if "staffing" in config:
        policy = config["staffing"]
        if not isinstance(policy, dict) or policy.keys() - {"service", "max_members", *PERMISSIONS}:
            raise ValueError("Проверьте поля раздела staffing.")
        if field(policy, "service", ROLE) in {entry, *members}:
            raise ValueError("Укажите отдельную роль кадровой службы.")
        for key in PERMISSIONS:
            if policy.setdefault(key, "approval") not in MODES:
                raise ValueError(f"Проверьте режим {key}.")
        if "max_members" in policy:
            limit = policy["max_members"]
            if type(limit) is not int or limit < len(members) + 1:
                raise ValueError("Лимит max_members должен вмещать начальный состав.")
    assigned = config.get("expertise", {})
    if not isinstance(assigned, dict) or assigned.keys() - {entry, *members}:
        raise ValueError("Назначайте экспертизы только участникам команды.")
    for role in assigned:
        strings(assigned, role, NAME)
    flow = field(config, "workflow", NAME)
    workflow = manifest(flow + ".workflow", flow, {
        "name", "description", "requires", "instructions", "methods", "tools", "template"})
    field(workflow, "instructions")
    missing = set(strings(workflow, "requires", ROLE)) - {entry, *members}
    if missing:
        raise ValueError("В команде отсутствуют участники сценария — " + ", ".join(sorted(missing)))
    if "template" in workflow:
        template = relative(workflow["template"])
        if not template.endswith(".md"):
            raise ValueError("Для шаблона укажите файл Markdown.")
        files[template] = read(template)
    for key in ("methods", "tools"):
        for path in strings(workflow, key):
            if not relative(path).startswith(key + "/") or path in files:
                raise ValueError(f"Проверьте путь в {key} — {path}")
            files[path] = read(path)
    names = {key.lower() for key in files}
    if len(names) != len(files) or any(str(p) in names for key in names for p in Path(key).parents):
        raise ValueError("Пути файлов команды пересекаются.")
    return Team(config, workflow, files)


def from_folder(folder, name):
    return load(name, lambda path: read_file(folder, path))


def snapshot(task):
    folder = checked(task / "team")
    if not folder.exists():
        return None
    configs = list(folder.glob("*.team"))
    if len(configs) != 1:
        raise ValueError(f"Проверьте состав команды в {folder}.")
    return from_folder(folder, configs[0].stem)


def from_archive(path):
    files = {}
    try:
        with ZipFile(checked(path)) as archive:
            for item in archive.infolist():
                key = relative(item.filename)
                mode = stat.S_IFMT(item.external_attr >> 16)
                if mode not in (0, stat.S_IFREG) or key in files or item.flag_bits & 1:
                    raise ValueError(f"Недопустимый файл команды — {key}")
                files[key] = archive.read(item).decode("utf-8")
    except (BadZipFile, NotImplementedError) as error:
        raise ValueError("Проверьте архив команды.") from error
    manifests = [key for key in files if key.endswith(".team") and "/" not in key]
    if len(manifests) != 1:
        raise ValueError("В архиве должен быть один файл .team.")

    def read(key):
        if key not in files:
            raise ValueError(f"В архиве отсутствует файл {key}.")
        return files[key]

    team = load(Path(manifests[0]).stem, read)
    if files.keys() != team.files.keys():
        raise ValueError("Архив содержит файлы вне описания команды.")
    return team
