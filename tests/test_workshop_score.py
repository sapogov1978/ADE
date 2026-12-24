"""Воспроизводимость контрольных значений испытания мастерской."""

import json
from pathlib import Path
import sys
import unittest
from unittest.mock import patch

TOOLS = Path(__file__).resolve().parents[1] / "tools"
with patch.object(sys, "path", [str(TOOLS), *sys.path]):
    import workshop_score as score


class WorkshopTests(unittest.TestCase):
    def test_revision(self):
        sources = json.loads((score.DATA / "case.json").read_text(encoding="utf-8"))["sources"]
        rows, codes, paid, waiting = score.demand(sources)
        self.assertEqual((rows, codes, waiting), (32, 28, 6))
        self.assertEqual(paid, {"утро": 7, "день": 7, "вечер": 6})
        self.assertEqual(score.scenario(paid, 8)["profit"], 4500)
        self.assertEqual(score.scenario(paid, 6), dict(seats=18, margin=900, fixed=13500, profit=2700,
                                                       gap=300, break_even=15, target=19, refunds=2400))

    def test_calls(self):
        rows = json.loads((score.DATA / "observations.json").read_text(encoding="utf-8"))
        totals = score.summarize(rows)
        for key, calls, tokens, duration in (("codex", 3, 97677, 81772), ("jebiga", 21, 727286, 434924),
                                             ("staffing", 8, 255999, 151718)):
            self.assertEqual((totals[key]["calls"], totals[key]["tokens"], totals[key]["milliseconds"]),
                             (calls, tokens, duration))
        agents = [row for key, row in totals.items() if key.startswith("agent/")]
        self.assertEqual(sum(row["tokens"] for row in agents), totals["jebiga"]["tokens"])
        with self.assertRaises(ValueError):
            score.summarize([*rows, rows[0]])
        with self.assertRaises(ValueError):
            score.summarize([dict(rows[0], cached=rows[0]["input"] + 1)])
