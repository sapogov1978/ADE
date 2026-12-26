"""Собрать JEBIGA Core и независимые выпуски ролей и экспертиз."""

import argparse
import ast
import json
import sys
from contextlib import nullcontext, redirect_stdout
from io import BytesIO, StringIO
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZIP_DEFLATED, BadZipFile, ZipFile, ZipInfo

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
import install

sys.path.insert(0, str(ROOT / install.SKILL / "scripts"))
import connections
import jebiga

import teams


def archive(path, contents):
    buffer = BytesIO()
    with ZipFile(buffer, "w") as bundle:
        for filename, data in sorted(contents.items()):
            item = ZipInfo(filename)
            item.external_attr = 0o100644 << 16
            bundle.writestr(item, data, compress_type=ZIP_DEFLATED)
    return path, buffer.getvalue(), ""


def build_core(output):
    name = f"jebiga-core-{jebiga.CORE_VERSION}"
    contents = {f"{name}/{install.SKILL.as_posix()}/{key}": source.read_bytes()
                for key, source in install.payload().items()}
    contents[f"{name}/install.py"] = (ROOT / "install.py").read_bytes()
    contents[f"{name}/README.md"] = (ROOT / "docs/core.md").read_bytes()
    contents[f"{name}/LICENSE"] = (ROOT / "LICENSE").read_bytes()
    contents[f"{name}/CORE"] = (jebiga.CORE_VERSION + "\n").encode()
    return archive(output / (name + ".zip"), contents)


def build_chat(output):
    """Подготовить чистый проект для чата с Python. Не читать состояние рабочих проектов."""
    with TemporaryDirectory() as tmp:
        project = Path(tmp)
        with redirect_stdout(StringIO()):
            install.install(project, core=True, module="management", chat=True)
        contents = {p.relative_to(project).as_posix(): p.read_bytes()
                    for p in project.rglob("*") if p.is_file()}
        for kind, version in (("roles", "0.32.0"), ("expertise", "0.3.0")):
            _, data, _ = build_catalog(project, version, kind)
            contents[f".jebiga/{jebiga.PACKS[kind][1]}/{version}.json"] = data
        _, components, _ = build_components(project, "0.28.0")
        with ZipFile(BytesIO(components)) as bundle:
            for entry in bundle.namelist():
                contents[".jebiga/" + teams.relative(entry)] = bundle.read(entry)
    for name in ("prepare.toml", "verify.toml", "contract.json", "reconciliation.json",
                 "plan.template.json", "price.template.json", "market-open.json"):
        example = "examples/model-selection/" + name
        contents[example] = teams.checked(ROOT / example).read_bytes()
    for name in ("selection/brief.md", "selection/tube.json", "selection/path.json", "selection/study.json",
                 "rules.md", "model.md", "stack.md", "cases.json", "decision.toml", "check.py", "trials.py"):
        example = "examples/mobile_games/" + name
        contents[example] = teams.checked(ROOT / example).read_bytes()
    for name in ("README.md", "lab.py", "layout.c", "brief.md", "input.json", "export.json", "cavity.json"):
        example = "examples/handmade/" + name
        contents[example] = teams.checked(ROOT / example).read_bytes()
    contents["START.md"] = (ROOT / "docs/chat-start.md").read_bytes()
    contents["LICENSE"] = (ROOT / "LICENSE").read_bytes()
    return archive(output / f"jebiga-chat-{jebiga.CORE_VERSION}.zip",
                   {"JEBIGA/" + name: data for name, data in contents.items()})


def build_module(output, name):
    metadata, files = install.module_payload(name)
    return archive(output / f"jebiga-{metadata['name']}-{metadata['version']}.zip", files)


def build_adapter(output, name):
    if not jebiga.TOPIC.fullmatch(name):
        raise ValueError("Проверьте имя адаптера.")
    source = connections.source_file(ROOT / "adapters" / (name + ".py"))
    entry = connections.providers().get(name)
    if entry and not connections.matches(source, entry):
        raise ValueError("Сверьте адаптер с каталогом providers.json.")
    source = source.encode()
    versions = [node.value.value for node in ast.parse(source).body
                if isinstance(node, ast.Assign) and isinstance(node.value, ast.Constant)
                and any(isinstance(k, ast.Name) and k.id == "VERSION" for k in node.targets)]
    if len(versions) != 1:
        raise ValueError("Укажите одну версию адаптера в VERSION.")
    jebiga.version_key(versions[0])
    path = output / f"jebiga-adapter-{name}-{versions[0]}.py"
    if path.exists() and path.read_bytes() != source:
        raise ValueError("Увеличьте версию изменённого адаптера.")
    return path, source, ""


def build_components(output, version):
    """Собрать материалы по декларациям без состава команды и выбора по умолчанию."""
    jebiga.version_key(version)
    root = teams.checked(ROOT / "components")
    parts = sorted(root.glob("*/component.toml"))
    contents = {}
    for path in parts:
        name = path.parent.name
        part = jebiga.policy.compose.describe(lambda key: teams.read_file(root, key), name)
        contents[f"components/{name}/component.toml"] = path.read_bytes()
        optional = part.get("optional_methods", {})
        methods = teams.strings(part, "methods") + [file for group in optional.values() for file in group]
        for key, paths in (("methods", methods), ("tools", teams.strings(part, "tools"))):
            for item in paths:
                if not item.startswith(key + "/") or item.endswith((".team", ".workflow")):
                    raise ValueError("Недопустимый файл компонента — " + item)
                raw = teams.read_file(path.parent, item)
                if item.endswith(".methodology"):
                    jebiga.policy.governance.method(raw, Path(item).name)
                contents[f"components/{name}/{item}"] = raw.encode("utf-8")
    jebiga.policy.practice.catalog({path: raw.decode("utf-8") for path, raw in contents.items()
                                   if path.endswith((".methodology", ".expertise"))})
    for path in sorted(teams.checked(root / "publications").glob("*.publication")):
        raw = teams.read_file(path.parent, path.name)
        jebiga.policy.publications.template(raw, path.name)
        contents[f"components/publications/{path.name}"] = raw.encode("utf-8")
    if not contents:
        raise ValueError("Нет компонентов для сборки.")
    target = output / f"jebiga-components-{version}.zip"
    if target.exists():
        with ZipFile(target) as previous:
            if contents != {k: previous.read(k) for k in previous.namelist()}:
                raise ValueError("Каталог компонентов изменился. Увеличьте версию.")
    return archive(target, contents)


def build_team(output, name):
    if not jebiga.TOPIC.fullmatch(name):
        raise ValueError("Проверьте имя команды.")
    team = teams.from_folder(ROOT / "teams" / name, name)
    roles = jebiga.local_profiles(ROOT)
    topics = {key: ("local", jebiga.parse_expertise(key, raw))
              for key, raw in jebiga.local_profiles(ROOT, "expertise").items()}
    jebiga.validate_team(team, roles, topics)
    for role in team.required_roles:
        jebiga.describe(role, roles[role])
    path = output / f"jebiga-team-{name}-{team.config['version']}.zip"
    if path.exists() and teams.from_archive(path).files != team.files:
        raise ValueError("Пакет команды изменился. Увеличьте версию.")
    return archive(path, {key: value.encode("utf-8") for key, value in team.files.items()})


def build_agent(output, name):
    roles = jebiga.local_profiles(ROOT)
    if name not in roles:
        raise ValueError(f"Не найдена роль {name}.")
    jebiga.describe(name, roles[name])
    path = output / (name + ".agent")
    return path, roles[name].encode("utf-8"), ""


def build_catalog(output, version, kind):
    jebiga.version_key(version)
    entries = jebiga.local_profiles(ROOT, kind)
    if kind == "roles":
        for name, value in entries.items():
            jebiga.describe(name, value)
    else:
        roles = jebiga.local_profiles(ROOT)
        for name, value in entries.items():
            topic = jebiga.parse_expertise(name, value)
            unknown = topic["instructions"].keys() - roles.keys()
            if unknown:
                raise ValueError(f"В экспертизе {name} неизвестны роли {sorted(unknown)}.")
    if not entries:
        raise ValueError("Пустой каталог.")
    pack = {"format": jebiga.PACKS[kind][0], "version": version, kind: entries}
    path = output / f"jebiga-{kind}-{version}.json"
    raw = json.dumps(pack, sort_keys=True, ensure_ascii=False, indent=2) + "\n"
    if path.exists() and path.read_text(encoding="utf-8") != raw:
        raise ValueError("Пакет с такой версией уже существует. Увеличьте версию.")
    return path, raw.encode("utf-8"), f" · профилей — {len(entries)}"


def packages(args):
    for kind in jebiga.PACKS:
        if version := getattr(args, kind):
            yield build_catalog(args.output, version, kind)
    for name in args.agent:
        yield build_agent(args.output, name)
    for name in args.adapter:
        yield build_adapter(args.output, name)
    for name in args.team:
        yield build_team(args.output, name)
    if args.module:
        yield build_module(args.output, args.module)
    if args.components:
        yield build_components(args.output, args.components)
    if args.core:
        yield build_core(args.output)
    if args.chat:
        yield build_chat(args.output)


def older_versions(target):
    """Сравнить только выпуски того же компонента и формата."""
    prefix, separator, version = target.stem.rpartition("-")
    if not separator:  # У файла .agent нет номера версии.
        return
    current = jebiga.version_key(version)
    for other in target.parent.iterdir():
        name, _, number = other.stem.rpartition("-")
        if name != prefix or other.suffix != target.suffix or not teams.VERSION.fullmatch(number):
            continue
        if other.is_symlink() or not other.is_file():
            continue
        previous = jebiga.version_key(number)
        if previous > current:
            raise ValueError(f"В dist/ уже есть {other.name}. Для прежней версии укажите другой каталог через --output.")
        if previous < current:
            yield other


def build(args):
    output = teams.checked(args.output)
    output.mkdir(parents=True, exist_ok=True)
    local = output.resolve() == ROOT / "dist"
    lock = jebiga.assignment_lock(output, ".build.lock") if local else nullcontext()
    with lock, TemporaryDirectory(dir=output) as staging:
        files = {}
        obsolete = set()
        for target, data, note in packages(args):
            if target.parent != output or target.is_symlink() or (target.exists() and not target.is_file()):
                raise ValueError(f"Проверьте путь выпуска — {target}")
            if local:
                obsolete.update(older_versions(target))
            (Path(staging) / target.name).write_bytes(data)
            files[target] = note
        for target in files:
            (Path(staging) / target.name).replace(target)
        for old in obsolete:
            old.unlink()
        for target, note in files.items():
            print(f"{target}{note}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--core", action="store_true", help="Собрать архив Core")
    parser.add_argument("--chat", action="store_true", help="Собрать автономный проект для чата с Python")
    parser.add_argument("--module", help="Собрать отдельный модуль правил")
    parser.add_argument("--adapter", action="append", default=[], help="Собрать адаптер исполнения")
    parser.add_argument("--components", metavar="X.Y.Z", help="Собрать каталог частей сценария и шаблонов")
    parser.add_argument("--team", action="append", default=[], help="Собрать команду и её сценарий")
    parser.add_argument("--agent", action="append", default=[], help="Сохранить роль как файл .agent")
    parser.add_argument("--roles", metavar="X.Y.Z", help="Собрать каталог указанной версии")
    parser.add_argument("--expertise", metavar="X.Y.Z", help="Собрать каталог экспертиз")
    parser.add_argument("--output", type=Path, default=ROOT / "dist",
                        help="В dist/ хранится последняя версия каждого компонента. В другом каталоге сохраняются все версии.")
    args = parser.parse_args()
    if not any((args.core, args.chat, args.module, args.components, args.roles, args.expertise, args.team, args.agent, args.adapter)):
        parser.error("Укажите --core, --chat, --module, --components, --adapter, --roles, --expertise, --agent или --team.")
    try:
        build(args)
    except (OSError, ValueError, BadZipFile) as exc:
        sys.exit(f"Ошибка сборки JEBIGA. {exc}")
