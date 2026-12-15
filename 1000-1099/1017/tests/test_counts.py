"""Independent odd-part and subset-enumeration checks of staircase counts."""

from itertools import product
from pathlib import Path
import json
import unittest

MAX_CUBES = 500
EXPECTED_MAX_ANSWER = 732986521245023
SIGNED32_MAX = (1 << 31) - 1


def odd_partitions():
    # Product(1+x^k) leaves only odd denominator factors after cancellation.
    # Unlimited odd parts therefore count distinct positive parts independently.
    counts = [1] + [0] * MAX_CUBES
    for odd in range(1, MAX_CUBES + 1, 2):
        for total in range(odd, MAX_CUBES + 1):
            counts[total] += counts[total - odd]
    return counts


class StaircaseOracleTests(unittest.TestCase):
    def test_small_counts_by_explicit_distinct_subsets(self):
        counts = odd_partitions()
        for n in range(5, 15):
            total = sum(
                sum(chosen) >= 2
                and sum(value for value, use in enumerate(chosen, start=1) if use) == n
                for chosen in product((False, True), repeat=n)
            )
            with self.subTest(n=n):
                self.assertEqual(total, counts[n] - 1)

    def test_all_stored_expected_outputs_by_odd_partitions(self):
        root = Path(__file__).parent
        manifest = json.loads((root / "tests.json").read_bytes())
        counts = odd_partitions()
        checked = 0
        for case in manifest["cases"]:
            with self.subTest(case=case["name"]):
                n = int((root / (case["name"] + ".in")).read_text())
                self.assertGreaterEqual(n, 5)
                self.assertLessEqual(n, MAX_CUBES)
                expected = int((root / (case["name"] + ".out")).read_text())
                self.assertEqual(expected, counts[n] - 1)
                checked += 1
        self.assertEqual(checked, 14)

    def test_documented_integer_bounds(self):
        counts = odd_partitions()
        self.assertEqual(counts[MAX_CUBES] - 1, EXPECTED_MAX_ANSWER)
        self.assertLess(counts[MAX_CUBES], 1 << 63)
        first = next(n for n in range(5, MAX_CUBES + 1) if counts[n] - 1 > SIGNED32_MAX)
        self.assertEqual(first, 226)


if __name__ == "__main__":
    unittest.main()
