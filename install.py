"""Установка автономного ADE Core или комплекта со ссылкой на репозиторий."""

import argparse
from pathlib import Path
import shutil
import sys

SOURCE = Path(__file__).resolve().parent
SKILL = Path(".agents/skills/ade")
FILES = (
    "SKILL.md", "agents/openai.yaml", "scripts/ade.py", "scripts/interview.py",
    "assets/task.md", "references/coverage.json", "references/interview.md",
    "references/extensions.md", "assets/examples/ade_logistics.agent",
    "assets/examples/order_pickup.expertise",
)
ANALYST_FILE = "assets/ade_business_analyst.toml"


def payload(core):
    skill = SOURCE / SKILL
    files = {name: skill / name for name in FILES}
    if core:
        files[ANALYST_FILE] = skill / ANALYST_FILE
        if not files[ANALYST_FILE].exists():
            files[ANALYST_FILE] = SOURCE / "roles/product/ade_business_analyst.toml"
        for path in sorted((skill / "references/profiles").glob("*.json")):
            files[str(path.relative_to(skill))] = path
    for path in files.values():
        if path.is_symlink() or not path.is_file():
            raise ValueError(f"Проверьте исходный файл ADE — {path}")
    return files


def install(project, core=False):
    target = project / SKILL
    state = project / ".ade"
    if not project.is_dir():
        raise ValueError("Укажите существующий каталог проекта.")
    if project == SOURCE:
        print("Базовый комплект уже входит в репозиторий ADE.")
        return
    core = core or (SOURCE / SKILL / ANALYST_FILE).exists()
    files = payload(core)
    extensions = state / "extensions"
    for item in (target.parent.parent, target.parent, target, state, state / "source", state / "core", extensions):
        if item.is_symlink():
            raise ValueError(f"Установка через символьную ссылку запрещена — {item}")
    if extensions.exists() and not extensions.is_dir():
        raise ValueError(f"Ожидался каталог — {extensions}")
    if target.exists():
        if (target / ANALYST_FILE).exists() != core:
            raise ValueError("В проекте уже установлен другой вариант ADE. Его файлы сохранены.")
        for name, original in files.items():
            file = target / name
            if (any((target / p).is_symlink() for p in Path(name).parents)
                    or file.is_symlink() or not file.is_file()
                    or file.read_bytes() != original.read_bytes()):
                raise ValueError(f"Существующий навык отличается. Файлы сохранены — {target}")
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
        for name, original in files.items():
            (target / name).parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(original, target / name)
    print(f"Базовый комплект ADE — {target}")
    if core:
        print("ADE Core готов. Откройте проект в Codex и выберите ADE.")
    else:
        print(f"Источник ролей — {SOURCE}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("project", type=Path, help="Каталог целевого проекта")
    parser.add_argument("--core", action="store_true", help="Установить автономный ADE Core")
    try:
        args = parser.parse_args()
        install(args.project.resolve(), args.core)
    except (ValueError, OSError) as error:
        sys.exit(f"Ошибка ADE. {error}")
