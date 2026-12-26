"""Run the Python examples from the synced statements and test faster alternatives."""
import ast
import html
import json
import math
import re
import runpy
import statistics
import unittest
from itertools import combinations_with_replacement
from pathlib import Path
from typing import List

from alternatives import count_odds, integer_sqrt, median_sorted, two_sum

ROOT = Path(__file__).resolve().parent


def examples(path):
    # Decode literal arguments only. The judge uses positional parameters.
    text = html.unescape(re.sub(r"<[^>]*>", " ", path.read_text(encoding="utf-8")))
    text = " ".join(text.split())
    pairs = re.findall(r"Input: (.*?) Output: (.*?)(?= Explanation| Example| Constraints| Follow-up| Note|$)", text)
    if not pairs or len(pairs) != len(re.findall(r"Example \d+", text)):
        raise ValueError(f"Check the example format in {path}")
    for inputs, output in pairs:
        call = ast.parse(f"solution({inputs})", mode="eval").body
        yield [ast.literal_eval(item.value) for item in call.keywords], json.loads(output)


class PracticeTests(unittest.TestCase):
    def test_synced_examples(self):
        for path in sorted(ROOT.glob("[0-9]*-*/*.py")):
            # LeetCode provides these imports automatically.
            module = runpy.run_path(str(path), init_globals={"List": List, "gcd": math.gcd})
            solution = module["Solution"]()
            methods = [name for name in vars(type(solution)) if not name.startswith("_") and name != "binary"]
            self.assertEqual(len(methods), 1, f"Specify the entry point for {path}")
            solve = getattr(solution, methods[0])
            for index, (args, expected) in enumerate(examples(path.with_name("README.md")), 1):
                with self.subTest(problem=path.stem, example=index):
                    actual = solve(*args)
                    if isinstance(expected, float):
                        self.assertAlmostEqual(actual, expected, places=5)
                    else:
                        self.assertEqual(actual, expected)

    def test_two_sum(self):
        self.assertEqual(two_sum([3, 3], 6), [0, 1])
        self.assertEqual(two_sum([-1, 8, 5], 4), [0, 2])
        with self.assertRaises(ValueError):
            two_sum([3], 6)

    def test_intervals(self):
        for high in range(32):
            for low in range(high + 1):
                self.assertEqual(count_odds(low, high), sum(i % 2 for i in range(low, high + 1)))

    def test_roots(self):
        for x in [*range(1000), 2**31 - 1]:
            self.assertEqual(integer_sqrt(x), math.isqrt(x))

    def test_median(self):
        arrays = [a for n in range(5) for a in combinations_with_replacement([-1, 0, 2], n)]
        for a in arrays:
            for b in arrays:
                if a or b:
                    self.assertEqual(median_sorted(a, b), statistics.median(a + b))
