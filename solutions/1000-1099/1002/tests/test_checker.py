"""Check separators and ties on the repeated-digit fixture."""

import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


class PhoneCheckerTest(unittest.TestCase):
    def check_output(self, data, status):
        tests = Path(__file__).resolve().parent
        with tempfile.TemporaryDirectory() as directory:
            output = Path(directory) / "output"
            output.write_bytes(data)
            result = subprocess.run(
                [
                    sys.executable,
                    "-B",
                    str(tests / "checker.py"),
                    str(tests / "03.in"),
                    str(tests / "03.out"),
                    str(output),
                ],
                capture_output=True,
                check=False,
            )
            self.assertEqual(result.returncode, status, result.stdout)
            self.assertFalse(result.stderr)

    def test_equal_cost(self):
        self.check_output(b"e\ne e\ne ee\n", 0)
        self.check_output(b"e\ne e\nee e\n", 0)

    def test_separators(self):
        for separator in (b"  ", b"\t", b" \t"):
            with self.subTest(separator=separator):
                self.check_output(b"e\ne" + separator + b"e\ne ee\n", 1)

    def test_nonoptimal_or_extra(self):
        self.check_output(b"e\ne e\ne e e\n", 1)
        self.check_output(b"e\ne e\ne ee\ne\n", 1)
