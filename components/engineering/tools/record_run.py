"""Сохранить протокол одной явно указанной локальной проверки из каталога задачи."""

import argparse
from hashlib import file_digest
import json
from pathlib import Path
import re
import subprocess


def checksum(name):
    path = Path()
    for part in name.split("/"):
        path /= part
        if not re.fullmatch(r"[A-Za-z0-9_][A-Za-z0-9_.-]*", part) or path.is_symlink():
            raise ValueError("Укажите путь в каталоге задачи.")
    if not path.is_file() or not path.stat().st_size:
        raise ValueError("Нет файла — " + name)
    with path.open("rb") as source:
        return file_digest(source, "sha256").hexdigest()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--subject", required=True)
    parser.add_argument("--test", required=True)
    parser.add_argument("--marker", required=True, help="Ожидаемый фрагмент вывода")
    parser.add_argument("--save", required=True, help="Имя нового файла JSON")
    parser.add_argument("command", nargs=argparse.REMAINDER)
    args = parser.parse_args()
    target = Path(args.save)
    if not re.fullmatch(r"[A-Za-z0-9_][A-Za-z0-9_.-]*\.json", args.save) or target.exists():
        parser.error("Для протокола нужно новое имя файла JSON.")
    if args.command[:1] != ["--"] or len(args.command) < 2 or not args.marker.strip():
        parser.error("Укажите признак результата и команду после --.")
    before = [checksum(args.subject), checksum(args.test)]
    command = args.command[1:]
    result = subprocess.run(command, cwd=Path(args.subject).parent, stdin=subprocess.DEVNULL,
                            stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True, timeout=120)
    if before != [checksum(args.subject), checksum(args.test)]:
        parser.error("Во время испытания изменился образец или тест.")
    if args.marker not in result.stdout or result.returncode < 0:
        parser.error("Нет ожидаемого признака или выполнение прервано. Проверьте команду отдельно.")
    data = dict(subject=args.subject, subject_sha256=before[0], test=args.test, test_sha256=before[1],
                command=command, exit_code=result.returncode, output=result.stdout, marker=args.marker)
    with target.open("x", encoding="utf-8") as stream:
        json.dump(data, stream, ensure_ascii=False, indent=2)
    print(target, result.returncode)


if __name__ == "__main__":
    try:
        main()
    except (OSError, ValueError, subprocess.TimeoutExpired) as exc:
        raise SystemExit(str(exc))
