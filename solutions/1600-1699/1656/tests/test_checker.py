"""Exercise valid reflections, order, multiset and malformed output."""

import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


class CheckerTests(unittest.TestCase):
    def test_arrangements(self):
        here = Path(__file__).resolve().parent
        with tempfile.TemporaryDirectory() as work:
            output = Path(work) / "answer"
            args = [sys.executable, here / "checker.py", here / "01.in", here / "01.out", output]
            reflected = b"172 177 173 175 178 176 170 174 171"
            for answer in (reflected, b"0" * 5000 + reflected):
                output.write_bytes(answer)
                subprocess.run(args, check=True)
            for answer in (
                reflected.replace(b"172", b"170"),
                reflected.replace(b"172 177", b"177 172"),
                reflected.replace(b"172", b"\xc2\xb2"),
                b"9" * 5000 + reflected,
                reflected + b" 180",
            ):
                with self.subTest(answer=answer[:16]):
                    output.write_bytes(answer)
                    result = subprocess.run(args, capture_output=True, check=False)
                    self.assertEqual(result.returncode, 1)
                    self.assertTrue(result.stdout.strip())
                    self.assertFalse(result.stderr)
