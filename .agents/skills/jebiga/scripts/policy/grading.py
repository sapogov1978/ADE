"""Кадровая служба проверяет открытые ответы по заранее закреплённым критериям."""

import runtime

from . import metering, workplan
from .qualification import IDENT, digest, text


def validate(criteria):
    if not isinstance(criteria, dict) or not 1 <= len(criteria) <= 20:
        raise ValueError("Задайте от 1 до 20 критериев для каждого открытого ответа.")
    for key, value in criteria.items():
        text(key, "criterion", IDENT)
        text(value, "criterion")
    if len(set(v.strip() for v in criteria.values())) != len(criteria):
        raise ValueError("Критерии должны различаться.")


def pending(events, key):
    return next((e for e in reversed(events) if e["kind"] == "awaiting_grade"
                 and e["fingerprint"] == key and e["expires"] >= runtime.now()[:10]), None)


def grade(state, args, report, events):
    from . import comparison
    state.select(args.work)
    info = report["works"][args.work]["excluded"].get(args.agent, {}).get("comparison", {})
    if info.get("next") != "grade" or args.agent == args.issuer or info["role"] == args.issuer:
        raise ValueError("Нет актуальных открытых ответов для независимой оценки.")
    event = pending(events, info["fingerprint"])
    comparison.validate_evidence(state.task, event)
    suite = workplan.latest(events, "suite", args.work)["suite"]
    cases = {row["id"]: row for row in suite["cases"]}
    entries = {}
    for sample in event["runs"]:
        case = cases[sample["case"]]
        receipt = metering.load(runtime.receipt_path(state.task, sample["id"]))
        if receipt["status"] != "completed" or receipt["binding"]["fingerprint"] != info["fingerprint"]:
            raise ValueError("Проверьте связь ответа с испытанием.")
        entries[sample["id"]] = dict(case=sample["case"], attempt=sample["attempt"],
                                      input=case["input"], rubric=case["rubric"], answer=receipt["result"])
    revision = digest([event["digest"], info["fingerprint"], args.work, args.agent, args.issuer])
    if not args.file:
        return dict(revision=revision, instructions=suite["instructions"], responses=entries)
    data = metering.load(args.file)
    metering.fields(data, ("revision", "reviews"))
    if data["revision"] != revision:
        raise ValueError("Ответы или условия проверки изменились.")
    metering.fields(data["reviews"], entries)
    rows = []
    for sample in event["runs"]:
        entry = entries[sample["id"]]
        marks = data["reviews"][sample["id"]]
        metering.fields(marks, entry["rubric"])
        for mark in marks.values():
            metering.fields(mark, ("pass", "reason"), ("quote",))
            text(mark["reason"], "reason")
            if type(mark["pass"]) is not bool:
                raise ValueError("Для каждого критерия укажите true или false.")
            if mark["pass"] or "quote" in mark:
                quote = text(mark.get("quote"), "quote")
                if quote not in entry["answer"]:
                    raise ValueError("Указанный фрагмент отсутствует в ответе.")
        rows.append(dict(sample, passed=all(value["pass"] for value in marks.values())))
    return metering.record(state.task, "comparison", args.issuer, work=args.work, fingerprint=info["fingerprint"],
                           plan_id=report["plan"]["id"], preview=event["preview"], runs=rows, assessed=event["id"],
                           reviews=data["reviews"], expires=event["expires"])
