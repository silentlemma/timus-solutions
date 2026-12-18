"""Check the rejection messages that the local runner reads on stdout."""

import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


class CheckerTests(unittest.TestCase):
    def test_answers(self):
        here = Path(__file__).resolve().parent
        with tempfile.TemporaryDirectory() as directory:
            output = Path(directory) / "answer"
            args = [sys.executable, here / "checker.py", here / "01.in", here / "01.out", output]
            output.write_bytes((here / "01.out").read_bytes())
            subprocess.run(args, check=True)
            for answer in (b"\xc2\xb2 aa b", b"2\xff aa b", b"9" * 5000, b"2 a ab", b"1 aab"):
                with self.subTest(answer=answer[:16]):
                    output.write_bytes(answer)
                    result = subprocess.run(args, capture_output=True, check=False)
                    self.assertEqual(result.returncode, 1)
                    self.assertTrue(result.stdout.strip())
                    self.assertLessEqual(len(result.stdout), 200)
                    self.assertFalse(result.stderr)
