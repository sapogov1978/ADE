"""Дополнительный адаптер. Отдельный сеанс Codex CLI без записи в проект."""

import json
import shutil
import subprocess
import sys

ADAPTER = "codex_review"
VERSION = "0.1.0"


def settings(cli, model):
    raw = subprocess.run([cli, "debug", "models", "--bundled"], check=True, capture_output=True, text=True)
    entry = next((i for i in json.loads(raw.stdout)["models"] if i["slug"] == model), None)
    if not entry:
        raise ValueError("Выберите модель из каталога установленного клиента.")
    levels = {i["effort"] for i in entry["supported_reasoning_levels"]}
    # Режим с автоматическим делегированием не подходит для индивидуального допуска.
    effort = next((level for level in ("max", "xhigh", "high") if level in levels), None)
    if not effort:
        raise ValueError("Нет режима глубокого анализа.")
    return effort


def handle(request):
    model = request["model"]
    cli = shutil.which("codex")
    if not cli:
        return dict(api=1, model=model, available=False)
    effort = settings(cli, model)
    if request["action"] == "describe":
        version = subprocess.run([cli, "--version"], check=True, capture_output=True, text=True).stdout.strip()
        return dict(
            api=1,
            adapter=ADAPTER,
            version=VERSION,
            engine=f"{version} ({effort})",
            model=model,
            available=True,
            tools=["reasoning_max", "new_context", "read_only"],
            delivery="external",
        )
    prompt = request["instructions"] + "\n\nМатериалы для проверки\n" + request["context"]
    args = [
        cli,
        "exec",
        "--json",
        "--ephemeral",
        "--skip-git-repo-check",
        "--ignore-user-config",
        "--sandbox",
        "read-only",
        "--model",
        model,
        "-c",
        f'model_reasoning_effort="{effort}"',
        "-",
    ]
    out = subprocess.run(args, input=prompt, capture_output=True, text=True, check=True)
    result = usage = None
    for line in out.stdout.splitlines():
        row = json.loads(line)
        if row.get("type") in ("error", "turn.failed"):
            raise ValueError("Проверка не завершена.")
        if row.get("type") == "item.completed" and row["item"]["type"] == "agent_message":
            result = row["item"]["text"]
        if row.get("type") == "turn.completed":
            usage = row.get("usage") or {}
    if not result or usage is None:
        raise ValueError("Нет результата проверки.")
    return dict(api=1, model=model, id=request["id"], result=result, usage=usage)


if __name__ == "__main__":
    req = json.load(sys.stdin)
    if req["api"] != 1 or req["action"] not in ("describe", "run"):
        sys.exit(2)
    print(json.dumps(handle(req)))
