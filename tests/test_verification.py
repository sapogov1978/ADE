"""Проверка чисел в документах и формулах."""

from pathlib import Path
import sys
import unittest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / ".agents/skills/jebiga/scripts"))
from policy import verification


class TestFigures(unittest.TestCase):
    def test_identifiers_and_links_are_not_negative_amounts(self):
        fragment = ("[PORTAL-217, строка 3](PORTAL-217.md#L3) и UTF-8, "
                    "[OPS2-44](https://example.org/versions/754?id=78), № 42, #L10.")
        self.assertFalse(verification.quantitative(fragment))
        self.assertEqual(verification.numbers(fragment), [])
        text = fragment + " От 10 000 до 10\u202f001, −1\u00a0234,50%, [15](a.md#L7) и -217."
        self.assertTrue(verification.quantitative(text))
        self.assertEqual(verification.numbers(text), ["10000", "10001", "−1234,50%", "15", "-217"])
        self.assertEqual(verification.numbers("USD100 EUR-20 25% 2×5"), ["100", "-20", "25%", "2", "5"])
        self.assertTrue(verification.quantitative("Бюджет PORTAL-217"))

    def test_grouped_equations_use_the_entire_value(self):
        verification.equations("PORTAL-217. 10 000 + 1 = 10\u00a0001")
        self.assertEqual(verification.calculation("1\u202f200 000 / 2"), 600000)
        with self.assertRaises(ValueError):
            verification.equations("10 000 + 1 = 1")
        with self.assertRaises(ValueError):
            verification.equations("10 000 + 1 = 10 002")
        with self.assertRaises(ValueError):
            verification.calculation("11 22 + 1")
