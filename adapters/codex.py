"""Адаптер Codex CLI. Чтение только в пределах прав CLI, без передачи каталога проекта."""

import json
import shutil
import subprocess
import sys


VERSION = "0.2.0"


def handle(request):
    model = request["model"]
    mode = request.get("reasoning")
    if mode is not None and mode not in ('minimal', 'low', 'medium', 'high', 'xhigh', 'max', 'ultra'):
        raise ValueError("Режим рассуждений недоступен")
    extra = {"reasoning": mode} if mode else {}
    cli = shutil.which("codex")
    if not cli:
        return dict(api=1, model=model, available=False)
    if request["action"] == "describe":
        version = subprocess.run([cli, "--version"], check=True, capture_output=True,
                                 text=True, timeout=10).stdout.strip()
        return dict(api=1, adapter="codex", version=VERSION, model=model, engine=version,
                    available=True, **extra, tools=["shell_read_only"], delivery="external")
    prompt = request["instructions"] + "\n\nВходные данные и задание\n" + request["context"]
    flags = ["-c", 'model_reasoning_effort="' + mode + '"'] if mode else []
    process = subprocess.run([cli, "exec", "--json", "--ephemeral", "--skip-git-repo-check",
                              "--sandbox", "read-only", "--model", model, *flags, "-"],
                             input=prompt, text=True, capture_output=True, check=True)
    answer = usage = None
    for line in process.stdout.splitlines():
        event = json.loads(line)
        if event["type"] in {"turn.failed", "error"}:
            raise ValueError("Сбой выполнения")
        if event["type"] == "item.completed" and event["item"]["type"] == "agent_message":
            answer = event["item"]["text"]
        if event["type"] == "turn.completed":
            usage = event.get("usage") or {}
    if not answer or usage is None:
        raise ValueError("Нет результата завершённого запуска")
    return dict(api=1, model=model, id=request["id"], result=answer, usage=usage, **extra)


if __name__ == "__main__":
    data = json.load(sys.stdin)
    if data["api"] != 1 or data["action"] not in {"describe", "run"}:
        sys.exit(2)
    print(json.dumps(handle(data)))
