"""Choose isolated zero positions, independently of the two-state recurrence."""

import unittest
from math import comb
from pathlib import Path


class Counts(unittest.TestCase):
    def test_answers(self):
        for path in Path(__file__).parent.glob("*.in"):
            n, k = map(int, path.read_text().split())
            # Removing the required gaps between zeros leaves n-z available positions.
            total = sum(comb(n - z, z) * (k - 1) ** (n - z) for z in range(n // 2 + 1))
            self.assertEqual(str(total), path.with_suffix(".out").read_text().strip())
