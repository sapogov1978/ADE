"""Собрать JEBIGA Core и независимые выпуски ролей и экспертиз."""

import argparse
import ast
import json
from pathlib import Path
import sys
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
import install

sys.path.insert(0, str(ROOT / install.SKILL / "scripts"))
import jebiga
import connections
import teams


def archive(path, contents):
    with ZipFile(path, "w") as bundle:
        for filename, data in sorted(contents.items()):
            item = ZipInfo(filename)
            item.external_attr = 0o100644 << 16
            bundle.writestr(item, data, compress_type=ZIP_DEFLATED)
    print(path)


def build_core(output):
    name = f"jebiga-core-{jebiga.CORE_VERSION}"
    contents = {f"{name}/{install.SKILL.as_posix()}/{key}": source.read_bytes()
                for key, source in install.payload().items()}
    contents[f"{name}/install.py"] = (ROOT / "install.py").read_bytes()
    contents[f"{name}/README.md"] = (ROOT / "docs/core.md").read_bytes()
    contents[f"{name}/CORE"] = (jebiga.CORE_VERSION + "\n").encode()
    archive(output / (name + ".zip"), contents)


def build_module(output, name):
    metadata, files = install.module_payload(name)
    archive(output / f"jebiga-{metadata['name']}-{metadata['version']}.zip", files)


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
    path.write_bytes(source)
    print(path)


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
        for key in ("methods", "tools"):
            for item in teams.strings(part, key):
                if not item.startswith(key + "/") or item.endswith((".team", ".workflow")):
                    raise ValueError("Недопустимый файл компонента — " + item)
                contents[f"components/{name}/{item}"] = teams.read_file(path.parent, item).encode("utf-8")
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
    archive(target, contents)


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
    archive(path, {key: value.encode("utf-8") for key, value in team.files.items()})


def build_agent(output, name):
    roles = jebiga.local_profiles(ROOT)
    if name not in roles:
        raise ValueError(f"Не найдена роль {name}.")
    jebiga.describe(name, roles[name])
    path = output / (name + ".agent")
    path.write_text(roles[name], encoding="utf-8")
    print(path)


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
    path.write_text(raw, encoding="utf-8")
    print(f"{path} · профилей — {len(entries)}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--core", action="store_true", help="Собрать архив Core")
    parser.add_argument("--module", help="Собрать отдельный модуль правил")
    parser.add_argument("--adapter", action="append", default=[], help="Собрать адаптер исполнения")
    parser.add_argument("--components", metavar="X.Y.Z", help="Собрать каталог частей сценария и шаблонов")
    parser.add_argument("--team", action="append", default=[], help="Собрать команду и её сценарий")
    parser.add_argument("--agent", action="append", default=[], help="Сохранить роль как файл .agent")
    parser.add_argument("--roles", metavar="X.Y.Z", help="Собрать каталог указанной версии")
    parser.add_argument("--expertise", metavar="X.Y.Z", help="Собрать каталог экспертиз")
    parser.add_argument("--output", type=Path, default=ROOT / "dist")
    args = parser.parse_args()
    if not any((args.core, args.module, args.components, args.roles, args.expertise, args.team, args.agent, args.adapter)):
        parser.error("Укажите --core, --module, --components, --adapter, --roles, --expertise, --agent или --team.")
    try:
        args.output.mkdir(parents=True, exist_ok=True)
        for kind in jebiga.PACKS:
            if version := getattr(args, kind):
                build_catalog(args.output, version, kind)
        for name in args.agent:
            build_agent(args.output, name)
        for name in args.adapter:
            build_adapter(args.output, name)
        for name in args.team:
            build_team(args.output, name)
        if args.module:
            build_module(args.output, args.module)
        if args.components:
            build_components(args.output, args.components)
        if args.core:
            build_core(args.output)
    except (OSError, ValueError) as exc:
        sys.exit(f"Ошибка сборки JEBIGA. {exc}")
