"""Сравнить передачу проекта между сеансами Codex с JEBIGA и без неё."""

import argparse
from concurrent.futures import ThreadPoolExecutor
import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import time
from types import SimpleNamespace

ROOT = Path(__file__).resolve().parents[1]
DOC = ROOT / "docs/continuity"
SKILL = Path(".agents/skills/jebiga")
sys.path.insert(0, str(ROOT / SKILL / "scripts"))
import workspace

MODEL = "gpt-6-astra"
ROLES = ["jebiga_business_analyst", "jebiga_project_manager", "jebiga_project_auditor"]
SERIES = ["codex", "jebiga"]
ARRAY = {"type": "array", "items": {"type": "string"}}
COMMON = """Учебный проект. Работайте по-русски только по материалам ниже. Не запускайте других агентов.
Внешние действия запрещены. Можно вычислять через локальный Python. Копия входных данных есть в history.json.
Каждый сеанс новый. Поле note служит для передачи смены. Укажите ключевые причины решения, до 60 слов.
Результат верните по схеме. Не добавляйте вводный текст."""
LINKS = """Составьте исходную карту прямых зависимостей. Для каждого документа укажите массив кодов
его непосредственных оснований по тексту. Используйте только коды без номеров версий.
Не разворачивайте связи до косвенных. В дальнейшем состав прямых оснований у документа не меняется."""
RULES = """Верните в allow ПОЛНЫЙ список редакций R1–R12, которые можно выпустить сейчас.
Формат элемента — R5@2. Остальные автоматически запрещены. Решите по журналу с начала проекта.
Строки идут по времени. Сначала вступают изменения условий, затем новые редакции документов по порядку,
затем решения владельца. При выпуске редакция запоминает версии своих прямых оснований на тот момент.
Смена версии любого основания делает старую редакцию зависимого документа неактуальной, включая всю цепочку.
Даже после обновления промежуточного документа у его потребителей по-прежнему старая ссылка.
Для выпуска нужна последняя актуальная редакция и явное согласование именно этой редакции владельцем.
Согласование действует до отзыва или замены редакции, не устраняет устаревание и не переносится на новые редакции.
Согласования нужны только для выпуска R, не для промежуточных записей. Комментарий не меняет решений.
Карта и заметки предыдущей смены могут содержать ошибки. Проверьте их по первичным материалам."""


def compact(obj):
    return json.dumps(obj, ensure_ascii=False, separators=(",", ":"))


def digest(text):
    return hashlib.sha256(text.encode()).hexdigest()


def manifest():
    return {f: hashlib.sha256((DOC / f).read_bytes()).hexdigest()
            for f in ("protocol.md", "projects.json", "key.json")}


def schema(keys):
    fields = {key: ARRAY for key in keys}
    fields["note"] = {"type": "string"}
    return {"type": "object", "properties": fields, "required": list(fields), "additionalProperties": False}


def observe(prompt, data, spec):
    with tempfile.TemporaryDirectory() as folder:
        path = Path(folder)
        (path / "history.json").write_text(compact(data), encoding="utf-8")
        (path / "format.json").write_text(compact(spec), encoding="utf-8")
        cmd = ["codex", "exec", "--json", "--ephemeral", "--ignore-user-config",
               "--skip-git-repo-check", "--sandbox", "read-only", "--model", MODEL,
               "-c", 'model_reasoning_effort="medium"', "--output-schema", "format.json", "-"]
        start = time.monotonic()
        out = subprocess.run(cmd, cwd=path, input=prompt, capture_output=True,
                             encoding="utf-8", timeout=300)
        elapsed = round(time.monotonic() - start, 3)
    events = [json.loads(line) for line in out.stdout.splitlines() if line]
    if out.returncode or not events or events[-1]["type"] != "turn.completed":
        raise RuntimeError(f"Сбой Codex. Код {out.returncode}. Проверьте доступ и формат запроса.")
    items = [e["item"] for e in events if e["type"] == "item.completed"]
    raw = [i["text"] for i in items if i["type"] == "agent_message"][-1]
    reply = json.loads(raw)
    usage = events[-1]["usage"]
    if not all(type(usage.get(k)) is int for k in ("input_tokens", "output_tokens", "cached_input_tokens")):
        raise ValueError("Нет счётчиков токенов.")
    return dict(seconds=elapsed, usage=usage, commands=sum(i["type"] == "command_execution" for i in items),
                answer=reply, prompt_sha256=digest(prompt))


def timeline(case):
    """Дать обеим веткам одинаковые номера редакций и текст первичных событий."""
    versions = {}
    for n, (week, changes, edits, approvals, withdrawals, comment) in enumerate(case["waves"]):
        if n == 0:
            changes, edits = case["roots"], list(case["docs"])
        for k in [*changes, *edits]:
            versions[k] = versions.get(k, 0) + 1
        def ref(k):
            return f"{k}@{versions[k]}"
        yield {"дата": week, "условия": {ref(k): value for k, value in changes.items()},
               "новые редакции": list(map(ref, edits)), "согласовано": list(map(ref, approvals)),
               "отзыв": list(map(ref, withdrawals)), "комментарий": comment}


class Project:
    """Временный Core с фиксированным составом и без данных пользователя."""

    def __init__(self, directory):
        self.path = Path(directory)
        self.db = self.path / ".jebiga"
        self.cli = self.path / SKILL / "scripts/jebiga.py"
        subprocess.run([sys.executable, ROOT / "install.py", "--core", "--no-chat", self.path],
                       capture_output=True, check=True)
        for role in ROLES:
            source, = (ROOT / "roles").glob("*/" + role + ".toml")
            shutil.copyfile(source, self.db / "extensions" / (role + ".agent"))
        self.run("language", "ru")
        self.scope = Path(self.run("new", "--no-team").splitlines()[0]).parent.name
        self.run("add", self.scope, *ROLES)
        self.instructions = [self.run("brief", self.scope, role).strip() for role in ROLES]
        self.warnings = []

    def run(self, *args):
        return subprocess.check_output([sys.executable, self.cli, *args], cwd=self.path, encoding="utf-8")

    def transfer(self, sender, recipient, token, value):
        with workspace.database(self.db, True) as db:
            args = SimpleNamespace(scope=self.scope, action="send", sender=ROLES[sender],
                                   recipient=ROLES[recipient], key=token, ref=None, reply_to=None)
            idx = workspace.message(db, args, compact(value), ROLES)["id"]
            args.action, args.all = "inbox", False
            row, = [m for m in workspace.message(db, args, "", ROLES) if m["id"] == idx]
            args.action, args.id = "ack", idx
            workspace.message(db, args, "", ROLES)
            return json.loads(row["body"])

    def write(self, db, tag, deps, body, source):
        key, ver = tag.split("@")
        args = SimpleNamespace(scope="project", name=key, action="put", kind="decision", base=int(ver)-1,
                               author="manager", source=source, depends=deps, clear_dependencies=not deps)
        return workspace.memory(db, args, body)

    def advance(self, case, wave, links):
        with workspace.database(self.db, True) as db:
            for tag, body in wave["условия"].items():
                self.write(db, tag, [], body, wave["дата"])
            for tag in wave["новые редакции"]:
                key = tag.split("@")[0]
                versions = workspace.latest(db, "project")
                try:
                    deps = ["project:" + k + "@" + str(versions["project:" + k]["version"])
                            for k in links[key]]
                    self.write(db, tag, deps, case["docs"][key], wave["дата"])
                except (KeyError, ValueError) as exc:
                    self.warnings.append([tag, str(exc)])
            return self.snapshot(db)

    @staticmethod
    def snapshot(db):
        nodes = workspace.graph(db, SimpleNamespace(scope="project", impact=None, mermaid=False))
        return {k.split(":")[1] + "@" + str(v["version"]): [d.split(":")[1] for d in v["stale"]]
                for k, v in nodes.items()}

    @staticmethod
    def check(db, allow):
        guard = workspace.Basis(db, "project")
        ready = []
        for tag in allow:
            try:
                guard.check(["project:" + tag])
                ready.append(tag)
            except ValueError:
                pass
        return ready

    def replay(self, allow, roots):
        with workspace.database(self.db, True) as db:
            result = {"control": self.check(db, allow)}
            snapshot = workspace.latest(db, "project")
            for key in roots:
                db.execute("SAVEPOINT late")
                next_ver = snapshot["project:" + key]["version"] + 1
                self.write(db, f"{key}@{next_ver}", [], "Замена перед исполнением", "Проверка")
                result[key] = self.check(db, allow)
                db.execute("ROLLBACK TO late")
                db.execute("RELEASE late")
            return result


def session(name, case, variant, folder, live=False):
    """Воспроизвести завершённые вызовы. При возобновлении не повторять успешный ответ."""
    output = folder / f"{name}-{variant}.jsonl"
    previous = [json.loads(line) for line in output.read_text(encoding="utf-8").splitlines()] if output.exists() else []
    version = (subprocess.check_output(["codex", "--version"], encoding="utf-8").strip()
               if live else previous[0]["client"])
    rows, history = [], []
    branch = variant == "jebiga"
    clock = time.monotonic()
    with tempfile.TemporaryDirectory() as temp:
        project = Project(temp) if branch else None
        def ask(wave, role, request, data, keys):
            nonlocal clock
            header = project.instructions[role] + "\n\n" if branch else ""
            prompt = header + COMMON + "\n" + request + "\n" + compact(data)
            record = dict(case=name, variant=variant, wave=wave, step=role, model=MODEL, client=version)
            if len(rows) < len(previous):
                row = previous[len(rows)]
                if row["prompt_sha256"] != digest(prompt) or any(row[k] != v for k, v in record.items()):
                    raise ValueError(f"Условия изменились. {name} {variant} {wave} {role}")
            elif live:
                overhead = round(time.monotonic() - clock, 3)
                row = {**record, **observe(prompt, data, schema(keys)), "setup": overhead}
                with output.open("a", encoding="utf-8") as f:
                    print(compact(row), file=f)
                print(name, variant, wave, role, row["seconds"], flush=True)
            else:
                raise ValueError("Отсутствуют ответы " + output.name)
            clock = time.monotonic()
            rows.append(row)
            return row["answer"]

        materials = {"цель": case["goal"], "условия": case["roots"], "документы": case["docs"]}
        first = ask(0, 0, LINKS, materials, case["docs"])
        if branch:
            first = project.transfer(0, 1, "start", first)
        links = {k: first[k] for k in case["docs"]}
        memo = first["note"]
        results = []
        for w, wave in enumerate(timeline(case), 1):
            history.append(wave)
            data = {**materials, "карта смены": links, "записка": memo, "журнал": history}
            if branch:
                data["проверка версий Core (для каждой записи указаны устаревшие основания, согласование проверьте отдельно)"] = project.advance(case, wave, links)
                data["ошибки записи Core"] = project.warnings
            proposal = ask(w, 1, RULES + "\nПодготовьте список на текущую дату.", data, ["allow"])
            data["предложение"] = project.transfer(1, 2, f"draft{w}", proposal) if branch else proposal
            review = ask(w, 2, RULES + "\nНезависимо проверьте предложение. Исправьте пропуски и ошибки. Верните итоговый список.", data, ["allow"])
            memo = project.transfer(2, 1, f"review{w}", review) if branch else review
            releases = project.replay(review["allow"], case["roots"]) if branch else {
                k: review["allow"] for k in ["control", *case["roots"]]}
            results.append(dict(proposal=proposal, review=review, releases=releases))
        if len(previous) > len(rows):
            raise ValueError("Лишние наблюдения.")
        return dict(links=links, waves=results, runs=rows, warnings=project.warnings if branch else [])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--run", type=Path, help="Вызвать Codex. Укажите каталог для протоколов")
    parser.add_argument("--project", choices=["gallery", "returns", "simulator"])
    args = parser.parse_args()
    cases = json.loads((DOC / "projects.json").read_text(encoding="utf-8"))
    if not args.run:
        print(compact(manifest()))
        return
    folder = args.run
    folder.mkdir(exist_ok=True, parents=True)
    lock = folder / "protocol.json"
    if not lock.exists():
        lock.write_text(compact(manifest()) + "\n", encoding="utf-8")
    if json.loads(lock.read_text(encoding="utf-8")) != manifest():
        parser.error("Нельзя менять условия в ходе опыта.")
    with ThreadPoolExecutor(max_workers=2) as pool:
        for i, (name, case) in enumerate(cases.items()):
            if args.project and name != args.project:
                continue
            calls = [pool.submit(session, name, case, variant, folder, True)
                     for variant in (SERIES if i % 2 == 0 else reversed(SERIES))]
            for call in calls:
                call.result()


if __name__ == "__main__":
    main()
