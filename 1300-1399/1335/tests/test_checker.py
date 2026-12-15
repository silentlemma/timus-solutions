"""Exercise the full input domain and malformed certificates."""

import unittest

from checker import check


class Triples(unittest.TestCase):
    def test_domain(self):
        for n in range(2, 30001):
            a = n * n
            check(n, f"{a} {a + n + 1} {a + 1}".encode())

    def test_other_order_and_errors(self):
        check(2, b"7 4 5")
        for bad in (
            b"4 4 5",
            b"4 6 5",
            b"3 4 5",
            b"4 7 0",
            b"--4 7 5",
            b"4 7 5 5",
            b"4 7",
            b"No solution",
            b"4 7 \xff",
            b"9" * 5000 + b" 7 5",
        ):
            with self.assertRaises(ValueError):
                check(2, bad)
