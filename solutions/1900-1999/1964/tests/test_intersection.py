"""Enumerate actual member sets for small lower bounds."""

import unittest
from itertools import product
from pathlib import Path


class IntersectionTest(unittest.TestCase):
    def test_lower_bounds(self):
        for n in range(1, 5):
            sets = {i: [x for x in range(1 << n) if x.bit_count() >= i] for i in range(1, n + 1)}
            for a, b, c in product(sets, repeat=3):
                exact = min(
                    (x & y & z).bit_count() for x, y, z in product(sets[a], sets[b], sets[c])
                )
                self.assertEqual(exact, max(0, a + b + c - 2 * n))

    def test_stored(self):
        for path in Path(__file__).parent.glob("*.in"):
            n, k, *bounds = map(int, path.read_bytes().split())
            self.assertEqual(k, len(bounds))
            self.assertTrue(all(1 <= a <= n for a in bounds))
            self.assertEqual(
                int(path.with_suffix(".out").read_bytes()), max(0, sum(bounds) - (k - 1) * n)
            )
