"""Только для временных проектов тестов. Два учебных участника подтверждают данные примеров."""

import json
import subprocess
import sys
from uuid import uuid4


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
