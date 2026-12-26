"""Проверка свидетельств по выбранной процедуре. Не выполняет команды из отчёта."""

import json

import teams

from .qualification import proof, text


def fields(row, keys):
    if not isinstance(row, dict) or row.keys() != set(keys):
        raise ValueError("Проверьте поля свидетельства — " + ", ".join(keys))


def validate(spec):
    if isinstance(spec, dict) and "specialization" in spec:
        text(spec["specialization"], "specialization")
        options = [k for k in ("area", "inputs") if k in spec]
        fields(spec, ("target", "runs", "specialization", *options))
        if "area" in spec:
            text(spec["area"], "area")
        if "inputs" in spec and not teams.strings(spec, "inputs", teams.NAME):
            raise ValueError("Укажите обязательные исходные материалы.")
    else:
        fields(spec, ("target", "runs"))
    text(spec["target"], "target")
    if not isinstance(spec["runs"], list):
        raise ValueError("Укажите список проверок runs.")
    ids = set()
    for run in spec["runs"]:
        fields(run, ("id", "version", "suite", "outcome"))
        for key in ("id", "suite"):
            teams.field(run, key, teams.NAME)
        if run["version"] not in ("before", "current", "variant") or run["outcome"] not in ("pass", "fail"):
            raise ValueError("Проверьте версию и ожидаемый исход проверки.")
        if run["id"] in ids:
            raise ValueError("Повторяется идентификатор проверки.")
        ids.add(run["id"])
    if ids and not any(r["version"] == "current" and r["outcome"] == "pass" for r in spec["runs"]):
        raise ValueError("Не указана успешная проверка новой версии.")


def record(task, files, path):
    name = teams.relative(path)
    if name.startswith("method-results/"):
        raise ValueError("Нужен первичный материал вне отчёта методики.")
    files[name] = proof(task, name)
    return files[name]


def unique(rows, field, files=None):
    seen = set()
    for row in rows:
        value = " ".join(text(row[field], field).casefold().split())
        if files is not None:
            value = files[row["file"]], value
        if value in seen:
            raise ValueError("Приложите отдельное свидетельство для каждого шага — " + field)
        seen.add(value)


def validate_runs(task, spec, report, files):
    """Связать прежнюю и текущую версии с тестами, выводом и кодами завершения."""
    current = record(task, files, report["target"])
    versions = {"current": current}
    suites = {}
    seen = set()
    fields(report["runs"], [r["id"] for r in spec["runs"]])
    for run in spec["runs"]:
        name = report["runs"][run["id"]]
        checksum = record(task, files, name)
        if checksum in seen:
            raise ValueError("Один протокол использован для нескольких проверок.")
        seen.add(checksum)
        row = json.loads(teams.read_file(task, name))
        fields(row, ("subject", "subject_sha256", "test", "test_sha256", "command", "exit_code", "output", "marker"))
        subject = record(task, files, row["subject"])
        test = record(task, files, row["test"])
        if subject != row["subject_sha256"] or test != row["test_sha256"] or subject == test:
            raise ValueError("Образец или тест расходится с протоколом.")
        version = run["version"]
        if versions.setdefault(version, subject) != subject or len(set(versions.values())) != len(versions):
            raise ValueError("Проверьте версии результата в протоколах.")
        command = row["command"]
        if not isinstance(command, list) or not command or any(not isinstance(a, str) or not a.strip() for a in command):
            raise ValueError("Укажите команду проверки.")
        signature = test, tuple(command)
        suite = run["suite"]
        if suite not in suites and signature in suites.values():
            raise ValueError("Повтор одной проверки вместо разных наборов.")
        if suites.setdefault(suite, signature) != signature:
            raise ValueError("Для сравнения повторите тот же тест той же командой.")
        code = row["exit_code"]
        expected = run["outcome"]
        if type(code) is not int or code < 0 or (code == 0) != (expected == "pass"):
            raise ValueError("Код завершения не соответствует исходу " + run["id"])
        if text(row["marker"], "marker") not in text(row["output"], "output"):
            raise ValueError("В выводе нет ожидаемого признака — " + run["id"])


def validate_review(task, steps, checks, files):
    """Потребовать независимые наблюдения, которые можно найти в материалах рецензента."""
    author_files = set(files.values())
    for step in steps:
        row = checks[step["id"]]
        fields(row, ("finding", "file", "quote", "sha256"))
        if text(row["finding"], "finding") == step["check"]:
            raise ValueError("Опишите результат проверки шага " + step["id"])
        checksum = record(task, files, row["file"])
        if checksum != row["sha256"]:
            raise ValueError("Изменился протокол проверяющего — " + step["id"])
        if checksum in author_files:
            raise ValueError("Приложите собственный протокол проверяющего.")
        if text(row["quote"], "quote") not in teams.read_file(task, row["file"]):
            raise ValueError("Нет цитаты в протоколе проверяющего — " + step["id"])
    unique(checks.values(), "finding")
    unique(checks.values(), "quote", files)
