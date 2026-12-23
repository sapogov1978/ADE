"""Только для временных проектов тестов. Два учебных участника подтверждают данные примеров."""

import json
import subprocess
import sys
from uuid import uuid4


def method_report(case, name, scope, context, work, review_work):
    cmd = (case.cli, "method", case.first.name)
    sample = json.loads(case.run_cli(*cmd, "template", name))
    folder = case.first / "method-results" / scope
    folder.mkdir(parents=True, exist_ok=True)
    report = folder / (name + ".json")
    review = folder / (name + ".review.json")
    sample.update(work=work, review_work=review_work, inputs="Наблюдения", limits="Одна смена",
                  conclusion="Проверили сценарий выставки")
    formula = dict(name="waiting", formula="15-5", value="10", unit="мин", basis="Журнал")
    sample["calculations"] = [formula]
    proof = case.first / "method-trial.md"
    proof.write_text("Повторное заполнение. У группы отдельный вход.")
    for step in sample["steps"]:
        step.update(result="Результат " + step["id"], file=proof.name, quote="Повторное заполнение")
    report.write_text(json.dumps(sample))
    check = (*cmd, "check", name, scope, "--context", context)
    report.write_text(json.dumps(dict(sample, steps=sample["steps"][:-1])))
    case.run_cli(*check, "--for-review", fail=True)
    report.write_text(json.dumps(dict(sample, review_work=work)))
    case.run_cli(*check, "--for-review", fail=True)
    report.write_text(json.dumps(sample))
    request = json.loads(case.run_cli(*check, "--for-review"))
    reply = dict(revision=request["revision"], reviewer=request["reviewer"]["agent"], decision="approve",
                 calculations=[dict(formula, formula="15+(-5)")],
                 checks={key: "Сверено — " + key for key in request["checks"]})
    review.write_text(json.dumps(dict(reply, calculations=[])))
    case.run_cli(*check, fail=True)
    review.write_text(json.dumps(dict(reply, reviewer=request["author"]["agent"])))
    case.run_cli(*check, fail=True)
    review.write_text(json.dumps(dict(reply, decision="revise")))
    case.run_cli(*check, fail=True)
    review.write_text(json.dumps(reply))
    case.run_cli(*check)
    case.run_cli(*check[:-1], context + "changed", fail=True)
    proof.write_text(proof.read_text() + " Смена состава.")
    case.run_cli(*check, fail=True)
    proof.write_text("Повторное заполнение. У группы отдельный вход.")
    return report, review


def reviewed(project, cli, args, env):
    if not args or "--for-review" in args or "--review" in args:
        return args
    if args[0] == "budget":
        if args[1] in ("status", "history"):
            return args
    elif args[0] == "plan" and args[2] in ("outline", "submit", "build"):
        pass
    elif args[0] == "manage" and (args[2] in ("propose", "improve") or args[2] == "step" and args[4] == "forecast"):
        pass
    else:
        return args

    def run(*arguments):
        output = subprocess.run([sys.executable, cli, *arguments], cwd=project, env=env, text=True, capture_output=True)
        if output.returncode:
            raise AssertionError(output.stderr)
        return json.loads(output.stdout)

    role = project / ".jebiga/extensions/jebiga_checker.agent"
    if not role.exists():
        role.write_text('name="jebiga_checker"\ndescription="Сверка"\ndeveloper_instructions="Сверьте расчёт."')
        for actor in ("writer", "checker"):
            run("employee", "register", actor, "jebiga_checker", "--manual", "--access", "calculation_review",
                "--basis", "Изолированная проверка стенда")
    if args[0] == "budget" or args[0] == "plan" and args[2] != "submit":
        args = (*args, "--prepared-by", "writer")
    draft = run(*args, "--for-review")
    draft.update(reviewer="checker", decision="confirm", evidence="Учебный протокол для проверки следующего этапа")
    review = project / (uuid4().hex + ".json")
    review.write_text(json.dumps(draft))
    return (*args, "--review", review)
