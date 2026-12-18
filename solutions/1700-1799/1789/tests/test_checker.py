import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


class TouchCheckerTest(unittest.TestCase):
    def check_output(self, data, status):
        checker = Path(__file__).with_name("checker.py")
        with tempfile.TemporaryDirectory() as directory:
            source = Path(directory) / "input"
            output = Path(directory) / "output"
            source.write_bytes(b"2\n")
            output.write_bytes(data)
            result = subprocess.run(
                [sys.executable, "-B", str(checker), str(source), str(source), str(output)],
                capture_output=True,
                check=False,
            )
            self.assertEqual(result.returncode, status)
            self.assertFalse(result.stderr)

    def test_padding_and_alternative(self):
        zeros = b"0" * 5000
        self.check_output(zeros + b"2 2 " + zeros + b"2", 0)

    def test_reject_invalid(self):
        for data in [b"2 1 2", b"2 2 3", b"1 1 2", b"2 +1 1", b"9" * 5000, b"2 1 " + b"9" * 5000]:
            with self.subTest(prefix=data[:12]):
                self.check_output(data, 1)
