"""Recompute saved hundredths using exact predicates and decimal square roots."""

import unittest
from decimal import Decimal
from pathlib import Path


def extensions(data):
    ax, ay, bx, by, cx, cy, rope = map(int, data.split())
    x, y = bx - ax, by - ay
    u, v = cx - ax, cy - ay
    left = Decimal(u * u + v * v).sqrt()
    right = Decimal((cx - bx) ** 2 + (cy - by) ** 2).sqrt()
    near = min(left, right)
    if 0 < x * u + y * v < x * x + y * y:
        near = abs(x * v - y * u) / Decimal(x * x + y * y).sqrt()
    return [f"{max(0, length - rope):.2f}" for length in (near, max(left, right))]


class Distances(unittest.TestCase):
    def test_saved(self):
        for path in Path(__file__).parent.glob("*.in"):
            with self.subTest(case=path.stem):
                self.assertEqual(
                    extensions(path.read_text()), path.with_suffix(".out").read_text().split()
                )
