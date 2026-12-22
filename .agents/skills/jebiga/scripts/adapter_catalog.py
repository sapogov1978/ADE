"""Адаптеры проекта. Установка и поиск не исполняют код из файла."""

import ast
from hashlib import sha256
import json
from pathlib import Path

from teams import NAME, VERSION, checked


TEMPLATE = Path(__file__).resolve().parents[1] / "assets/adapter.py.tmpl"


def commands(actions):
    init = actions.add_parser("init", help="Создать рабочий пример ИМЯ.py в текущем каталоге")
    init.add_argument("name")
    install = actions.add_parser("install", help="Добавить проверенный файл Python в каталог проекта")
    install.add_argument("file", type=Path)
    install.add_argument("--api-key", action="store_true", help="Разрешить передачу отдельного ключа при запуске")
    install.add_argument("--replace", action="store_true", help="Заменить установленную копию")
    actions.add_parser("uninstall", help="Убрать адаптер из каталога проекта").add_argument("name")


def path_for(root, name, reserved):
    if not isinstance(name, str) or not NAME.fullmatch(name):
        raise ValueError("Начните имя адаптера с буквы. Используйте строчные латинские буквы, цифры и знак _.")
    if name in reserved:
        raise ValueError("Имя адаптера занято в каталоге Core. Выберите другое имя.")
    return checked(checked(root / "extensions") / (name + ".adapter"))


def metadata(source):
    # Считываем только строковые константы верхнего уровня, без импорта модуля.
    try:
        tree = ast.parse(source)
        compile(tree, "<adapter>", "exec")
    except (SyntaxError, ValueError, OverflowError, RecursionError):
        raise ValueError("Проверьте синтаксис файла адаптера.") from None
    constants = {}
    for node in tree.body:
        if not isinstance(node, ast.Assign) or len(node.targets) != 1:
            continue
        target = node.targets[0]
        if not isinstance(target, ast.Name) or target.id not in ("ADAPTER", "VERSION"):
            continue
        if target.id in constants or not isinstance(node.value, ast.Constant) or not isinstance(node.value.value, str):
            raise ValueError("Укажите ADAPTER и VERSION по одному разу как строковые константы.")
        constants[target.id] = node.value.value
    if not NAME.fullmatch(constants.get("ADAPTER", "")) or not VERSION.fullmatch(constants.get("VERSION", "")):
        raise ValueError("Укажите имя адаптера в ADAPTER и версию X.Y.Z в VERSION.")
    return dict(adapter=constants["ADAPTER"], version=constants["VERSION"], sha256=sha256(source.encode()).hexdigest())


def manage(root, args, reserved, save):
    if args.action == "init":
        path_for(root, args.name, reserved)
        target = Path(args.name + ".py")
        template = checked(TEMPLATE).read_text(encoding="utf-8")
        try:
            with target.open("x", encoding="utf-8") as stream:
                stream.write(template.replace("__NAME__", args.name))
        except FileExistsError:
            raise ValueError(f"Файл {target} уже существует. Выберите другое имя.") from None
        return dict(file=str(target), adapter=args.name)
    if args.action == "uninstall":
        path = path_for(root, args.name, reserved)
        load(root, args.name, reserved)
        path.unlink()
        return dict(uninstalled=args.name)
    path = checked(args.file.expanduser())
    if path.suffix != ".py" or not path.is_file():
        raise ValueError("Укажите обычный файл Python с расширением .py.")
    source = path.read_text(encoding="utf-8")
    entry = dict(**metadata(source), api_key=args.api_key)
    target = path_for(root, entry["adapter"], reserved)
    if target.exists() and not args.replace:
        raise ValueError("Адаптер уже установлен. Для замены укажите --replace.")
    save(target, dict(**entry, source=source))
    return entry


def load(root, name, reserved):
    path = path_for(root, name, reserved)
    if not path.is_file():
        raise ValueError("Адаптер не установлен. Выполните runtime install или укажите путь к файлу Python.")
    record = json.loads(path.read_text(encoding="utf-8"))
    if (not isinstance(record, dict) or set(record) != {"adapter", "version", "api_key", "sha256", "source"}
            or record["adapter"] != name or type(record["api_key"]) is not bool
            or not isinstance(record["source"], str) or not isinstance(record["version"], str)
            or not VERSION.fullmatch(record["version"])
            or sha256(record["source"].encode()).hexdigest() != record["sha256"]):
        raise ValueError("Проверьте установленную копию адаптера.")
    return record


def entry(record):
    item = dict(origin="project", version=record["version"], sha256=record["sha256"], auth="adapter")
    if record["api_key"]:
        item.update(auth="api_key", env="JEBIGA_" + record["adapter"].upper() + "_API_KEY")
    return item


def discover(root, reserved):
    found, invalid = {}, []
    for path in sorted(checked(root / "extensions").glob("*.adapter")):
        try:
            found[path.stem] = entry(load(root, path.stem, reserved))
        except (OSError, ValueError):
            invalid.append(path.stem)
    return found, invalid
