"""Воспроизвести ошибку верхней границы в отдельном каталоге без сети и вызова моделей."""

import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
METHOD = ROOT / "components/engineering/methods/engineering/test_first.methodology"
TOOL = ROOT / "components/engineering/tools/record_run.py"

IMPLEMENTATIONS = {
    "before": "1 <= count < limit",
    "current": "1 <= count <= limit",
    "variant": "1 <= count <= limit and count != limit",
}
DEFECT = """from booking import allowed
if allowed(10, 10) is not True:
    raise SystemExit("Ошибка на верхней границе")
print("Верхняя граница принята")
"""
NEIGHBORS = """from booking import allowed
for size, wanted in ((0, False), (1, True), (9, True), (11, False)):
    if allowed(size, 10) is not wanted:
        raise SystemExit("Неожиданный результат для группы " + str(size))
print("Соседние значения прошли проверку")
"""
INDEPENDENT = """from booking import allowed
accepted = set(range(1, 11))
for value in range(-1, 13):
    if allowed(value, 10) is not (value in accepted):
        raise SystemExit("Расхождение для группы " + str(value))
print("Проверены значения от минус одного до двенадцати")
"""


def experiment(root, tool=TOOL):
    for name in ("decision.toml", "rule.md"):
        shutil.copyfile(HERE / name, root / name)
    for version, condition in IMPLEMENTATIONS.items():
        folder = root / version
        folder.mkdir()
        (folder / "booking.py").write_text(f"def allowed(count, limit):\n    return {condition}\n", encoding="utf-8")
        (folder / "check.py").write_text(DEFECT, encoding="utf-8")
    (root / "current/neighbors.py").write_text(NEIGHBORS, encoding="utf-8")
    runs = {}
    for name, version, test, expected, marker in (
        ("red", "before", "check.py", 1, "Ошибка на верхней границе"),
        ("green", "current", "check.py", 0, "Верхняя граница принята"),
        ("mutation", "variant", "check.py", 1, "Ошибка на верхней границе"),
        ("regression", "current", "neighbors.py", 0, "Соседние значения прошли проверку"),
    ):
        path = name + ".json"
        subprocess.run([sys.executable, "-I", str(tool), "--subject", version + "/booking.py",
                        "--test", version + "/" + test, "--marker", marker, "--save", path,
                        "--", sys.executable, "-E", "-s", "-B", test],
                       cwd=root, check=True, capture_output=True)
        record = json.loads((root / path).read_text(encoding="utf-8"))
        if record["exit_code"] != expected:
            raise ValueError("Неожиданный результат — " + name)
        runs[name] = path
    return runs


def independent(root):
    observations = {}
    for folder in IMPLEMENTATIONS:
        result = subprocess.run([sys.executable, "-E", "-s", "-B", "-c", INDEPENDENT],
                                cwd=root / folder, capture_output=True, text=True, timeout=10)
        if result.returncode != (0 if folder == "current" else 1):
            raise ValueError("Независимая проверка не различила версии.")
        message = (result.stdout + result.stderr).strip()
        if folder != "current" and message != "Расхождение для группы 10":
            raise ValueError("Проверка не воспроизвела ошибку для группы из десяти участников.")
        observations[folder] = message
    return observations


if __name__ == "__main__":
    import tomllib
    sys.path.insert(0, str(ROOT / ".agents/skills/jebiga/scripts"))
    from policy import evidence

    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        runs = experiment(root)
        for key, path in runs.items():
            print(key, json.loads((root / path).read_text())["output"].strip())
        spec = tomllib.loads(METHOD.read_text())["evidence"]
        evidence.validate_runs(root, spec, dict(target="current/booking.py", runs=runs), {})
        print("Контрольный набор", independent(root)["current"])
