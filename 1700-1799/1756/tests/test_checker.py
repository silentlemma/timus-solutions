"""Find feasible staff limits by forward reachability on small workloads."""

import tempfile
import unittest
from pathlib import Path

from checker import Bad, check


class Staffing(unittest.TestCase):
    def test_capacity(self):
        for days in range(1, 7):
            minimum = {}
            for workers in range(1, 14):
                totals = {0}
                for _ in range(days):
                    totals = {old + shift for old in totals for shift in range(workers + 1)}
                for work in totals:
                    minimum.setdefault(work, workers)
            for work in range(1, 14):
                self.assertEqual(minimum[work], (work + days - 1) // days)

    def test_plans(self):
        with tempfile.TemporaryDirectory() as tmp:
            src, dst = Path(tmp) / "in", Path(tmp) / "out"
            src.write_bytes(b"2 2 3\n")
            for answer in (b"2 2 0", b"01 002 1", b"1 1 2"):
                dst.write_bytes(answer)
                check(src, None, dst)
            for answer in (
                b"1\n1 2",
                b"2 2",
                b"+2 1 1",
                b"3 1 0",
                b"0 1 1",
                b"2 2 \xff",
                b"9" * 5000 + b" 0 0",
            ):
                dst.write_bytes(answer)
                with self.assertRaises(Bad):
                    check(src, None, dst)
