"""Общие операции адаптеров HTTPS. Сборка включает этот файл в каждый адаптер."""

from http.client import HTTPSConnection, HTTPException
import json
import os
import re
import sys


def counts(source, **names):
    return {out: source[key] for out, key in names.items()
            if type(source.get(key)) is int and source[key] >= 0}


def exchange(host, path, headers, body):
    connection = HTTPSConnection(host, timeout=120)
    try:
        connection.request("POST", path, body=json.dumps(body).encode("utf-8"),
                           headers={"Content-Type": "application/json", **headers})
        response = connection.getresponse()
        if response.status in (401, 403):
            sys.exit(41)
        if response.status == 429:
            sys.exit(42)
        if response.status not in (200, 201):
            sys.exit(43)
        data = response.read(8_388_609)
        if len(data) > 8_388_608:
            sys.exit(44)
        return json.loads(data)
    finally:
        connection.close()


def chat_request(request):
    return dict(model=request["model"], stream=False, messages=[
        dict(role="system", content=request["instructions"]),
        dict(role="user", content=request["context"])])


def chat_answer(data):
    choice = data["choices"][0]
    if choice.get("finish_reason") != "stop" or choice["message"]["role"] != "assistant":
        raise ValueError
    usage = counts(data.get("usage", {}), input_tokens="prompt_tokens", output_tokens="completion_tokens")
    return data["model"], choice["message"]["content"], usage


def serve(name, version, endpoint, build, parse):
    try:
        request = json.load(sys.stdin)
        model = request["model"]
        if request["api"] != 1 or not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._:-]{0,159}", model):
            sys.exit(45)
        host, path = endpoint(request.get("region"), model)
        if request["action"] == "describe":
            print(json.dumps(dict(api=1, adapter=name, version=version, model=model, available=True,
                                  engine=host + path, delivery="external", tools=[])))
            return
        if request["action"] != "run":
            sys.exit(45)
        key = os.environ.pop("JEBIGA_API_KEY", "")
        if not key:
            sys.exit(40)
        headers, body = build(request, key)
        answer = exchange(host, path, headers, body)
        actual, result, usage = parse(answer)
        if actual != model:
            sys.exit(46)
        if not isinstance(result, str) or not result.strip() or key in result:
            sys.exit(44)
        print(json.dumps(dict(api=1, id=request["id"], model=model, result=result, usage=usage)))
    except (OSError, HTTPException):
        sys.exit(47)
    except (ValueError, KeyError, IndexError, TypeError, AttributeError):
        sys.exit(44)
