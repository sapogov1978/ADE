"""Собрать учебные документы во временном проекте с имитацией решений заказчика."""

import argparse
from contextlib import ExitStack
import json
import os
from pathlib import Path
import shutil
import sys

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "tests"))
from test_publications import TestPublications


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--format", choices=("html", "pdf"), default="html")
    args = parser.parse_args()
    target = ROOT / "dist/plan-example"
    names = ("business_plan", "presentation", "financial_model")
    with ExitStack() as stack:
        demo = TestPublications()
        stack.callback(demo.doCleanups)
        demo.setUp()
        demo.setup_documents("exhibit", *names)
        demo.prepare()
        case = demo.case
        for name in names:
            request = ["--request", "Показать денежный поток"] if name == "financial_model" else []
            result = case.run_cli(case.cli, "plan", demo.task.name, "publish", name, "--format", args.format,
                                  *request, settings={"PATH": os.environ.get("PATH", "")})
            issue = json.loads(result)
            if demo.plan("inspect", str(issue["number"])) != issue:
                raise ValueError("Сведения о выпуске изменились.")
            target.mkdir(parents=True, exist_ok=True)
            destination = target / (name + "." + args.format)
            if destination.is_symlink():
                raise ValueError("Ссылка вместо выходного файла.")
            shutil.copyfile(demo.task / issue["path"], destination)
            print(destination)


if __name__ == "__main__":
    main()
