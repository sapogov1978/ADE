"""Собрать автономный ADE Core и отдельный выпуск каталога ролей."""

import argparse
import json
from pathlib import Path
import sys
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
import install

sys.path.insert(0, str(ROOT / install.SKILL / "scripts"))
import ade


def build_core(output):
    name = f"ade-core-{ade.CORE_VERSION}"
    files = install.payload(core=True)
    ade.describe(ade.ANALYST, files[install.ANALYST_FILE].read_text(encoding="utf-8"))
    contents = {install.SKILL / key: source for key, source in files.items()}
    contents[Path("install.py")] = ROOT / "install.py"
    contents[Path("README.md")] = ROOT / "docs/core.md"
    path = output / (name + ".zip")
    with ZipFile(path, "w") as archive:
        for key, source in sorted(contents.items()):
            item = ZipInfo(f"{name}/{key.as_posix()}")
            item.external_attr = 0o100644 << 16
            archive.writestr(item, source.read_bytes(), compress_type=ZIP_DEFLATED)
    print(path)


def build_roles(output, version):
    ade.version_key(version)
    roles = ade.local_profiles(ROOT)
    roles.pop(ade.ANALYST, None)
    pack = dict(format=ade.PACK_FORMAT, version=version, roles=roles)
    path = output / f"ade-roles-{version}.json"
    raw = json.dumps(pack, sort_keys=True, ensure_ascii=False, indent=2) + "\n"
    if path.exists() and path.read_text(encoding="utf-8") != raw:
        raise ValueError("Пакет с такой версией уже существует. Увеличьте версию.")
    if not roles:
        raise ValueError("В каталоге нет дополнительных ролей.")
    for name, value in roles.items():
        ade.describe(name, value)
    path.write_text(raw, encoding="utf-8")
    print(f"{path} · {len(roles)} ролей")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--core", action="store_true", help="Собрать архив Core")
    parser.add_argument("--roles", metavar="X.Y.Z", help="Собрать каталог указанной версии")
    parser.add_argument("--output", type=Path, default=ROOT / "dist")
    args = parser.parse_args()
    if not args.core and not args.roles:
        parser.error("Укажите --core или --roles X.Y.Z.")
    try:
        args.output.mkdir(parents=True, exist_ok=True)
        if args.roles:
            build_roles(args.output, args.roles)
        if args.core:
            build_core(args.output)
    except (OSError, ValueError) as exc:
        sys.exit(f"Ошибка сборки ADE. {exc}")
