"""Проверить контрольные примеры модели. Файлы игры и движок не нужны."""

import json
from math import isclose
from pathlib import Path


def dot(a, b):
    return sum(x * y for x, y in zip(a, b, strict=True))


def reflect(v, u, n):
    if len(n) != 3 or not isclose(dot(n, n), 1, abs_tol=1e-9):
        raise ValueError("Требуется единичная трёхмерная нормаль.")
    approach = dot(v, n) - dot(u, n)
    return [x - 2 * min(0, approach) * y for x, y in zip(v, n, strict=True)]


if __name__ == "__main__":
    for row in json.loads(Path(__file__).with_name("cases.json").read_text(encoding="utf-8")):
        actual = reflect(row["v"], row["u"], row["n"])
        if not all(isclose(a, b, rel_tol=0, abs_tol=1e-6) for a, b in zip(actual, row["expected"], strict=True)):
            raise SystemExit("Расхождение в случае " + row["case"])
        print(row["case"], actual)
