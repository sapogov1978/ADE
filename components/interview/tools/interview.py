"""Память интервью JEBIGA. ПМ передаёт изменения одной версии через стандартный ввод."""

import argparse
import hashlib
import html
import json
import re
import sqlite3
import subprocess
import sys
from pathlib import Path

import fact_checks
import techniques
import method_sources
from fact_checks import field as required

ROOT = Path(__file__).resolve().parents[1]
ROLE = re.compile(r"jebiga_[a-z][a-z0-9_]*")


def check_path(path):
    if path.is_symlink():
        raise ValueError(f"Символьная ссылка вместо файла или каталога — {path}")
    return path


KEY = re.compile(r"[a-zA-Z][a-zA-Z0-9_-]{0,63}")


def strings(data, key):
    values = data.get(key, [])
    if not isinstance(values, list) or not all(isinstance(k, str) and KEY.fullmatch(k) for k in values):
        raise ValueError(f"Проверьте список {key}.")
    return list(dict.fromkeys(values))


def question_words(text):
    return re.findall(r"\w+", text.casefold().replace("ё", "е"))


def references():
    return check_path(check_path(ROOT / "methods") / "interview")


def method_file(path, files):
    raw = check_path(path).read_bytes()
    if files is not None:
        files["team/" + path.relative_to(ROOT).as_posix()] = hashlib.sha256(raw).hexdigest()
    return raw


def read_profile(name, files=None):
    if not KEY.fullmatch(name) or name in ("core", "task"):
        raise ValueError("Проверьте имя профиля.")
    path = check_path(check_path(references() / "profiles") / f"{name}.json")
    if not path.is_file():
        raise ValueError(f"Не найден профиль проверки {name}.")
    data = json.loads(method_file(path, files))
    if not isinstance(data, dict):
        raise ValueError(f"Проверьте формат профиля {name}.")
    required(data, "use")
    required(data, "guidance")
    return data


def profile_catalog():
    folder = check_path(references() / "profiles")
    return {path.stem: read_profile(path.stem)["use"] for path in sorted(folder.glob("*.json"))}


def add_areas(rules, name, areas):
    if not isinstance(areas, dict) or not areas:
        raise ValueError(f"В профиле {name} отсутствуют области проверки.")
    for key in areas:
        if not KEY.fullmatch(key) or any(key in fields for fields in rules.values()):
            raise ValueError(f"Недопустимое или повторное имя области — {key}.")
        required(areas, key)
    rules[name] = areas


def used_methods(graph):
    return sorted({node["review_check"]["technique"] for node in graph["nodes"].values()
                   if "review_check" in node})


def method(graph):
    # На действующую задачу влияют только общая методика и выбранные профили.
    folder = references()
    rules, guidance, files = {}, {}, {}
    coverage = json.loads(method_file(folder / "coverage.json", files))
    method_file(folder / "interview.md", files)
    method_file(folder / "domains.md", files)
    method_file(folder / "fact_checking.md", files)
    method_file(folder / "fact_checking.expertise", files)
    method_file(folder / "requirements_interview.expertise", files)
    add_areas(rules, "core", coverage.get("core") if isinstance(coverage, dict) else None)
    for name in graph["profiles"]:
        if name != "core":
            data = read_profile(name, files)
            add_areas(rules, name, data.get("areas"))
            guidance[name] = data["guidance"]
    for name in used_methods(graph):
        if not techniques.NAME.fullmatch(name):
            raise ValueError("Проверьте имя методики.")
        file = check_path(folder / "analysis") / (name + ".expertise")
        techniques.read(file, method_file(file, files))
    edition = hashlib.sha256(encode(files).encode()).hexdigest()[:16]
    if graph.get("custom_areas"):
        add_areas(rules, "task", graph["custom_areas"])
    return rules, edition, guidance, files


def affected(nodes, key):
    """Учитывать все пути влияния, в том числе циклы."""
    seen = {key}
    queue = [key]
    while queue:
        current = queue.pop()
        for k, node in nodes.items():
            if k not in seen and current in node["depends"]:
                seen.add(k)
                queue.append(k)
                yield k


def invalidate(graph, key, *, parent=None, preserve=()):
    changed = set(affected(graph["nodes"], key))
    changed.difference_update(preserve)
    impacted = (changed | {key}).difference(preserve)
    for domain in graph.get("domains", {}).values():
        if not impacted.isdisjoint(domain["depends"]):
            domain["status"] = "stale"
    if parent:
        changed.add(key)
    for k in changed:
        node = graph["nodes"][k]
        if node["status"] == "closed" and node.get("kind") != "wrap":
            node["status"] = "open"
            node["review"] = parent or key


def start_question(graph, key, change):
    node = graph["nodes"][key]
    branch = graph.get("branch")
    # Старые вызовы ask продолжают текущую тему до явного завершения.
    topic = required(change, "branch") if "branch" in change else (
        branch["topic"] if branch else node.get("branch", node["decision"]))
    if branch and branch["topic"] != topic:
        raise ValueError("Сначала предложите заказчику дополнить текущую тему через wrap.")
    if not branch:
        branch = graph["branch"] = {"topic": topic, "questions": []}
    if key not in branch["questions"]:
        branch["questions"].append(key)
    node["branch"] = topic
    graph["pending"] = key


def wrap_branch(graph, key, change):
    branch = graph.get("branch")
    nodes = graph["nodes"]
    if not branch or graph["pending"] or key in nodes:
        raise ValueError("Для wrap нужны текущая тема, свободный номер и ответ на предыдущий вопрос.")
    if any(nodes[q]["status"] == "open" for q in branch["questions"]):
        raise ValueError("Разберите открытые вопросы текущей темы.")
    topic = branch["topic"]
    if "question" in change or "decision" in change:
        question = required(change, "question")
        decision = required(change, "decision")
    else:
        question = f"Мы обсудили тему «{topic}». Что ещё вы хотели бы добавить?"
        decision = f"Дополнения по теме «{topic}»"
    nodes[key] = dict(kind="wrap", branch=topic, owner="customer", status="open",
                      decision=decision, question=question,
                      depends=list(branch["questions"]), areas=[])
    graph["pending"] = key


def record_wrap(graph, key, change):
    if (graph["pending"] != key or change["op"] != "answer"
            or change.get("source") != "customer" or not isinstance(change.get("more"), bool)):
        raise ValueError("Для завершения ветки нужен ответ заказчика и признак more.")
    node = graph["nodes"][key]
    node.update(answer=required(change, "answer"), source="customer",
                more=change["more"], status="closed")
    graph["pending"] = None
    graph["rounds"] += 1
    if not change["more"]:
        graph.pop("branch")


def project_command(task, action, *args):
    if task is None:
        raise ValueError("Для проверки нужен проект с установленной командой.")
    root = task.parents[2]
    cli = root / ".agents/skills/jebiga/scripts/jebiga.py"
    result = subprocess.run([sys.executable, cli, action, task.name, *args], cwd=root,
                            stdin=subprocess.DEVNULL, capture_output=True, text=True)
    if result.returncode:
        raise ValueError(result.stderr.strip() or "Проверьте установку JEBIGA.")
    return result.stdout


def expert_admission(task, domain, revision):
    """Проверить назначение, компетенцию и допуск к проверке фактов."""
    if type(revision) is not int or revision < 1:
        raise ValueError("Укажите версию задания CHECK_FACTS в revision.")
    history = json.loads(project_command(task, "qualify", "history", "CHECK_FACTS"))
    selection = domain["selection"]
    definition = next((e for e in reversed(history) if e["action"] == "define"), None)
    if not definition or definition["profile"]["decision"] != domain["decision"]:
        raise ValueError("Допуск CHECK_FACTS относится к другой области или к её прежней оценке.")
    if definition["profile"]["required"].get("fact_checking", 0) < 2:
        raise ValueError("Для CHECK_FACTS требуется компетенция fact_checking не ниже уровня 2.")
    grant = next((e for e in reversed(history) if e["action"] == "admit"), None)
    status = json.loads(project_command(task, "qualify", "status"))
    work = next((s for s in status if s["work"] == "CHECK_FACTS"), {})
    if (not grant or work.get("status") != "admitted" or work.get("funding_issue")
            or grant["revision"] != revision or work["revision"] != revision
            or grant["agent"] != selection["agent"] or work["agent"] != selection["agent"]
            or not {selection["skill"], "fact_checking"} <= grant["evidence"].keys()):
        raise ValueError("Проверьте задание CHECK_FACTS, компетенцию, допуск сотрудника и резерв.")
    return dict(agent=grant["agent"], role=grant["role"], revision=revision, admission=grant["id"])


def assess_domain(graph, key, change, task):
    domains = graph.setdefault("domains", {})
    nodes = graph["nodes"]
    domain = domains.get(key)
    if change["op"] == "domain":
        if domain and domain["status"] not in ("stale", "covered", "reviewed"):
            raise ValueError("Сначала получите заключение или пересмотрите исходные ответы.")
        refs = strings(change, "depends")
        if not refs or any(nodes.get(k, {}).get("status") != "closed" or nodes[k].get("kind") == "wrap"
                           for k in refs):
            raise ValueError("Свяжите область с подтверждёнными ответами через depends.")
        if type(change.get("sufficient")) is not bool:
            raise ValueError("Оцените достаточность компетенций в sufficient.")
        number = domain["number"] + 1 if domain else 1
        domains[key] = dict(number=number, decision=f"{key}.{number}",
                            topic=required(change, "topic"), need=required(change, "need"),
                            basis=required(change, "basis"), depends=refs,
                            status="covered" if change["sufficient"] else "staffing",
                            **fact_checks.classify(change, nodes, refs))
        return
    if not domain or domain["status"] not in ("staffing", "unavailable", "checking", "research"):
        raise ValueError("Нет действующего запроса на проверку этой области.")
    if change["op"] == "staffing":
        route = required(change, "route")
        selection = dict(route=route, search=required(change, "search"), reason=required(change, "reason"))
        if route == "unavailable":
            selection["next"] = required(change, "next")
            domain["status"] = "unavailable"
        elif route in ("existing", "training", "qualification_update", "recruitment"):
            selection.update(agent=required(change, "agent"), skill=required(change, "skill"),
                             estimate=required(change, "estimate"), when=required(change, "when"))
            domain["status"] = "checking"
        else:
            raise ValueError("Проверьте вариант подбора route.")
        domain["selection"] = selection
        return
    if domain["status"] not in ("checking", "research"):
        raise ValueError("Сначала запросите подбор у кадровой службы.")
    ref = required(change, "fact_ref")
    if not re.fullmatch(r"JEBIGA-[0-9]{3,}:fact\.[A-Za-z0-9][A-Za-z0-9_.-]*@[1-9][0-9]*", ref):
        raise ValueError("Укажите точную ссылку fact_ref на заключение.")
    grant = expert_admission(task, domain, change.get("revision"))
    record = json.loads(project_command(task, "fact", "get", ref.split(":fact.")[1].split("@")[0]))
    report = fact_checks.evidence(change, task, domain, grant, record)
    questions = strings(change, "questions")
    if questions and "no_gaps" in change:
        raise ValueError("Укажите новые вопросы или обоснуйте отсутствие пробелов.")
    for q in questions:
        if (nodes.get(q, {}).get("status") != "open" or nodes[q].get("kind") == "wrap"
                or not set(domain["depends"]).intersection(nodes[q]["depends"])):
            raise ValueError("Свяжите открытые вопросы эксперта с исходными ответами области.")
    if not questions and report["verdict"] == "confirmed":
        report["no_gaps"] = required(change, "no_gaps")
    if report["verdict"] in ("refuted", "conflict") or "followup" in change:
        question = required(change, "followup")
        if (question not in questions or nodes[question]["owner"] != "customer"
                or "clarify" in nodes[question] or graph["pending"] == question):
            raise ValueError("Для повторного интервью нужен новый открытый вопрос заказчику в followup.")
        report["followup"] = question
        # Сохраняем ответы предыдущих раундов той же проверки. Решения по ним пересматриваем.
        preserve = set(domain["depends"])
        preserve.update(r["followup"] for r in graph.get("research", [])
                        if r["decision"] == domain["decision"] and "followup" in r)
        for parent in domain["depends"]:
            invalidate(graph, parent, preserve=preserve)
    entries = graph.setdefault("research", [])
    report.update(grant, entry=len(entries) + 1, domain=key, decision=domain["decision"],
                  topic=domain["topic"], statement=domain["statement"], depends=domain["depends"])
    if "followup" in report:
        nodes[report["followup"]]["clarify"] = report["entry"]
    entries.append(report)
    unresolved = report["verdict"] in ("inconclusive", "conflict")
    domain.update(status="research" if unresolved else "reviewed",
                  report=dict(grant, entry=report["entry"], finding=report["finding"]), questions=questions)


def amend(graph, change, rules, task):
    op = required(change, "op")
    nodes = graph["nodes"]
    if op == "profile":
        name = required(change, "name")
        if name not in graph["profiles"]:
            add_areas(rules, name, read_profile(name).get("areas"))
            graph["profiles"].append(name)
        return
    if op == "area":
        name = required(change, "name")
        if not KEY.fullmatch(name) or any(name in fields for fields in rules.values()):
            raise ValueError(f"Недопустимое или повторное имя области — {name}.")
        areas = graph.setdefault("custom_areas", {})
        areas[name] = required(change, "description")
        rules["task"] = areas
        return

    key = required(change, "id")
    if not KEY.fullmatch(key):
        raise ValueError("Недопустимый номер вопроса.")
    if op in ("domain", "staffing", "expert"):
        assess_domain(graph, key, change, task)
        return
    if op == "wrap":
        wrap_branch(graph, key, change)
        return
    if op == "open":
        if key in nodes:
            raise ValueError(f"Вопрос {key} уже существует.")
        node = {k: required(change, k) for k in ("question", "decision", "impact", "risk", "owner", "when")}
        if node["owner"] not in ("customer", "project") and not ROLE.fullmatch(node["owner"]):
            raise ValueError("Укажите заказчика, проект или профиль JEBIGA.")
        node.update(status="open", areas=strings(change, "areas"), depends=strings(change, "depends"))
        if key in node["depends"] or set(node["depends"]) - nodes.keys():
            raise ValueError("Укажите существующие исходные вопросы.")
        areas = {k for fields in rules.values() for k in fields}
        if set(node["areas"]) - areas:
            raise ValueError("Область отсутствует в выбранной методике.")
        branch = graph.get("branch")
        if branch and node["owner"] == "customer" and any(
            nodes[parent].get("more") and nodes[parent].get("branch") == branch["topic"]
            for parent in node["depends"]
        ):
            node["branch"] = branch["topic"]
            branch["questions"].append(key)
        nodes[key] = node
        return

    if key not in nodes:
        raise ValueError(f"Неизвестный вопрос {key}.")
    node = nodes[key]
    if node.get("kind") == "wrap":
        record_wrap(graph, key, change)
        return
    if "clarify" in node:
        if op in ("delegate", "defer", "withdraw") or (op == "answer" and graph["pending"] != key):
            raise ValueError("Сначала задайте вопрос повторного интервью и дождитесь решения заказчика.")
    if op == "ask":
        if graph["pending"] or node["status"] != "open" or node["owner"] != "customer":
            raise ValueError("Можно задать только один открытый вопрос заказчику.")
        words = question_words(node["question"])
        for other, previous in nodes.items():
            if other != key and previous["status"] == "closed" and question_words(previous["question"]) == words:
                raise ValueError(f"Проверьте ответ на {other}. Уточните только новое условие.")
        node["review_check"] = techniques.check(graph, node, change.get("review"), techniques.catalog())
        check = node["review_check"]
        if task is not None and "step" in check:
            check["grant"] = json.loads(project_command(task, "method", "grant", check["technique"],
                                                        required(check, "work")))
        start_question(graph, key, change)
    elif op == "withdraw":
        if graph["pending"] != key:
            raise ValueError("Снять можно только вопрос, который ожидает ответа.")
        role = required(change, "owner")
        if not ROLE.fullmatch(role):
            raise ValueError("Укажите, кто должен переработать вопрос.")
        node.update(status="deferred", owner=role, feedback=required(change, "feedback"),
                    reason=required(change, "reason"), when=required(change, "when"))
        graph["pending"] = None
        graph["withdrawn"] = graph.get("withdrawn", 0) + 1
        invalidate(graph, key)
    elif op == "answer":
        if graph["pending"] == key:
            if required(change, "source") != "customer":
                raise ValueError("Ожидается ответ заказчика.")
            graph["pending"] = None
            graph["rounds"] += 1
        elif node["owner"] == "customer" and required(change, "source") != "customer":
            raise ValueError("Решение заказчика требует его ответа.")
        answer = required(change, "answer")
        result = required(change, "result")
        settled = techniques.focus_keys(change.get("settles", []))
        if "review_check" in node:
            settled = sorted({*settled, node["review_check"]["focus"]})
        signals = change.get("signals", [])
        suggestions = techniques.recommend(techniques.catalog(), signals) if signals != [] else {}
        if node.get("result") != result or node.get("answer") != answer or node.get("settles", []) != settled:
            invalidate(graph, key)
        node.update(settles=settled, suggestions=suggestions)
        node.update(answer=answer, result=result, source=required(change, "source"), status="closed")
        if "clarify" in node:
            graph["research"][node["clarify"] - 1]["resolution"] = result
        node.pop("review", None)
    elif op == "link":
        parent = required(change, "parent")
        if parent not in nodes or parent == key or parent in node["depends"]:
            raise ValueError("Проверьте направление или повтор связи.")
        node["depends"].append(parent)
        invalidate(graph, key, parent=parent)
    elif op in ("delegate", "defer", "reopen"):
        if graph["pending"] == key:
            raise ValueError("Сначала запишите полученный ответ.")
        if op == "delegate":
            role = required(change, "owner")
            if not ROLE.fullmatch(role):
                raise ValueError("Укажите профиль специалиста.")
            node["owner"] = role
        node["reason"] = required(change, "reason")
        node["when"] = required(change, "when")
        node["status"] = {"delegate": "delegated", "defer": "deferred", "reopen": "open"}[op]
        invalidate(graph, key)
    else:
        raise ValueError(f"Неизвестная операция {op}.")


def assess(graph, rules):
    areas = {k: v for fields in rules.values() for k, v in fields.items()}
    missing = dict(areas)
    blockers = []
    for k, node in graph["nodes"].items():
        if node["status"] == "closed":
            for area in node["areas"]:
                missing.pop(area, None)
        elif node["status"] == "deferred":
            # Отложенную работу разрешено передать дальше только с причиной и сроком.
            for area in set(node["areas"]) - rules["core"].keys():
                missing.pop(area, None)
        else:
            blockers.append(k)
    unchecked = {k for k, node in graph["nodes"].items()
                 if node["status"] == "closed" and node.get("kind") != "wrap"}
    pending = {}
    for key, domain in graph.get("domains", {}).items():
        if domain["status"] != "stale":
            unchecked.difference_update(domain["depends"])
        if domain["status"] not in ("covered", "reviewed"):
            pending[key] = domain["status"]
    return {"missing": missing, "blockers": blockers, "unassessed": sorted(unchecked),
            "domain_blockers": pending,
            "ready_for_draft": not (missing or blockers or unchecked or pending
                                    or graph["pending"] or graph.get("branch"))}


def apply(graph, batch, rules, *, localized=False, task=None):
    changes = batch.get("changes")
    if not isinstance(changes, list) or not changes:
        raise ValueError("Нужен непустой список changes.")
    asked = False
    addition = None
    for change in changes:
        if not isinstance(change, dict) or asked:
            raise ValueError("Операция ask или wrap должна завершать пакет.")
        if localized and change.get("op") == "wrap" and "question" not in change:
            raise ValueError("Для wrap передайте question и decision на языке заказчика.")
        amend(graph, change, rules, task)
        op = change["op"]
        asked = op in ("ask", "wrap")
        if op == "answer" and graph["nodes"][required(change, "id")].get("more"):
            addition = required(change, "id")
        elif addition and op == "open" and addition in change.get("depends", []):
            addition = None
    if addition:
        raise ValueError(f"Добавьте через open вопрос или решение со ссылкой на {addition} в depends.")


def encode(value):
    return json.dumps(value, ensure_ascii=False)


def diagram(state, *, localized=False):
    """Вывести связи решений для документа или сверки с аналитиком."""
    labels = {"open": "открыт", "closed": "закрыт", "delegated": "передан", "deferred": "отложен"}
    if localized:
        labels = {"open": "○", "closed": "✓", "delegated": "→", "deferred": "…"}
    lines = ["flowchart TD"]
    for key, node in state["nodes"].items():
        label = html.escape(" ".join(node["decision"].split()))
        status = labels[node["status"]]
        lines.append(f'    n_{key}["{key} · {label} ({status})"]')
    for key, node in state["nodes"].items():
        for parent in node["depends"]:
            lines.append(f'    n_{parent} --> n_{key}')
    for key, domain in state.get("domains", {}).items():
        label = html.escape(" ".join(domain["topic"].split()))
        marker = {"covered": "✓", "reviewed": "✓", "staffing": "?", "checking": "…",
                  "unavailable": "!", "stale": "↻"}[domain["status"]]
        lines.append(f'    d_{key}["{key} · {label} ({marker})"]')
        for parent in domain["depends"]:
            lines.append(f'    n_{parent} -.-> d_{key}')
        for question in domain.get("questions", []):
            lines.append(f'    d_{key} -.-> n_{question}')
    return "\n".join(lines)


def problem_document(data, number, graph, localized):
    """Сохранить формулировки аналитика на языке заказчика."""
    if not isinstance(data, dict):
        raise ValueError("Передайте описание проблемы в draft.")
    title = required(data, "title")
    paragraphs = [fact_checks.inline(required(data, key), graph)
                  for key in ("problem", "impact", "outcome", "scope", "details")]
    flow = data.get("flow")
    if not isinstance(flow, list) or len(flow) < 2 or not all(isinstance(s, str) and s.strip() for s in flow):
        raise ValueError("Укажите минимум два шага схемы в flow.")
    labels = [html.escape(" ".join(s.split())) for s in flow]
    chart = " --> ".join(f'p{i}["{label}"]' for i, label in enumerate(labels))
    return "\n\n".join([f"# {title} · v{number}", *paragraphs,
                        f"```mermaid\nflowchart TD\n    {chart}\n```",
                        fact_checks.render(graph, data, localized)]) + "\n"


def method_context(graph):
    basis = {k: v for k, v in graph.items() if k not in ("draft", "approval")}
    return hashlib.sha256(json.dumps(basis, sort_keys=True).encode()).hexdigest()


def reports(graph, task):
    results = {}
    for node in graph["nodes"].values():
        check = node.get("review_check", {})
        if task is None or node["status"] != "closed" or "step" not in check:
            continue
        name = check["technique"]
        if name not in results:
            results[name] = json.loads(project_command(task, "method", "check", name, "interview",
                                                       "--context", method_context(graph)))
        # При расширении профиля сотрудник получает новый допуск. Заключение
        # уже сверено с ним через method check. Сохраняем авторство вопросов.
        asked = check.get("grant", {})
        if any(results[name]["author"][key] != asked.get(key) for key in ("agent", "work")):
            raise ValueError("Проверьте допуск автора вопросов и отчёта методики.")
    return results


def document_matches(draft, task):
    if task is None:
        return True
    path = task / f'problem-v{draft["number"]}.md'
    for report in draft.get("reports", {}).values():
        for name, checksum in report["files"].items():
            try:
                if fact_checks.local_digest(task, name, report=True) != checksum:
                    return False
            except (OSError, ValueError):
                return False
    return not path.is_symlink() and path.is_file() and path.read_bytes() == draft["text"].encode("utf-8")


def review_status(graph, rules, current_method, task):
    status = assess(graph, rules)
    if not current_method:
        status.update(ready_for_draft=False, method_changed=True)
    changed = fact_checks.changed_files(graph, task)
    if task is not None:
        try:
            if refs := fact_checks.references(graph):
                project_command(task, "memory", "check", *refs)
        except ValueError as error:
            status.update(ready_for_draft=False, invalid_facts=str(error))
    if changed:
        status.update(ready_for_draft=False, sources_changed=changed)
    draft = graph.get("draft")
    matches = bool(draft and document_matches(draft, task))
    if draft and not matches:
        status["document_changed"] = True
    current = matches and status["ready_for_draft"] and not draft.get("stale") and not draft.get("feedback")
    if current:
        status["ready_for_draft"] = False
    accepted = graph.get("approval", {}).get("draft_version")
    status["approved"] = bool(current and accepted == draft["number"])
    status["ready_for_review"] = bool(current and not status["approved"])
    return status


def review(graph, batch, status, version, task, localized):
    last = graph.get("draft")
    if "draft" in batch:
        if not status["ready_for_draft"]:
            raise ValueError("Проверьте полноту интервью и состояние последней редакции.")
        number = last["number"] + 1 if last else 1
        text = problem_document(batch["draft"], number, graph, localized)
        basis = last["graph_version"] if last and not last.get("stale") else version
        draft = dict(number=number, graph_version=basis, file=f"problem-v{number}.md", text=text)
        if results := reports(graph, task):
            draft["reports"] = results
        if last:
            draft["revision_note"] = required(batch["draft"], "revision_note")
            if last.get("feedback") and last["text"] == problem_document(batch["draft"], last["number"], graph, localized):
                raise ValueError("Учтите замечания заказчика в тексте новой редакции.")
        if task is not None:
            # При повторе после сбоя допустим только тот же файл.
            if not document_matches(draft, task):
                with check_path(task / draft["file"]).open("xb") as f:
                    f.write(text.encode("utf-8"))
        graph["draft"] = draft
        graph.pop("approval", None)
        return

    number = batch.get("draft_version")
    if not last or type(number) is not int or number != last["number"]:
        raise ValueError("Укажите номер последней редакции в draft_version.")
    if "feedback" in batch:
        last.setdefault("feedback", []).append(required(batch, "feedback"))
        graph.pop("approval", None)
    elif status["ready_for_review"]:
        if reports(graph, task) != last.get("reports", {}):
            raise ValueError("Перепроверьте отчёты методик и подготовьте новую редакцию.")
        graph["approval"] = dict(version=version, draft_version=number, reply=required(batch, "approval"))
    else:
        raise ValueError("Сначала представьте актуальную редакцию описания проблемы.")


def run(db, batch=None, history=False, *, localized=False, task=None):
    with db:
        db.execute("CREATE TABLE IF NOT EXISTS revisions (version INTEGER PRIMARY KEY, method TEXT, changes TEXT, graph TEXT)")
        if history:
            return [{**json.loads(c), "version": v, "method": m}
                    for v, m, c in db.execute("SELECT version,method,changes FROM revisions ORDER BY version")]
        if batch is not None:
            db.execute("BEGIN IMMEDIATE")
        row = db.execute("SELECT version, method, graph FROM revisions ORDER BY version DESC LIMIT 1").fetchone()
        graph = json.loads(row[2]) if row else {"profiles": ["core"], "rounds": 0, "pending": None, "nodes": {}}
        rules, edition, guidance, files = method(graph)
        version, previous = row[:2] if row else (0, edition)
        if batch is not None:
            if not isinstance(batch, dict) or batch.get("version") != version:
                raise ValueError("Версия изменилась. Прочитайте граф снова.")
            if batch.get("method") != edition:
                raise ValueError("Сверьте актуальную методику и её версию.")
            if len(batch.keys() & {"changes", "draft", "feedback", "approval"}) != 1:
                raise ValueError("Запишите граф, черновик, замечания или согласие отдельным пакетом.")
            if "changes" in batch:
                graph.pop("approval", None)
                if "draft" in graph:
                    graph["draft"]["stale"] = True
                previous_profiles = graph["profiles"].copy()
                previous_methods = used_methods(graph)
                if previous != edition:
                    for domain in graph.get("domains", {}).values():
                        domain["status"] = "stale"
                apply(graph, batch, rules, localized=localized, task=task)
                if graph["profiles"] != previous_profiles or previous_methods != used_methods(graph):
                    rules, edition, guidance, files = method(graph)
            else:
                status = review_status(graph, rules, previous == edition, task)
                if previous != edition:
                    raise ValueError("Сначала сверьте граф с изменённой методикой.")
                review(graph, batch, status, version, task, localized)
            version += 1
            db.execute("INSERT INTO revisions VALUES (?,?,?,?)", (version, edition, encode(batch), encode(graph)))
            # Согласие и его отзыв должны быть видны модулю управления одновременно с редакцией графа.
            db.execute("CREATE TABLE IF NOT EXISTS handoff_files (path TEXT PRIMARY KEY, sha256 TEXT NOT NULL)")
            db.execute("DELETE FROM handoff_files")
            db.execute("CREATE TABLE IF NOT EXISTS handoff_refs (ref TEXT PRIMARY KEY)")
            db.execute("DELETE FROM handoff_refs")
            if "approval" in batch:
                db.executemany("INSERT INTO handoff_refs VALUES (?)", [(r,) for r in set(fact_checks.references(graph))])
                draft = graph["draft"]
                files.update(fact_checks.attachments(graph))
                for report in draft.get("reports", {}).values():
                    files.update(report["files"])
                files[draft["file"]] = hashlib.sha256(draft["text"].encode("utf-8")).hexdigest()
                db.executemany("INSERT INTO handoff_files VALUES (?,?)", files.items())
            previous = edition
        status = review_status(graph, rules, previous == edition, task)
        turns = graph["rounds"] + graph.get("withdrawn", 0)
        return dict(graph, **status, version=version, method=edition, guidance=guidance, turns=turns,
                    resolved=techniques.known(graph), techniques=used_methods(graph), method_context=method_context(graph),
                    checkpoint=bool(turns and turns % 12 == 0))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--task", help="Прочитать прежнюю задачу из текущего проекта без записи")
    parser.add_argument("command", choices=["show", "record", "history", "diagram", "profiles", "handoff", "staffing", "techniques", "start"],
                        nargs="?", default="show")
    parser.add_argument("--signal", help="Вид неопределённости для techniques")
    parser.add_argument("--offline", action="store_true", help="Для start пропустить загрузку страниц")
    args = parser.parse_args()
    if args.offline and args.command != "start":
        raise ValueError("Параметр --offline применим только к start.")
    if args.command == "techniques":
        library = techniques.catalog()
        if args.signal:
            matches = techniques.recommend(library, [args.signal])[args.signal]
            print(encode({name: library[name] for name in matches}))
        else:
            print(encode({name: {k: row[k] for k in ("signal", "use", "version")} for name, row in library.items()}))
        return
    if args.signal:
        raise ValueError("Укажите --signal только для techniques.")
    if args.task is not None:
        prefix = re.fullmatch(r"(JEBIGA|ADE)-[0-9]{3,}", args.task)
        if args.command in ("record", "staffing", "start") or not prefix:
            raise ValueError("Укажите номер прежней задачи и команду чтения.")
        root = ".jebiga" if prefix[1] == "JEBIGA" else ".ade"
        task = check_path(check_path(check_path(Path.cwd() / root) / "tasks") / args.task)
    elif ROOT.name == "team" and re.fullmatch(r"JEBIGA-[0-9]{3,}", ROOT.parent.name):
        task = ROOT.parent
    else:
        raise ValueError("Запустите инструмент из копии сценария в каталоге задачи.")
    if not check_path(task / "revision").is_file():
        raise ValueError("Проверьте каталог задачи.")
    if args.command == "profiles":
        print(encode(profile_catalog()))
        return
    if args.command == "start":
        sources = method_sources.refresh(task, offline=args.offline)
    language = check_path(task.parents[1] / "language")
    localized = language.is_file() and language.read_text(encoding="utf-8").strip().split("-")[0] != "ru"
    path = check_path(task / "interview.sqlite")
    batch = json.load(sys.stdin) if args.command == "record" else None
    db = (sqlite3.connect(path.as_uri() + "?mode=ro", uri=True)
          if args.task is not None else sqlite3.connect(path))
    try:
        state = run(db, batch, args.command == "history", localized=localized, task=task)
        if args.command == "start":
            state["source_review"] = {key: row["status"] for key, row in sources["sources"].items()
                                      if row["status"] != "current"}
            state["checked"] = sources.get("checked")
        if args.command == "staffing":
            requests = {k: d for k, d in state.get("domains", {}).items()
                        if d["status"] in ("staffing", "unavailable", "checking", "research")}
            if not requests or state.get("method_changed"):
                raise ValueError("Нет актуальных запросов на подбор. Проверьте show.")
            print(encode(dict(task=task.name, version=state["version"], work="CHECK_FACTS", requests=requests,
                              required={"fact_checking": 2},
                              service=project_command(task, "staff", "service"),
                              catalog=project_command(task, "list"))))
        elif args.command == "handoff":
            if not state["approved"]:
                raise ValueError("Нет согласованной актуальной редакции описания проблемы.")
            print(state["draft"]["text"], end="")
        else:
            print(diagram(state, localized=localized) if args.command == "diagram" else encode(state))
    finally:
        db.close()


if __name__ == "__main__":
    try:
        main()
    except (ValueError, OSError, sqlite3.Error, KeyError) as error:
        sys.exit(f"Ошибка интервью. {error}")
