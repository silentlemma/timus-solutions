"""Regression tests for the printed integer syntax and set constraints."""

import tempfile
import unittest
from pathlib import Path

from checker import Bad, check


class CheckerTests(unittest.TestCase):
    def validate(self, target, answer):
        with tempfile.TemporaryDirectory() as directory:
            source = Path(directory) / "input"
            output = Path(directory) / "answer"
            source.write_text(str(target), encoding="ascii")
            output.write_bytes(answer)
            check(source, output)

    def test_valid_sets(self):
        self.validate(2, b"1\n11\n")
        self.validate(23, b"2\n89 6\n")
        self.validate(23, b"3\n6 8 9\n")
        self.validate(45, b"1\n99999\n")

    def test_invalid_decimal_syntax(self):
        for answer in (b"1\n1_1", b"0_1\n11", b"1\n++11", b"1\n11.0", b"1\n\xff"):
            with self.subTest(answer=answer), self.assertRaises(Bad):
                self.validate(2, answer)

    def test_invalid_sets(self):
        for answer in (b"-1", b"2\n1 1", b"1\n3", b"1\n2 1", b"2\n0 2", b"1\n100001"):
            with self.subTest(answer=answer), self.assertRaises(Bad):
                self.validate(2, answer)
