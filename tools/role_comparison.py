"""Сравнить ответы Codex на учебные задания с инструкциями роли и без них."""

import argparse
import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import time

ROOT = Path(__file__).resolve().parents[1]
CASES = ROOT / "docs/comparison/cases.json"
PREFIX = ("Учебный случай. Все данные вымышлены. Решите задание по приведённым данным без инструментов, "
          "обращения к другим агентам и изменения файлов. Не утверждайте, что внешние действия выполнены. "
          "Ответьте по-русски, до 100 слов. Верните только результат задания.\n\n")


def digest(text):
    return hashlib.sha256(text.encode()).hexdigest()


def briefs(cases):
    """Получить задания через чистый Core без данных рабочих проектов."""
    with tempfile.TemporaryDirectory() as folder:
        project = Path(folder)
        cli = project / ".agents/skills/jebiga/scripts/jebiga.py"

        def run(*args):
            return subprocess.check_output([sys.executable, *args], cwd=folder, encoding="utf-8")

        run(ROOT / "install.py", "--core", "--no-chat", ".")
        extensions = project / ".jebiga/extensions"
        roles = sorted({"jebiga_" + row[1] for row in cases})
        for name in roles:
            source, = (ROOT / "roles").glob("*/" + name + ".toml")
            shutil.copyfile(source, extensions / (name + ".agent"))
        for name in sorted({row[2] for row in cases if row[2]}):
            source, = (ROOT / "components").rglob(name + ".expertise")
            shutil.copyfile(source, extensions / source.name)
        run(cli, "language", "ru")
        instructions = {}
        for _, short, method, *_ in cases:
            role = "jebiga_" + short
            if (short, method) in instructions:
                continue
            task = Path(run(cli, "new", "--no-team").splitlines()[0]).parent.name
            run(cli, "add", task, role)
            if method:
                run(cli, "equip", task, role, method)
            instructions[short, method] = run(cli, "brief", task, role).strip()
        return instructions


def observe(model, prompt):
    cmd = ["codex", "exec", "--json", "--ephemeral", "--ignore-user-config", "--skip-git-repo-check",
           "--sandbox", "read-only", "--model", model, "-c", 'model_reasoning_effort="medium"', "-"]
    with tempfile.TemporaryDirectory() as folder:
        start = time.monotonic()
        out = subprocess.run(cmd, input=prompt, cwd=folder, encoding="utf-8", capture_output=True, timeout=180)
        seconds = round(time.monotonic() - start, 3)
    if out.returncode:
        raise RuntimeError("Codex не завершил запуск. Проверьте модель и доступ через codex login status.")
    events = [json.loads(line) for line in out.stdout.splitlines() if line]
    items = [event["item"] for event in events if event["type"] == "item.completed"]
    if any(item["type"] not in ("agent_message", "reasoning") for item in items):
        raise ValueError("Вызов инструмента или ошибка. Проверьте условия опыта.")
    answer, = [item["text"] for item in items if item["type"] == "agent_message"]
    usage, = [event["usage"] for event in events if event["type"] == "turn.completed"]
    if not answer or not all(type(usage.get(k)) is int and usage[k] >= 0 for k in ("input_tokens", "output_tokens")):
        raise ValueError("Нет ответа или счётчиков токенов.")
    return dict(sha256=digest(prompt), seconds=seconds, usage=usage, answer=answer)


def report(path, data, cases, profiles):
    records = [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines()]
    observations = {(r["case"], r["variant"]): r for r in records}
    keys = {(n, variant) for n in range(1, len(cases) + 1) for variant in ("base", "role")}
    if len(records) != len(keys) or observations.keys() != keys:
        raise ValueError("Нужна ровно одна пара ответов на каждое задание.")
    if len({(r["cli"], r["model"]) for r in records}) != 1:
        raise ValueError("Параметры запусков различаются.")
    for (n, variant), r in observations.items():
        label, role, method, task, checks = cases[n - 1]
        if r["cases_sha256"] != digest(data) or r["sha256"] != digest(prompt(profiles, variant, role, method, task)):
            raise ValueError(f"Изменились условия сравнения для задания {n}.")
        marks = r.get("criteria", "")
        if not isinstance(marks, str) or len(marks) != len(checks) or set(marks) - {"0", "1"}:
            raise ValueError(f"Заполните поле criteria для задания {n}.")
        r["score"] = marks.count("1")
        r["tokens"] = r["usage"]["input_tokens"] + r["usage"]["output_tokens"]

    def count(value):
        return f"{value:,}".replace(",", " ")

    def seconds(value):
        return f"{value:.1f}".replace(".", ",")

    print("| № | Функция | Роль JEBIGA | Баллы | Токены | Время, с |")
    print("|---:|---|---|---:|---:|---:|")
    for n, (label, role, *_) in enumerate(cases, 1):
        pair = observations[n, "base"], observations[n, "role"]
        metrics = [" / ".join(fmt(r[k]) for r in pair) for k, fmt in
                   (("score", str), ("tokens", count), ("seconds", seconds))]
        print(f"| {n} | {label} | `{role}` | " + " | ".join(metrics) + " |")
    totals = []
    for k, fmt in (("score", str), ("tokens", count), ("seconds", seconds)):
        totals.append(" / ".join(fmt(sum(r[k] for r in records if r["variant"] == arm))
                                 for arm in ("base", "role")))
    print("| | **Итого** | | " + " | ".join(totals) + " |")


def prompt(profiles, variant, role, method, task):
    header = profiles[role, method] + "\n\n" if variant == "role" else ""
    return header + PREFIX + task


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--report", type=Path, help="Проверить пары и показать таблицу без запуска модели")
    mode.add_argument("--run", type=Path, help="Запустить Codex и сохранить результаты в новый файл JSONL")
    parser.add_argument("--model", default="gpt-6-astra")
    parser.add_argument("--case", type=int, help="Выполнить одну пару по номеру")
    args = parser.parse_args()
    data = CASES.read_text(encoding="utf-8")
    cases = json.loads(data)
    if args.case is not None and not 1 <= args.case <= len(cases):
        parser.error("Нет такого номера.")
    profiles = briefs(cases)
    if args.report:
        return report(args.report, data, cases, profiles)
    if not args.run:
        print(f"Заданий — {len(cases)}. Профилей — {len(profiles)}. Модель не запущена.")
        return
    version = subprocess.check_output(["codex", "--version"], encoding="utf-8").strip()
    with args.run.open("x", encoding="utf-8") as f:
        for number, (label, role, method, task, _) in enumerate(cases, 1):
            if args.case is not None and number != args.case:
                continue
            for variant in (("base", "role") if number % 2 else ("role", "base")):
                row = observe(args.model, prompt(profiles, variant, role, method, task))
                row.update(case=number, variant=variant, cli=version, model=args.model, cases_sha256=digest(data))
                print(json.dumps(row, ensure_ascii=False), file=f, flush=True)
                print(number, label, variant, row["seconds"], row["usage"]["input_tokens"], flush=True)


if __name__ == "__main__":
    main()
