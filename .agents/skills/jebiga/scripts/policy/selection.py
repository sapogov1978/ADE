"""Подбор сотрудников для группы работ. Подбор не выдаёт допуск."""

from collections import Counter
from types import SimpleNamespace
import json
import tomllib

import resources

from . import budget, comparison, experience, metering, qualification, shortlist, staffing, workplan


def alternative(state, employee, declarations, topics):
    """Сверить профиль сотрудника, результаты прошлых испытаний и доступные методики."""
    agent, role = employee["agent"], employee["role"]
    actor = state.candidates.get(agent)
    if not actor or actor.get("employee") != employee["digest"]:
        # Примеряем профиль без записи нового кандидата в журнал.
        actor = dict(employee=employee["digest"], employee_version=employee["version"],
                     id=None, basis=employee["basis"], **{k: employee[k] for k in
                     ("agent", "role", "runtime", "access", "availability", "cost")})
    report = state.assess(actor)
    gaps = dict(report["gaps"])
    skills = gaps.pop("competencies", {})
    if gaps:
        return {"blocked": gaps}
    if actor["id"] and any(report["evidence"].get(key, {}).get("outcome") == "fail" for key in skills):
        return {"blocked": {"trial": "Нужно обосновать повтор после неудачного испытания."}}
    identity = state.identity(role, agent)
    active = {skill for item in identity["methods"].values() for skill in item["develops"]}
    missing = {k: state.req.required[k] for k in skills
               if declarations.get(k, 0) < state.req.required[k] and k not in active}
    if missing:
        methods = {name: sorted(set(item.get("develops", [])) & missing.keys())
                   for name, (_, item) in topics.items() if role in item["instructions"]}
        return dict(blocked={"skills": missing}, training={k: v for k, v in methods.items() if v})
    cost = state.ledger.evaluation(state.task.name, state.work, actor["id"])
    return dict(role=role, member=report["member"], candidate=actor["id"], proven=report["eligible"],
                missing_proof=skills, cost=employee["cost"], availability=employee["availability"],
                preferred=report["score"], budget=cost, version=employee["version"])


def combinations(choices, peers, roster, ledger, plan=None):
    """Искать совместимый состав. Одно лицо может выполнять несколько совместимых работ."""
    order = sorted(choices, key=lambda w: (len(choices[w]), w))
    best, rank, prices, attempts = {}, None, {}, 0
    reasons = set()
    if not all(choices.values()):
        return {}, ["Нет кандидатов для части работ."]
    if len(order) > 100:
        raise ValueError("Подберите сотрудников для меньшей группы связанных заданий.")

    def search(selected, hires, spent):
        nonlocal best, rank, prices, attempts
        attempts += 1
        if attempts > 50000:
            raise ValueError("Слишком много сочетаний. Уточните требования или разделите независимые работы.")
        if len(selected) == len(order):
            rows = [choices[work][name] for work, name in selected.items()]
            score = (sum(not r["proven"] for r in rows), sum(r["budget"]["state"] == "incomplete" for r in rows),
                     len(hires), -sum(r["preferred"] for r in rows), len(set(selected.values())))
            if plan:
                score = comparison.objective(rows, plan) + score
            cheaper = (not plan and rank == score and not score[1] and spent != prices
                       and all(spent[u] <= prices[u] for u in ledger.limits))
            if rank is None or score < rank or cheaper:
                rank, best, prices = score, selected.copy(), spent
            return
        work = order[len(selected)]
        for agent, row in choices[work].items():
            if any(selected.get(other) == agent for other in peers[work]):
                reasons.add("Нужны независимые исполнители.")
                continue
            if plan:
                def conflict(peer):
                    other = choices[peer][selected[peer]]["comparison"]
                    return (plan["jobs"][work].get("distinct_provider") or plan["jobs"][peer].get("distinct_provider")) and (
                        row["comparison"]["provider"] == other["provider"])
                if any(conflict(peer) for peer in peers[work] if peer in selected):
                    reasons.add("Автору и проверяющему нужны разные поставщики.")
                    continue
                ceiling = budget.amount(plan["ceiling"])
                unit = plan["currency"].lower()
                if unit in ledger.limits:
                    ceiling = min(ceiling, ledger.available(unit))
                total_price = sum(budget.amount(choices[k][a]["comparison"]["upper"]) for k, a in selected.items())
                if total_price + budget.amount(row["comparison"]["upper"]) > ceiling:
                    reasons.add("Верхняя оценка расходов моделей превышает доступный лимит.")
                    continue
            pending = dict(hires)
            if not row["member"]:
                pending[agent] = row["role"]
            occupied = len(roster.people.keys() | pending.keys())
            occupied += len(roster.members.keys() - set(pending.values()) - {p["role"] for p in roster.people.values()})
            if occupied > roster.rules.get("max_members", occupied):
                reasons.add("Недостаточно мест в команде.")
                continue
            total = spent.copy()
            for unit in ledger.limits:
                if row["budget"]["state"] == "fits":
                    total[unit] += budget.amount(row["budget"]["totals"][unit]["high"])
            if any(total[u] > ledger.available(u) for u in ledger.limits):
                reasons.add("Общая верхняя оценка превышает свободный остаток. Сверьте резервы.")
                continue
            selected[work] = agent
            search(selected, pending, total)
            del selected[work]

    search({}, {}, Counter())
    return best, [] if best else sorted(reasons)


def match(api, repo, rev, state, team, args):
    task = state.task
    roster = staffing.Roster(task, team)
    roles, topics = api.current_catalog(repo, rev, task)
    if len(set(args.works)) != len(args.works):
        raise ValueError("Повтор задания в подборе.")
    excluded = {state.service, team.config.get("audit", {}).get("role")}
    raw = api.profiles(repo, task, rev, sorted(roles.keys() - excluded))
    declarations = {role: qualification.levels(tomllib.loads(source).get("capabilities", {}))
                    for role, source in raw.items()}
    events = metering.history(task)
    plan = workplan.current(state, events)
    if plan and set(args.works) != plan["versions"].keys():
        raise ValueError("Включите в подбор все работы плана — " + ", ".join(plan["order"]))
    eligible_roles = set()
    for work in args.works:
        state.select(work)
        eligible_roles.update(role for role, skills in declarations.items()
                              if state.req.profile.get("role", role) == role
                              and all(skills.get(k, 0) >= v for k, v in state.req.required.items()))
    virtual, profiles = comparison.discover(state, sorted(eligible_roles))
    groups = experience.inform(api, repo, state, profiles, eligible_roles)
    choices, peers, reports = {}, {}, {}
    limits = []
    for work in sorted(args.works):
        state.select(work)
        state.check_basis()
        if state.finished or team.config.get("audit", {}).get("work") == work:
            raise ValueError("Для подбора нужно открытое задание. Для аудитора используйте audit.")
        if state.ledger.work_reserve(task.name, work):
            raise ValueError("Для работы уже открыт резерв. Сверьте назначение через qualify status.")
        peers[work] = state.counterparts()
        req = state.req
        if any(key.startswith("required.") for key in req.errors):
            raise ValueError("Исправьте требования — " + str(req.errors))
        if req.profile.get("review_work") and req.profile["review_work"] not in args.works:
            raise ValueError("Включите в подбор задание проверки " + req.profile["review_work"])
        options, skipped = {}, {}
        current = None
        if state.admission:
            try:
                current = state.authorized()["agent"]
            except (ValueError, OSError):
                pass  # Устаревший допуск не удерживает место за прежним исполнителем.
        for agent, employee in sorted(state.directory.current.items()):
            role = employee["role"]
            if (role not in declarations or agent.casefold() == state.service.casefold()
                    or agent in virtual and (req.profile.get("role", role) != role
                        or any(declarations[role].get(k, 0) < v for k, v in req.required.items()))):
                continue
            try:
                candidate = alternative(state, employee, declarations[role], topics)
            except (ValueError, OSError) as error:
                skipped[agent] = {"blocked": str(error)}
                continue
            if "blocked" in candidate:
                skipped[agent] = candidate
            elif not candidate["member"] and roster.modes["recruitment"] == "fixed":
                skipped[agent] = {"blocked": "recruitment=fixed"}
            elif candidate["budget"]["state"] not in ("fits", "not_configured", "incomplete"):
                skipped[agent] = {"blocked": candidate["budget"]}
            else:
                if plan:
                    info = comparison.score(state, employee, events, plan)
                    candidate["comparison"] = info
                    if "blocked" in info:
                        skipped[agent] = dict(blocked=info["blocked"], comparison=info)
                        continue
                elif profiles:
                    skipped[agent] = dict(blocked="Для выбора моделей нужен план работ.",
                                          runtime=(employee["runtime"] or {}).get("name"), role=role)
                    continue
                if current and current != agent:
                    skipped[agent] = dict(blocked="Сначала пересмотрите действующий допуск.",
                                          comparison=candidate.get("comparison", {}))
                    continue
                options[agent] = candidate
        if plan:
            job = plan["plan"]["jobs"][work]
            measured = [r["comparison"] for r in (*options.values(), *skipped.values())
                        if "score" in r.get("comparison", {})]
            # Назначенный на парное задание участник больше недоступен. Его оценка остаётся в сравнении.
            for agent, row in skipped.items():
                blocked = row.get("blocked")
                if (not isinstance(blocked, dict) or "review_work" not in blocked
                        or blocked.keys() - {"review_work", "competencies"}):
                    continue
                info = comparison.score(state, state.directory.get(agent), events, plan)
                if "score" in info:
                    skipped[agent]["comparison"] = info
                    measured.append(info)
            if (len({(r["provider"], r["model"]) for r in measured}) < job.get("min_models", 2)
                    or len({r["provider"] for r in measured}) < job.get("min_providers", 1)):
                limits.append(work + " — недостаточно сопоставимых измерений разных моделей или поставщиков.")
        choices[work] = options
        suitable = [role for role, claims in declarations.items() if req.profile.get("role", role) == role
                    and all(claims.get(k, 0) >= v for k, v in req.required.items())]
        reports[work] = dict(result=req.profile["result"], revision=state.rev, requirements=req.report(),
                             admitted=current, independent_work=sorted(peers[work]),
                             roles=suitable, candidates=options, excluded=skipped)
    registry = resources.load(task.parents[1])
    if registry and registry["settings"]["access"] and not profiles:
        limits.append("Выбранные службы недоступны. Сверьте ошибки через runtime resources.")
    if profiles and not plan:
        limits.append("Ведущий должен задать зависимости, критерии и бюджет через staff plan.")
    chosen, reasons = ({}, limits) if limits else combinations(choices, peers, roster, state.ledger,
                                                               plan["plan"] if plan else None)
    register, recruit, estimates, wait, trials = [], {}, [], [], []
    for work, agent in chosen.items():
        row = choices[work][agent]
        if not row["candidate"]:
            register.append(work)
        if row["budget"]["state"] == "incomplete":
            estimates.append(work)
        if not row["member"]:
            if roster.has_open_request(row["role"]):
                wait.append(work)
            else:
                recruit.setdefault(agent, []).append(work)
        if not row["proven"]:
            trials.append(work)
    action = ("blocked" if not chosen else "candidate" if register else "estimate" if estimates
              else "recruitment" if recruit else "pending" if wait else "trial" if trials
              else "admitted" if all(r["admitted"] for r in reports.values()) else "compare")
    development = []
    if action == "blocked":
        for work, report in reports.items():
            # Подключение другой службы не устраняет реальный пробел в умениях.
            if report["candidates"] or any("comparison" in row or "runtime" in row
                                           for row in report["excluded"].values()):
                continue
            for agent, gap in report["excluded"].items():
                if agent not in roster.people or "training" not in gap:
                    continue
                available = gap["training"]
                missing = {k: v for k, v in gap["blocked"]["skills"].items()
                           if not any(k in skills for skills in available.values())}
                role = roster.people[agent]["role"]
                step = "train" if available else "develop"
                if roster.modes["training"] == "fixed":
                    step = "fixed"
                elif roster.has_open_request(role):
                    step = "pending"
                development.append(dict(work=work, employee=agent, role=role,
                                        existing=available, missing=missing, next=step))
    result = dict(action=action, selected=chosen, reasons=reasons, works=reports, modes=roster.modes,
                  development=development,
                  register=register, estimates=estimates, recruit=recruit, pending=wait, trials=trials)
    if registry:
        result["registry"] = resources.summary(registry)
        result["registry"]["updates"] = registry["changes"]
        result["registry"]["evidence"] = "runtime resources --benchmarks"
        result["registry"]["public_updates"] = registry["public_changes"][:30]
    result["model_knowledge"] = "runtime knowledge"
    result["profiles"] = profiles
    result["proposals"] = comparison.proposals(repo, task, reports, profiles, state.profiles,
                                                 roster.modes["recruitment"] != "fixed")
    if not profiles:
        result["model_gap"] = "Нет профилей моделей. Для сравнения подключите разрешённые среды через runtime add."
    if plan:
        conflict = not chosen and not limits and all(choices.values())
        sources = resources.model_knowledge.sources(task.parents[1]) if any(
            "matches" in e["suite"] for e in events if e["kind"] == "suite") else {}
        for work, report in reports.items():
            shortlist.build(work, report, profiles, groups, events, plan["plan"], bool(chosen), conflict=conflict,
                            sources=sources, errors=(registry or {}).get("errors"))
        comparison.describe_choice(result, plan, virtual)
        result["evidence_version"] = len(events)
    result["revision"] = qualification.digest([task.name, state.service, state.log, roster.log, state.directory.log,
                                              state.ledger.events, result])
    if args.apply is None:
        return result
    if args.apply != result["revision"]:
        raise ValueError("Условия подбора изменились. Повторите staff match.")
    if action == "candidate":
        for agent in result.get("register_profiles", []):
            item = virtual[agent]
            del state.directory.current[agent]
            state.directory.current[agent] = state.directory.run(SimpleNamespace(action="register", agent=agent, role=item["role"],
                                runtime=item["runtime"]["name"], access=[], availability=None, cost=None,
                                basis="Подбор " + args.apply))
        for work in register:
            state.select(work)
            state.candidate(SimpleNamespace(agent=chosen[work], role=None, runtime=None, access=[],
                                            cost=None, availability=None, basis="Подбор " + args.issuer + " " + args.apply))
        path, rows = task / "qualifications.json", state.log
        if result.get("register_profiles"):
            api.write_atomic(state.directory.path, json.dumps(state.directory.log, ensure_ascii=False, indent=2) + "\n")
    elif action == "recruitment":
        result["requests"] = []
        applied = set()
        for agent, works in recruit.items():
            profile = state.directory.check(agent)
            role = profile["role"]
            if roster.has_open_request(role):
                continue  # При approval служба обрабатывает заявки одной роли по очереди.
            number, item = roster.propose(roles, None, change="recruitment", role=role, employee=agent,
                                          profile=profile, stage=", ".join(works),
                                          goal=" ".join(reports[w]["result"] for w in works),
                                          reason="Подбор " + args.issuer + " " + args.apply)
            result["requests"].append(dict(number=number, employee=agent, status=item["status"]))
            if item["status"] == "applied":
                applied.add(role)
        api.add_roles(repo, task, rev, sorted(applied), quiet=True)
        path, rows = roster.path, roster.log
    elif plan and chosen and action in ("compare", "admitted", "trial", "estimate"):
        path = None
    else:
        raise ValueError("Нет кадровых действий для записи. Следующий шаг — " + action)
    if path:
        api.write_atomic(path, json.dumps(rows, ensure_ascii=False, indent=2) + "\n")
    if plan:
        metering.record(task, "selection", args.issuer, plan_id=plan["id"], **result)
    return result


def concise(report, limit=4):
    """Ограничить только вывод для чата. Поиск и контрольная сумма охватывают весь состав."""
    if len(report.get("profiles", {})) <= 12:
        return report
    selected = set(report["selected"].values())
    summary = dict(report, full="staff match --full", works={}, profiles={},
                   profiles_total=len(report["profiles"]))
    if "registry" in report:
        summary["registry"] = {k: v for k, v in report["registry"].items()
                               if k not in ("updates", "public_updates")}
    for key, work in report["works"].items():
        row = summary["works"][key] = dict(work)
        screening = work.get("screening", {})
        queue = [r["agent"] for r in screening.get("queue", [])]
        if screening:
            row["screening"] = dict(screening, queue=screening["queue"][:limit], total=len(queue))
        for section in ("excluded", "candidates"):
            rows = work[section]
            visible = [agent for agent in rows if agent in selected]
            first = queue if section == "excluded" else []
            for agent in dict.fromkeys([*first, *sorted(rows)]):
                if len(visible) >= limit:
                    break
                if agent not in selected:
                    visible.append(agent)
            row[section] = {a: rows[a] for a in visible}
            row[section + "_total"] = len(rows)
            for name in visible:
                data = rows[name]
                profile = data.get("comparison", {}).get("runtime", data.get("runtime"))
                if profile in report["profiles"]:
                    summary["profiles"][profile] = report["profiles"][profile]
        row["needs"] = dict(Counter(r["comparison"]["next"] for r in work["excluded"].values()
                                    if "next" in r.get("comparison", {})))
        if "reasons" in row:
            row["reasons"] = row["reasons"][:limit]
    return summary
