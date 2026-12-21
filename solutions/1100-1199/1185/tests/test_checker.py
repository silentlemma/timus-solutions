"""Run directly to exercise both sides of the eight-inch tolerance."""

import subprocess
import sys
import unittest
from pathlib import Path

from checker import accepts

HERE = Path(__file__).resolve().parent


class WallTests(unittest.TestCase):
    def test_example(self):
        data = (HERE / "01.in").read_bytes()
        for value in (b"40", b"41", b"  +0041\n"):
            self.assertTrue(accepts(data, value))
        for value in (b"39", b"42", b"41.0", b"40 41", b"", b"-41", b"4_1"):
            self.assertFalse(accepts(data, value))

    def test_single_valid_integer(self):
        # A unit square with gap 1 has length 4 + 2*pi, about 10.283.
        data = b"4 1\n0 0\n0 1\n1 1\n1 0\n"
        self.assertTrue(accepts(data, b"10"))
        self.assertFalse(accepts(data, b"11"))
        self.assertFalse(accepts(data, b"9"))

    def test_rejection_message(self):
        # Feed the input file as the proposed answer to force a multi-token rejection.
        result = subprocess.run(
            [sys.executable, "checker.py", "01.in", "01.out", "01.in"],
            cwd=HERE,
            capture_output=True,
            check=False,
        )
        self.assertEqual(result.returncode, 1)
        self.assertIn(b"expected one integer within eight inches", result.stdout)

    def test_stored(self):
        for path in HERE.glob("*.in"):
            self.assertTrue(accepts(path.read_bytes(), path.with_suffix(".out").read_bytes()), path)


if __name__ == "__main__":
    unittest.main()
