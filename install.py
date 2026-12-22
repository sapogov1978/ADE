"""Установка базового комплекта ADE в локальный проект."""

import argparse
from pathlib import Path
import shutil
import sys

SOURCE = Path(__file__).resolve().parent
SKILL = Path(".agents/skills/ade")
FILES = (
    "SKILL.md", "agents/openai.yaml", "scripts/ade.py", "scripts/interview.py",
    "assets/task.md", "references/coverage.json", "references/interview.md",
)


def install(project):
    target = project / SKILL
    state = project / ".ade"
    if not project.is_dir():
        raise ValueError("Укажите существующий каталог проекта.")
    if project == SOURCE:
        print("Базовый комплект уже входит в репозиторий ADE.")
        return
    for item in (target.parent.parent, target.parent, target, state, state / "source"):
        if item.is_symlink():
            raise ValueError(f"Установка через символьную ссылку запрещена — {item}")
    if target.exists():
        for name in FILES:
            file = target / name
            if (file.parent.is_symlink() or file.is_symlink() or not file.is_file()
                    or file.read_bytes() != (SOURCE / SKILL / name).read_bytes()):
                raise ValueError(f"Существующий навык отличается. Файлы сохранены — {target}")
    if state.exists():
        link = state / "source"
        if not link.is_file() or link.read_text(encoding="utf-8").strip() != str(SOURCE):
            raise ValueError(f"Каталог уже занят — {state}")
    else:
        state.mkdir()
        (state / ".gitignore").write_text("*\n", encoding="utf-8")
        (state / "source").write_text(str(SOURCE) + "\n", encoding="utf-8")
    if not target.exists():
        target.mkdir(parents=True)
        for name in FILES:
            (target / name).parent.mkdir(exist_ok=True)
            shutil.copyfile(SOURCE / SKILL / name, target / name)
    print(f"Базовый комплект ADE — {target}")
    print(f"Источник ролей — {SOURCE}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("project", type=Path, help="Каталог целевого проекта")
    try:
        install(parser.parse_args().project.resolve())
    except (ValueError, OSError) as error:
        sys.exit(f"Ошибка ADE. {error}")
