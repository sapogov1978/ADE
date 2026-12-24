"""Сопоставить выбор службы до испытания с первой приёмкой конкретной работы."""

from collections import Counter
from fractions import Fraction
import json

import teams

from . import budget, governance, verification
from .qualification import IDENT, digest, proof, text


def criteria(state):
    if any(k.startswith("required.") for k in state.req.errors):
        raise ValueError("Для сравнения нужно исправить обязательные требования.")
    return {k: digest(state.req.expand(k, v)[2]) for k, v in state.req.required.items()}


def plan(state, team, args):
    if not args.plan and args.cohort is None:
        return None
    if not args.plan or not args.cohort:
        raise ValueError("Для наблюдения укажите вместе --plan и --cohort.")
    state.check_basis()
    cohort = text(args.cohort, "cohort", IDENT)
    data = json.loads(teams.checked(args.plan).read_text(encoding="utf-8"))
    if not isinstance(data, dict) or args.work not in data:
        raise ValueError("В плане нет наблюдений для " + args.work)
    track = {args.work: data[args.work]}
    files = verification.facts(state.task, track)
    verification.equations(track)
    methods = governance.catalog(team.files, domain="staffing")
    selection = governance.assess(methods, track, final=True)[args.work]
    chosen = {k: dict(version=methods[k]["version"], digest=digest(methods[k]))
              for k in sorted(selection["choice"])}
    # Не смешиваем работы с разными критериями даже при одинаковом названии группы.
    return dict(cohort=cohort, criteria=criteria(state), methods=chosen, files=files, track=track[args.work],
                prediction="accepted_first_time")


def check_plan(state, methods, issue):
    evaluation = issue["evaluation"]
    if issue["issuer"] != state.service or state.profiles[issue["work"]]["revision"] != issue["revision"]:
        raise ValueError("Изменилась служба или редакция работы.")
    state.check_basis()
    for name, version in evaluation["methods"].items():
        if name not in methods or digest(methods[name]) != version["digest"]:
            raise ValueError("Изменилась методика " + name)
    for name, checksum in evaluation["files"].items():
        if proof(state.task, name) != checksum:
            raise ValueError("Изменилось основание выбора методики.")
    if proof(state.task, issue["case"]) != issue["checksum"]:
        raise ValueError("Изменился контрольный пример.")


def evidence(state, grant):
    checks = [state.log[i - 1] for i in grant["evidence"].values()]
    issues = {row.get("issue") for row in checks}
    if len(issues) != 1 or any(row["action"] != "record" or row["outcome"] != "pass" for row in checks):
        raise ValueError("Для допуска нет единого подтверждённого испытания.")
    issue = next((r for r in state.log if r["action"] == "issue" and r["digest"] in issues), None)
    if not issue or not issue.get("evaluation") or issue["binding"]["candidate"] != grant["candidate"]:
        raise ValueError("При выдаче испытания не фиксировали план этого кандидата.")
    return issue, checks


def record(state, team, args):
    grant = state.authorized()
    if grant["id"] != args.admission:
        raise ValueError("Укажите действующий допуск к этой работе.")
    issue, checks = evidence(state, grant)
    check_plan(state, governance.catalog(team.files, domain="staffing"), issue)
    if any(r["action"] == "outcome" and r["issue"] == issue["digest"] for r in state.log):
        raise ValueError("Первая приёмка уже зарегистрирована. Повторный допуск не меняет её.")
    reviewer = state.directory.check(text(args.reviewer, "reviewer", IDENT))
    if (reviewer["agent"].casefold() in {grant["agent"].casefold(), state.service.casefold()}
            or reviewer["role"] == state.service):
        raise ValueError("Оценку результата даёт независимый проверяющий.")
    peer = state.req.profile.get("review_work")
    peer_grant = None
    if peer:
        state.select(peer)
        state.check_basis()
        peer_grant = state.authorized()
        state.select(args.work)
        if peer_grant["agent"] != reviewer["agent"]:
            raise ValueError("Нужен проверяющий с допуском к " + peer)
    if args.verdict == "accepted":
        if args.cause or args.result or not state.finished or state.finished["admission"] != grant["id"]:
            raise ValueError("Для принятого результата нужен qualify finish по этому допуску без --result и --cause.")
        result = state.finished["proof"]
        if proof(state.task, result) != state.finished["checksum"]:
            raise ValueError("Изменился принятый результат.")
        if peer:
            state.verified_peer(state.finished, peer)
    else:
        if state.finished:
            raise ValueError("Оформите возврат или отказ до завершения работы.")
        result = text(args.result, "result")
    checksum = proof(state.task, result)
    receipt = proof(state.task, args.proof)
    excluded = {issue["checksum"], *(r["checksum"] for r in checks)}
    if checksum == receipt or excluded.intersection((checksum, receipt)):
        raise ValueError("Отделите испытание, рабочий результат и протокол приёмки.")
    quote = text(args.quote, "quote")
    if quote not in teams.read_file(state.task, args.proof):
        raise ValueError("В протоколе приёмки нет приведённой цитаты.")
    verification.equations(quote)
    return state.event("outcome", args.work, revision=state.rev, admission=grant["id"], grant=grant["digest"],
                       issue=issue["digest"], issuer=state.service, verdict=args.verdict,
                       cause=args.cause or ("unknown" if args.verdict != "accepted" else None),
                       reviewer=reviewer["agent"], reviewer_profile=reviewer["digest"],
                       peer=peer_grant["digest"] if peer_grant else None, result=result, result_checksum=checksum,
                       proof=args.proof, checksum=receipt, quote=quote)


def expenses(ledger, task):
    """Учесть только фактические списания по резервам trial.НОМЕР_КАНДИДАТА."""
    reservations = {}
    costs = {}
    for row in ledger.events:
        if row["action"] == "overhead" and row["task"] == task and row["label"].startswith("trial."):
            reservations[row["id"]] = row["label"]
        if row["action"] == "spend" and row["reservation"] in reservations:
            costs.setdefault(reservations[row["reservation"]], []).append(row["actual"])
    opened = {label for key, label in reservations.items() if key in ledger.active}
    return costs, opened


def totals(entries):
    sums = Counter()
    for entry in entries:
        for unit, value in entry.items():
            sums[unit] += budget.amount(value)
    result = {unit: budget.display(value) for unit, value in sums.items()}
    for unit, value in result.items():
        if Fraction(value) != sum(Fraction(entry.get(unit, 0)) for entry in entries):
            raise ValueError("Независимый пересчёт расходов не совпал.")
    return result


def status(state, issue, outcome, records, statuses):
    # Источником результата испытания служат оценки кадровой службы по обязательным умениям.
    latest = {r["skill"]: r for r in records if r["skill"] in state.req.required}
    for row in latest.values():
        if proof(state.task, row["proof"]) != row["checksum"]:
            raise ValueError("Изменился протокол испытания.")
    if not outcome:
        if any(r["outcome"] == "fail" for r in latest.values()):
            return "trial_failed"
        if not all(k in latest and latest[k]["level"] >= level for k, level in state.req.required.items()):
            return "incomplete"
        if not state.admission or state.admission["candidate"] != issue["binding"]["candidate"]:
            return "without_admission"
    grant = state.authorized()
    linked, _ = evidence(state, grant)
    if linked["digest"] != issue["digest"]:
        if outcome:
            raise ValueError("Допуск относится к другому испытанию.")
        return "without_admission"
    if not outcome:
        return "pending"
    if (outcome["grant"] != grant["digest"] or outcome["admission"] != grant["id"]
            or statuses[state.work]["status"] == "blocked"):
        raise ValueError("Основания приёмки утратили силу.")
    state.directory.check(outcome["reviewer"], outcome["reviewer_profile"])
    if outcome["peer"]:
        work = state.req.profile["review_work"]
        peer = state.current_grant(work)
        if not peer or peer["digest"] != outcome["peer"] or statuses[work]["status"] == "blocked":
            raise ValueError("Изменилась независимая проверка.")
    if outcome["verdict"] == "accepted" and (not state.finished
                                             or state.finished["checksum"] != outcome["result_checksum"]):
        raise ValueError("Нет связанного принятого результата.")
    if (proof(state.task, outcome["proof"]) != outcome["checksum"]
            or proof(state.task, outcome["result"]) != outcome["result_checksum"]):
        raise ValueError("Изменился результат или протокол приёмки.")
    return outcome["verdict"]


def observations(state, methods):
    issues = [r for r in state.log if r["action"] == "issue"]
    attempts = Counter(i["binding"]["candidate"] for i in issues)
    costs, opened = expenses(state.ledger, state.task.name)
    records, outcomes = {}, {}
    for event in state.log:
        if event["action"] == "record":
            records.setdefault(event["issue"], []).append(event)
        elif event["action"] == "outcome":
            outcomes[event["issue"]] = event
    statuses = {s["work"]: s for s in state.status()}
    for issue in issues:
        info = issue.get("evaluation")
        if not info:
            continue
        actor = state.log[issue["binding"]["candidate"] - 1]
        runtime = actor.get("runtime")
        config = digest([actor["role"], issue["binding"]["role_version"], issue["binding"]["methods"],
                         runtime or actor.get("employee") or issue["agent"], actor["access"]])
        group = dict(cohort=info["cohort"], methods=info["methods"], criteria=info["criteria"], configuration=config)
        observation = dict(task=state.task.name, work=issue["work"], issue=issue["id"], agent=issue["agent"],
                           revision=issue["revision"], group=digest(group), costs=None, issuance=issue["digest"])
        outcome = outcomes.get(issue["digest"])
        try:
            state.select(issue["work"])
            check_plan(state, methods, issue)
            observation["status"] = status(state, issue, outcome, records.get(issue["digest"], []), statuses)
            if outcome:
                observation.update(outcome=outcome["id"], cause=outcome["cause"], proof=outcome["proof"],
                                   receipt=outcome["digest"], admission=outcome["admission"])
            label = "trial." + str(actor["id"])
            if attempts[actor["id"]] == 1 and label in costs and label not in opened:
                observation["costs"] = totals(costs[label])
        except (ValueError, OSError) as error:
            observation.update(status="stale", reason=str(error))
        yield group, observation


def require_acceptance(state, team):
    """Закрытие задачи требует протоколов по фактически использованным испытаниям."""
    tracked = {e["digest"] for e in state.log if e["action"] == "issue" and e.get("evaluation")}
    if not tracked:
        return
    methods = governance.catalog(team.files, domain="staffing")
    cases = {row["issuance"]: row for _, row in observations(state, methods)}
    for work in state.profiles:
        state.select(work)
        if not state.admission or state.withdrawal:
            continue
        refs = {state.log[i - 1].get("issue") for i in state.admission["evidence"].values()}
        if not refs.intersection(tracked):
            continue
        issue, _ = evidence(state, state.admission)
        row = cases[issue["digest"]]
        if row["status"] not in ("accepted", "rework"):
            raise ValueError(f"Для {work} нужна действующая приёмка staff outcome. " + row.get("reason", row["status"]))
        if row["status"] == "rework":
            original = state.log[row["outcome"] - 1]
            if (state.finished["checksum"] == original["result_checksum"]
                    or not state.finished.get("verification")):
                raise ValueError(f"Для {work} нужны исправления и независимая проверка.")


def summarize(group, rows):
    counts = Counter(r["status"] for r in rows)
    observed = counts["accepted"] + counts["rework"] + counts["failed"]
    accepted = counts["accepted"]
    rate = f"{accepted}/{observed}" if observed else None
    complete = [r for r in rows if r["status"] in ("accepted", "rework", "failed")]
    if len(complete) != observed or sum(r["status"] == "accepted" for r in complete) != accepted:
        raise ValueError("Проверьте число приёмок и принятых результатов.")
    costs = [r["costs"] for r in rows if r["costs"] is not None]
    causes = Counter(r["cause"] for r in complete if r.get("cause"))
    actions = []
    if counts["rework"] or counts["failed"]:
        actions.append("Сверьте причины расхождения с протоколом испытания.")
    if causes["skill"]:
        actions.append("Проверьте пропущенное умение на новом скрытом примере.")
    if causes["input"] or causes["tools"]:
        actions.append("Воспроизведите работу с исправными входными данными и инструментами.")
    if causes["criteria"] or causes["review"]:
        actions.append("Сравните версии критериев и запросите независимую оценку спорного примера.")
    if counts["stale"]:
        actions.append("Перепроверьте изменившиеся основания.")
    if not observed:
        actions.append("Для вывода о качестве отбора нужны результаты первой приёмки.")
    return dict(**group, counts=dict(counts), observed=observed, first_pass=rate, causes=dict(causes),
                trial_costs=totals(costs) if costs else None, trials_with_cost=len(costs), actions=actions)


def collect(api, repo, registry, task, issuer, project):
    ledger = budget.Ledger(api.STATE)
    paths = [task] if not project else sorted(task.parent.glob("JEBIGA-*"))
    rows, groups, untracked = [], {}, 0
    for folder in paths:
        if not api.TASK.fullmatch(folder.name):
            continue
        current, rev = api.open_task(folder.name)
        with api.assignment_lock(current):
            team = teams.snapshot(current)
            if not team or team.config.get("staffing", {}).get("service") != issuer:
                continue
            state = registry(repo, current, rev, ledger)
            issues = [r for r in state.log if r["action"] == "issue"]
            untracked += sum("evaluation" not in r for r in issues)
            if not any("evaluation" in r for r in issues):
                continue
            methods = governance.catalog(team.files, domain="staffing")
            for group, row in observations(state, methods):
                rows.append(row)
                groups.setdefault(row["group"], (group, []))[1].append(row)
    return dict(untracked=untracked, observations=rows,
                groups={key: summarize(*value) for key, value in groups.items()})


def feedback(api, repo, registry, task, rev, args, methods, assessment):
    """Предыдущие наблюдения служат подсказкой. Они не заменяют проверку условий."""
    cohort = text(args.cohort, "cohort", IDENT)
    history = collect(api, repo, registry, task, args.issuer, True)
    state = registry(repo, task, rev)
    for work, row in assessment.items():
        row["feedback"] = []
        if work not in state.profiles:
            continue
        state.select(work)
        state.check_basis()
        required = criteria(state)
        for group in history["groups"].values():
            if group["cohort"] != cohort or group["criteria"] != required:
                continue
            if not all(k in row["options"] and digest(methods[k]) == v["digest"]
                       for k, v in group["methods"].items()):
                continue
            row["feedback"].append({k: group[k] for k in ("methods", "configuration", "actions", "causes")})


def report(api, repo, registry, task, args):
    data = collect(api, repo, registry, task, args.issuer, args.project)
    if args.for_review or args.review:
        data["verification"] = verification.confirm(api.STATE, args, data, data["groups"])
    else:
        data["verification"] = None
    return data
