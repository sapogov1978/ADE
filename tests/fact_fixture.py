"""Данные для испытания установленной службы проверки фактов."""

import json


def admit(case, decision, review=False, request=1, level=None):
    work, agent, role = (("REVIEW_FACTS", "critic", "jebiga_research_reviewer") if review
                         else ("CHECK_FACTS", "inspector", "jebiga_fact_checker"))
    level = level or (3 if review else 2)
    case.employee(agent, role)
    case.propose("recruitment", role, "--employee", agent)
    case.staff("approve", str(request), "--decision", "Проверить данные о входе")
    profile = case.first / (work + ".toml")
    profile.write_text(f'''task = "{work}"
decision = "{decision}"
result = "Проверить показания о проходе группы"
[required]
fact_checking = {level}
apply_counterevidence = {level}
[reasons]
fact_checking = "Сверить источники"
apply_counterevidence = "Найти исключения"
''')
    q = (case.cli, "qualify", case.first.name)
    case.run_cli(*q, "define", profile, "--catalog", case.first / "team/methods/qualification/competencies.toml",
                 "--method", "counterevidence")
    case.run_cli(*q, "candidate", work, agent, "--basis", "Проверить документы")
    case.issue(work, agent, "Найдите исключения в журнале осмотра.")
    proof = agent + "-proof.md"
    (case.first / proof).write_text("Нашёл пропуск в двух копиях одного документа.")
    for skill in ("fact_checking", "apply_counterevidence"):
        case.run_cli(*q, "record", work, agent, skill, str(level), "pass", "--observed", "Выявил копии",
                     "--reviewer", "jebiga_staffing", "--proof", proof)
    case.run_cli(*q, "admit", work, agent, "--reason", "Проверены источники и опровержения")


def fact(case, action, data, base, key="entry", fail=False):
    if action == "open" and not (case.first / "question.md").exists():
        (case.first / "question.md").write_text("Сверить запись журнала. Речь о наблюдении за проходом.")
    path = case.home / "input.json"
    path.write_text(json.dumps(data))
    result = case.run_cli(case.cli, "fact", case.first.name, action, key, path, "--base", str(base), fail=fail)
    return result if fail else json.loads(result)


def claim(decision="R1", **changes):
    return dict(dict(statement="Все посетители входят через главный вход.", decision=decision, impact="Граница наблюдения",
                     risk="medium", scope="Выставка в январе", method="counterevidence", conditions={
                         "testable_claim": dict(status="confirmed", source="question.md", quote="Сверить запись журнала."),
                         "preference": dict(status="absent", source="question.md", quote="Речь о наблюдении за проходом.")
                     }), **changes)


def finding(case):
    evidence = case.first / "evidence"
    evidence.mkdir(exist_ok=True)
    plan = "Вход B предназначен для групп."
    journal = "Группа прошла через вход B."
    (evidence / "plan.md").write_text(plan)
    (evidence / "register.md").write_text("Журнал за январь\n" + journal)
    sources = [dict(title="План выставки", link="evidence/plan.md", locator="Вход B",
                    origin="Проектировщик", snapshot="evidence/plan.md", quote=plan, stance="context",
                    reason="Обозначение входа не доказывает проход."),
               dict(title="Журнал входа", link="https://records.example.edu/visits", locator="Таблица 1",
                    origin="Пост охраны", snapshot="evidence/register.md", quote=journal, stance="refutes",
                    reason="Есть проход в обход главного входа.")]
    for row in sources:
        row.update(checked="2025-01-02", valid_until="2099-01-01")
    return dict(work="CHECK_FACTS", finding="Есть отдельный вход для групп", effect="Проверить оба входа",
                verdict="refuted", confidence="high", grounds="Есть запись о проходе.", limits="Одна смена",
                search="Проверил все записи за январь", sources=sources,
                steps=dict(falsify="Нужен проход вне главного входа", search="Проверил журнал и план",
                           classify="План даёт контекст, журнал фиксирует проход", decide="Исключение найдено"))


def review(submitted):
    return dict(work="REVIEW_FACTS", decision="approve", revision=submitted["revision"], verdict="refuted",
                stances=["context", "refutes"], reason="Вход B не главный.", countercheck="Проверил обозначения входов.")
