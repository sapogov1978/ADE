"""Сборка локальной команды из выбранных ролей и частей сценария."""

import json
import tomllib
from io import BytesIO
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

import teams

from . import editions, governance, practice, publications, verification

FIELDS = {
    *governance.FLAGS,
    "name",
    "description",
    "needs",
    "requires",
    "instructions",
    "card",
    "methods",
    "optional_methods",
    "optional_needs",
    "method_routes",
    "tools",
    "qualification_required",
    "service_required",
    "handoff",
    "expertise",
    "audit",
}


def commands(parser):
    cmd = parser.add_parser("compose", help="Собрать команду для одной цели")
    cmd.add_argument("name", nargs="?")
    cmd.add_argument("--list", action="store_true", help="Показать каталог. С --part сравнить методики компонента")
    cmd.add_argument("--facts", type=Path, help="Сверить условия методик с наблюдениями и цитатами из файлов")
    cmd.add_argument("--from", dest="folder", type=Path, help="Каталог компонентов")
    cmd.add_argument("--goal", help="Цель и порядок работы")
    cmd.add_argument("--entry", help="Ведущая роль")
    cmd.add_argument("--member", action="append", default=[])
    cmd.add_argument("--service", help="Роль кадровой службы")
    cmd.add_argument("--expertise", action="append", default=[], metavar="ROLE=NAME")
    cmd.add_argument("--part", action="append", default=[], help="Часть сценария")
    cmd.add_argument("--pick", action="append", default=[], metavar="PART.METHOD",
                     help="Подключить отдельную методику компонента с профилями работ")
    cmd.add_argument("--method", action="append", default=[], help="Локальный пакет из .jebiga/extensions")
    cmd.add_argument("--publication", action="append", default=[], help="Формат документа")
    cmd.add_argument("--version", default="1.0.0")
    cmd.add_argument("--archive", type=Path, help="Сохранить ZIP без установки")


def source(api, repo, rev, folder):
    """В режиме Git читаем только обычные файлы одной ревизии."""
    if folder is None and not api.standalone():
        paths = {}
        for entry in api.git(repo, "ls-tree", "-rz", rev, "components/").split("\0"):
            if not entry:
                continue
            info, path = entry.split("\t", 1)
            mode, kind, blob = info.split()
            if kind != "blob" or mode not in ("100644", "100755"):
                raise ValueError("Ожидался обычный файл — " + path)
            paths[path.removeprefix("components/")] = blob

        def read(name):
            if teams.relative(name) not in paths:
                raise ValueError("В каталоге нет файла " + name)
            return api.git(repo, "cat-file", "blob", paths[name])

        return paths.keys(), read
    root = teams.checked(folder if folder is not None else api.STATE / "components")
    if folder is not None and not root.is_dir():
        raise ValueError("Не найден каталог компонентов.")
    keys = [
        p.relative_to(root).as_posix()
        for pattern in ("*/component.toml", "publications/*.publication")
        for p in root.glob(pattern)
    ]
    return keys, lambda name: teams.read_file(root, name)


def describe(read, name):
    if not teams.NAME.fullmatch(name):
        raise ValueError("Проверьте имя компонента.")
    data = tomllib.loads(read(name + "/component.toml"))
    if data.keys() - FIELDS or teams.field(data, "name", teams.NAME) != name:
        raise ValueError("Проверьте описание компонента " + name)
    for key in ("description", "instructions"):
        teams.field(data, key)
    if "card" in data:
        teams.field(data, "card")
    for field, pattern in (("needs", teams.NAME), ("optional_needs", teams.NAME), ("requires", teams.ROLE)):
        teams.strings(data, field, pattern)
    for key in ("service_required", "qualification_required", *governance.FLAGS):
        if key in data and data[key] is not True:
            raise ValueError("Требование компонента должно иметь значение true — " + key)
    validate_optional_files(data)
    routes = data.get("method_routes", {})
    if not isinstance(routes, dict) or any(
            not teams.NAME.fullmatch(k) or not isinstance(dest, str) or not teams.NAME.fullmatch(dest)
            or dest == name or k in data.get("optional_methods", {}) for k, dest in routes.items()):
        raise ValueError("Проверьте адреса перенесённых методик.")
    return data


def validate_optional_files(data):
    """Проверить границы наборов до сборки архива и команды."""
    groups = data.get("optional_methods", {})
    if not isinstance(groups, dict):
        raise ValueError("Нужна таблица optional_methods.")
    seen = set(teams.strings(data, "methods"))
    for key in groups:
        if not teams.NAME.fullmatch(key):
            raise ValueError("Проверьте имя набора методики.")
        paths = teams.strings(groups, key)
        methods = [Path(name).name for name in paths if name.endswith(".methodology")]
        if methods != [key + ".methodology"]:
            raise ValueError("Нужна одна методика с именем " + key)
        for path in paths:
            if (path in seen or not teams.relative(path).startswith("methods/")
                    or not path.endswith((".methodology", ".toml"))):
                raise ValueError("Проверьте состав набора " + key)
            seen.add(path)


def read_observations(path):
    """Сверить наблюдения с материалами рядом с файлом. Не включать их в архив команды."""
    data = json.loads(teams.checked(path).read_text(encoding="utf-8"))
    if not isinstance(data, dict) or not data or not all(isinstance(v, dict) and "status" in v for v in data.values()):
        raise ValueError("Для --facts укажите наблюдения с полями status, source и quote.")
    tracks = {"selection": {"facts": data}}
    verification.facts(path.parent, tracks)
    verification.equations(tracks)
    return tracks


def method_options(part, read, state, tracks):
    """Показать условия выбора до сборки. Ответы контрольных заданий остаются в пакетах."""
    files = {
        path: read(part["name"] + "/" + path)
        for paths in part["optional_methods"].values()
        for path in paths if path.endswith(".methodology")
    }
    editions.apply(state, files)
    methods = {}
    for path, raw in sorted(files.items()):
        item = governance.method(raw, Path(path).name)
        if "practice" not in item:
            raise ValueError("Для выбранной методики нужна процедура practice.")
        methods[item["name"]] = item
    result = {}
    if tracks:
        assessment = governance.assess(methods, tracks)["selection"]
        methods = {key: methods[key] for key in assessment["options"]}
        result["method_gaps"] = assessment["gaps"]
    options = result["method_options"] = {}
    for item in methods.values():
        options[item["name"]] = {
            key: item[key] for key in ("title", "version", "when", "exclude", "output", "required")
        } | {key: item["practice"][key] for key in ("inputs", "limits")}
        if "source_focus" in item["practice"]:
            options[item["name"]]["source"] = item["source"]
            options[item["name"]]["source_focus"] = item["practice"]["source_focus"]
        if "evidence" in item:
            options[item["name"]]["evidence"] = item["evidence"]
    return result


def listing(keys, read, *, selected=(), state=None, tracks=None):
    parts, formats = {}, {}
    if selected:
        keys = [name + "/component.toml" for name in selected]
    for path in sorted(keys):
        file = Path(path)
        if len(file.parts) != 2:
            continue
        if file.name == "component.toml":
            part = describe(read, file.parent.name)
            parts[part["name"]] = {
                k: part[k]
                for k in ("description", "requires", "needs", "optional_needs", "method_routes", "service_required", "expertise", "audit")
                if k in part
            }
            if part.get("optional_methods"):
                parts[part["name"]]["optional_methods"] = sorted(part["optional_methods"])
                if selected:
                    parts[part["name"]].update(method_options(part, read, state, tracks))
        elif file.parent.name == "publications" and file.suffix == ".publication":
            spec = publications.template(read(path), file.name)
            formats[spec["name"]] = spec["title"]
    return {"parts": parts, "publications": formats}


def manifest(fields):
    """Скалярные поля и массивы строк в открытом формате команды."""
    rows = []
    for key, value in fields.items():
        if not teams.NAME.fullmatch(key):
            raise ValueError("Проверьте имя поля в компоненте.")
        if isinstance(value, dict):
            rows.append(f"\n[{key}]")
            rows.append(manifest(value))
        else:
            rows.append(key + " = " + json.dumps(value, ensure_ascii=False))
    return "\n".join(rows) + "\n"


def build(args, read, extensions=None):
    name = teams.field(vars(args), "name", teams.NAME)
    goal = teams.field(vars(args), "goal")
    entry = teams.field(vars(args), "entry", teams.ROLE)
    config = {
        "name": name,
        "description": goal,
        "version": args.version,
        "entry": entry,
        "members": args.member,
        "workflow": name,
    }
    flow = {"name": name, "description": goal, "requires": [], "methods": [], "tools": []}
    files, expertise, rules = {}, {}, {}
    instructions = [goal]
    cards = []
    added = []
    selections = {}
    for option in teams.strings(vars(args), "pick"):
        part, _, key = option.partition(".")
        if not teams.NAME.fullmatch(part) or not teams.NAME.fullmatch(key):
            raise ValueError("Укажите --pick КОМПОНЕНТ.МЕТОДИКА.")
        part = describe(read, part).get("method_routes", {}).get(key, part)
        picks = selections.setdefault(part, [])
        if key not in picks:
            picks.append(key)

    def assign(role, topic):
        if not teams.ROLE.fullmatch(role) or not teams.NAME.fullmatch(topic):
            raise ValueError("Укажите назначение в виде РОЛЬ=ЭКСПЕРТИЗА.")
        assigned = expertise.setdefault(role, [])
        if topic not in assigned:
            assigned.append(topic)

    def include(part, chain):
        if part in added:
            return
        if part in chain:
            raise ValueError("Цикл компонентов — " + " → ".join((*chain, part)))
        data = describe(read, part)
        needs = list(data.get("needs", []))
        if part in selections:
            needs.extend(data.get("optional_needs", []))
        for dep in needs:
            include(dep, (*chain, part))
        for role in data.get("requires", []):
            if role not in flow["requires"]:
                flow["requires"].append(role)
        if data.get("service_required") and not args.service:
            raise ValueError("Для компонента " + part + " укажите кадровую службу через --service.")
        if data.get("qualification_required"):
            config["qualification_required"] = True
        for key in governance.FLAGS:
            if data.get(key):
                config[key] = True
        for key in ("audit", "handoff"):
            if key in data:
                if key in rules or not isinstance(data[key], dict):
                    raise ValueError("Проверьте правило " + key)
                rules[key] = data[key]
        assignments = data.get("expertise", {})
        if not isinstance(assignments, dict) or any(not teams.ROLE.fullmatch(role) for role in assignments):
            raise ValueError("Проверьте раздел expertise.")
        for role in assignments:
            for topic in teams.strings(assignments, role, teams.NAME):
                assign(role, topic)
        groups = data.get("optional_methods", {})
        methods = teams.strings(data, "methods").copy()
        for option in selections.get(part, []):
            if option not in groups:
                raise ValueError("Нет методики " + part + "." + option)
            methods.extend(groups[option])
        for key, paths in (("methods", methods), ("tools", teams.strings(data, "tools"))):
            for path in paths:
                if not teams.relative(path).startswith(key + "/") or path in files:
                    raise ValueError("Проверьте путь компонента " + path)
                files[path] = read(part + "/" + path)
                if path.endswith(".methodology") and Path(path).stem in groups:
                    governance.method(files[path], Path(path).name)
                flow[key].append(path)
        instructions.append(data["instructions"].strip())
        if "card" in data:
            cards.append(data["card"].strip())
        added.append(part)

    for part in [*args.part, *selections]:
        include(part, ())
    for request in args.expertise:
        role, _, topic = request.partition("=")
        assign(role, topic)
    if expertise:
        config["expertise"] = expertise
    if args.service is not None:
        config["staffing"] = {"service": args.service, "employee_required": True}
    config.update(rules)
    for key in args.publication:
        if not teams.NAME.fullmatch(key):
            raise ValueError("Проверьте имя формата документа.")
        file = key + ".publication"
        path = "methods/publications/" + file
        if path in files:
            raise ValueError("Повтор формата " + key)
        files[path] = read("publications/" + file)
        flow["methods"].append(path)
    for path, raw in files.items():
        if path.endswith(".publication"):
            publications.template(raw, Path(path).name)
    requested = set(args.method)
    if requested and (not extensions or not all(teams.NAME.fullmatch(k) for k in requested)):
        raise ValueError("Проверьте имена локальных методик.")
    if extensions and (config.get("governance") or requested):
        for path in sorted(teams.checked(extensions).glob("*.methodology")):
            if not config.get("governance") and path.stem not in requested:
                continue
            key = "methods/local/" + path.name
            if key in files:
                raise ValueError("Повтор файла " + key)
            files[key] = teams.read_file(extensions, path.name)
            flow["methods"].append(key)
    packages = practice.catalog(files)
    for options in selections.values():
        if set(options) - packages.keys():
            raise ValueError("Для выбранной методики нужна процедура practice.")
    if missing := requested - packages.keys():
        raise ValueError("Нет пакета с процедурой — " + ", ".join(sorted(missing)))
    if config.get("governance") and not governance.catalog(files):
        raise ValueError("Нужны описания методологий.")
    if config.get("governance") and entry != governance.profiles(files, config)["MANAGE"]["role"]:
        raise ValueError("Для этого сценария назначьте ведущим менеджера проекта.")
    if cards:
        flow["template"] = "task.md"
        files["task.md"] = "# JEBIGA-NNN\n\n" + goal + "\n\n" + "\n\n".join(cards) + "\n"
    flow["instructions"] = "\n\n".join(instructions)
    files[name + ".team"] = manifest(config)
    files[name + ".workflow"] = manifest(flow)
    team = teams.load(name, files.__getitem__)
    for rule in ("profile", "catalog"):
        if "audit" in rules and rules["audit"][rule] not in team.files:
            raise ValueError("Нет материала для аудита — " + rule)
    return team, added


def run(api, repo, args):
    rev = api.revision(repo)
    keys, read = source(api, repo, rev, args.folder)
    tracks = read_observations(args.facts) if args.facts else None
    if args.list:
        if tracks and not args.part:
            raise ValueError("Для подбора по --facts укажите --part.")
        if any(
            (
                args.name,
                args.archive,
                args.entry,
                args.goal,
                args.method,
                args.pick,
                args.publication,
                args.member,
                args.service,
                args.expertise,
            )
        ):
            raise ValueError("С --list можно указать --part для сравнения методик и --from для выбора каталога.")
        selected = teams.strings(vars(args), "part", teams.NAME)
        return listing(keys, read, selected=selected, state=api.STATE, tracks=tracks)
    if tracks and (not args.pick or args.method):
        raise ValueError("Проверка --facts при сборке требует --pick и не поддерживает --method.")
    team, parts = build(args, read, api.STATE / "extensions")
    editions.apply(api.STATE, team.files)
    if tracks:
        packages = practice.catalog(team.files)
        picked = {option.split(".")[1] for option in args.pick}
        methods = {key: packages[key] for key in sorted(picked)}
        assessment = governance.assess(methods, tracks)["selection"]
        for key in methods:
            if key not in assessment["options"]:
                gap = assessment["gaps"].get(key, {"missing": methods[key]["when"], "excluded": []})
                reasons = ", ".join(gap["missing"] + gap["excluded"])
                raise ValueError(f"Условия применения не выполнены — {key}. Проверьте {reasons}.")
    if args.archive:
        api.validate_team(team, *api.current_catalog(repo, rev))
        buffer = BytesIO()
        with ZipFile(buffer, "w") as archive:
            for path, content in sorted(team.files.items()):
                archive.writestr(ZipInfo(path), content.encode("utf-8"), compress_type=ZIP_DEFLATED)
        with teams.checked(args.archive).open("xb") as out:
            out.write(buffer.getvalue())
    else:
        api.register_team(repo, rev, team)
    return {
        "name": args.name,
        "participants": team.participants,
        "service": args.service,
        "parts": parts,
        "publications": args.publication,
        "archive": str(args.archive) if args.archive else None,
    }
