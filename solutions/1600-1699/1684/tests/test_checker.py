"""Check the command-line diagnostic and a valid reference answer."""

from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

HERE = Path(__file__).resolve().parent


class CheckerDiagnostics(unittest.TestCase):
    def check_answer(self, data, status, message):
        with tempfile.TemporaryDirectory() as directory:
            output = Path(directory) / "answer"
            output.write_bytes(data)
            result = subprocess.run(
                [sys.executable, HERE / "checker.py", HERE / "01.in", HERE / "01.out", output],
                capture_output=True,
                check=False,
            )
        self.assertEqual(result.returncode, status)
        self.assertEqual(result.stdout.strip(), message)
        self.assertEqual(result.stderr, b"")

    def test_bad_encoding(self):
        self.check_answer(bytes([255]), 1, b"invalid output encoding")

    def test_reference(self):
        self.check_answer((HERE / "01.out").read_bytes(), 0, b"")
