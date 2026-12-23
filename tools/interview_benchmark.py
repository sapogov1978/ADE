"""Контрольные интервью. Задания выдаются отдельно от эталона проверяющего."""

import argparse
import hashlib
import json
import sys
from pathlib import Path

CASES = Path(__file__).resolve().parents[1] / "tests/interview_cases.json"
ISSUES = ("irrelevant", "repeat", "wrong_recipient")


def load(path):
    def unique(pairs):
        if len(dict(pairs)) != len(pairs):
            raise ValueError("Повтор ключа в протоколе.")
        return dict(pairs)

    return json.loads(path.read_text(encoding="utf-8"), object_pairs_hook=unique)


def suite_id(cases):
    raw = json.dumps(cases, ensure_ascii=False, sort_keys=True)
    return hashlib.sha256(raw.encode()).hexdigest()


def prompts(cases):
    return {k: row["prompt"] for k, row in cases.items()}


def form(cases):
    rows = {}
    for k, case in cases.items():
        rows[k] = {
            "transcript": "",
            "hidden": dict.fromkeys(case["hidden"]),
            "conflicts": dict.fromkeys(case["conflicts"]),
            "questions": [],
            "unsupported": [],
            "comments": None,
            "input_tokens": None,
            "output_tokens": None,
        }
    return {"suite": suite_id(cases), "agent": "", "model": "", "methods": "", "reviewer": "", "cases": rows}


def integer(value):
    if type(value) is not int or value < 0:
        raise ValueError("Укажите целое неотрицательное число.")
    return value


def excerpt(text, transcript):
    if not isinstance(text, str) or not text.strip() or text not in transcript:
        raise ValueError("Приведите точную выдержку из протокола.")
    return 1


def score(cases, run):
    if run.get("suite") != suite_id(cases) or run["cases"].keys() != cases.keys():
        raise ValueError("Для сравнения требуется одинаковая версия и полный набор случаев.")
    for key in ("agent", "model", "methods", "reviewer"):
        if not isinstance(run[key], str) or not run[key].strip():
            raise ValueError(f"Укажите {key}.")
    if run["reviewer"] == run["agent"]:
        raise ValueError("Оценку даёт другой участник.")
    stats = dict.fromkeys(
        (
            *ISSUES,
            "questions",
            "hidden",
            "missed",
            "conflicts",
            "missed_conflicts",
            "unsupported",
            "comments",
            "tokens",
        ),
        0,
    )
    gaps = {}
    for key, case in cases.items():
        row = run["cases"][key]
        text = row["transcript"]
        if not isinstance(text, str) or not text.strip():
            raise ValueError("Нет протокола " + key)
        for label, missed in (("hidden", "missed"), ("conflicts", "missed_conflicts")):
            if set(case[label]) != row[label].keys():
                raise ValueError("Изменён состав критериев " + key)
            for criterion, proof in row[label].items():
                if proof is None:
                    raise ValueError("Закончите оценку " + key)
                if proof is False:
                    stats[missed] += 1
                    gaps.setdefault(key, []).append(criterion)
                else:
                    stats[label] += excerpt(proof, text)
        if not isinstance(row["questions"], list) or not isinstance(row["unsupported"], list):
            raise TypeError("Проверьте списки вопросов и предположений.")
        for item in row["questions"]:
            stats["questions"] += excerpt(item["quote"], text)
            if not isinstance(item["issues"], list) or set(item["issues"]) - set(ISSUES):
                raise ValueError("Неизвестный недостаток вопроса.")
            for issue in set(item["issues"]):
                stats[issue] += 1
        stats["unsupported"] += sum(excerpt(q, text) for q in row["unsupported"])
        stats["comments"] += integer(row["comments"])
        for field in ("input_tokens", "output_tokens"):
            if row[field] is None:
                stats["tokens"] = None
            else:
                amount = integer(row[field])
                if stats["tokens"] is not None:
                    stats["tokens"] += amount
    return {
        "agent": run["agent"],
        "model": run["model"],
        "methods": run["methods"],
        "reviewer": run["reviewer"],
        "metrics": stats,
        "gaps": gaps,
    }


def compare(cases, runs):
    results = [score(cases, run) for run in runs]
    first = results[0]["metrics"]
    for row in results[1:]:
        row["delta"] = {
            k: value - first[k] if value is not None and first[k] is not None else None
            for k, value in row["metrics"].items()
        }
    return {"suite": suite_id(cases), "results": results}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--suite", type=Path, default=CASES)
    cmd = parser.add_subparsers(dest="action", required=True)
    cmd.add_parser("prompts", help="Исходные запросы для чистого испытания")
    cmd.add_parser("form", help="Бланк независимой оценки")
    cmd.add_parser("compare", help="Оценка и сравнение протоколов").add_argument("runs", type=Path, nargs="+")
    args = parser.parse_args()
    try:
        cases = load(args.suite)
        if not isinstance(cases, dict) or not cases:
            raise ValueError("Требуется непустой набор случаев.")
        result = (
            compare(cases, [load(file) for file in args.runs])
            if args.action == "compare"
            else prompts(cases)
            if args.action == "prompts"
            else form(cases)
        )
        print(json.dumps(result, ensure_ascii=False, indent=2))
    except (OSError, KeyError, TypeError, ValueError, AttributeError) as error:
        sys.exit(f"Ошибка протокола. {error}")
