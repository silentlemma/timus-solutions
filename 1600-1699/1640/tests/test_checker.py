"""Test alternate centres and distinguish inclusion from boundary contact."""

import unittest

from checker import check

POINTS = b"2\n1 0\n3 0\n"


class Circles(unittest.TestCase):
    def test_valid(self):
        for answer in (
            b"0 0 3",
            b"2 0 1",
            b"2 0 1.0000000005",
            b"1.00000001 0 1.99999999",
            b"1.0000000000000001 0 1.9999999999999999",
        ):
            check(POINTS, answer)

    def test_invalid(self):
        for answer in (
            b"1 0 2",
            b"1.0000000000000000 0 2",
            b"1 0 -1e-400",
            b"1e50000 0 2",
            b"0 0 2",
            b"0 0 4",
            b"0 0 3.00000001",
            b"2 0 -1",
            b"0 0 3 0",
            b"0 0 nan",
            b"0 inf 3",
            b"0 0 0_3",
            b"0 0",
            b"-10000 0 10003",
        ):
            with self.assertRaises(ValueError):
                check(POINTS, answer)
