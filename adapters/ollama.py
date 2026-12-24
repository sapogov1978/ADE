"""Адаптер локальной модели Ollama. Использует только локальный HTTP без прокси и перенаправления."""

from http.client import HTTPConnection
import json
import sys


VERSION = "0.2.0"
PORT = 11434


def api(path, data=None):
    connection = HTTPConnection("127.0.0.1", PORT, timeout=300)
    try:
        connection.request("POST" if data else "GET", "/api/" + path,
                           json.dumps(data) if data else None, {"Content-Type": "application/json"})
        response = connection.getresponse()
        if response.status != 200:
            raise ValueError("Служба недоступна")
        return json.load(response)
    finally:
        connection.close()


def handle(request):
    model = request["model"]
    mode = request.get("reasoning")
    if mode is not None and mode not in ('on', 'off', 'low', 'medium', 'high'):
        raise ValueError("Режим рассуждений недоступен")
    extra = {"reasoning": mode} if mode else {}
    if request["action"] == "describe":
        entry = next((item for item in api("tags")["models"] if item["name"] == model), None)
        if not entry or "cloud" in model.lower() or entry.get("remote_model") or entry.get("remote_host"):
            return dict(api=1, model=model, available=False)
        details = api("show", {"model": model})
        if details.get("remote_model") or details.get("remote_host") or not entry.get("digest"):
            return dict(api=1, model=model, available=False)
        engine = api("version")["version"] + "/" + entry["digest"]
        return dict(api=1, adapter="ollama", version=VERSION, model=model, engine=engine,
                    available=True, **extra, delivery="local", tools=[])
    options = {"think": {"on": True, "off": False}.get(mode, mode)} if mode else {}
    result = api("chat", dict(model=model, stream=False, **options, messages=[
        dict(role="system", content=request["instructions"]),
        dict(role="user", content=request["context"])]))
    if (result.get("done") is not True or result.get("model") != model
            or result.get("done_reason") == "length" or result["message"]["role"] != "assistant"):
        raise ValueError("Неполный ответ или другая модель")
    usage = {out: result[key] for key, out in (("prompt_eval_count", "input_tokens"),
             ("eval_count", "output_tokens")) if key in result}
    return dict(api=1, model=model, id=request["id"], result=result["message"]["content"], usage=usage, **extra)


if __name__ == "__main__":
    data = json.load(sys.stdin)
    if data["api"] != 1 or data["action"] not in {"describe", "run"}:
        sys.exit(2)
    print(json.dumps(handle(data)))
