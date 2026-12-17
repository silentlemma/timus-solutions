"""Exercise the checker as a subprocess using the runner's file protocol."""

from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

HERE = Path(__file__).resolve().parent


class WalkDiagnostics(unittest.TestCase):
    def check_output(self, data, status, message, case="02"):
        with tempfile.TemporaryDirectory() as directory:
            output = Path(directory) / "answer"
            output.write_bytes(data)
            result = subprocess.run(
                [
                    sys.executable,
                    HERE / "checker.py",
                    HERE / f"{case}.in",
                    HERE / f"{case}.out",
                    output,
                ],
                capture_output=True,
                check=False,
            )
        self.assertEqual(result.returncode, status)
        self.assertEqual(result.stdout.strip(), message)
        self.assertEqual(result.stderr, b"")

    def test_bad_count(self):
        self.check_output(b"x 1 2 3", 1, b"expected an integer count")

    def test_bad_index(self):
        self.check_output(b"3 1 x 3", 1, b"expected integer point indices")

    def test_bad_encoding(self):
        self.check_output(b"3 1 2 " + bytes([255]), 1, b"invalid output encoding")

    def test_alternative_simple_walk(self):
        self.check_output(b"3 1 3 2", 0, b"")

    def test_internal_separators(self):
        tokens = (HERE / "06.out").read_bytes().split()
        self.assertEqual(tokens[:3], [b"25", b"1", b"18"])
        for index, value, message in (
            (0, b"2_5", b"expected an integer count"),
            (2, b"1_8", b"expected integer point indices"),
        ):
            with self.subTest(index=index):
                bad = tokens.copy()
                bad[index] = value
                self.check_output(b"\n".join(bad), 1, message, "06")

    def test_decimal_tokens(self):
        self.check_output(b"0" * 5000 + b"3 1 2 3", 0, b"")
        self.check_output(b"3 1 2 " + b"9" * 5000, 1, b"expected integer point indices")
        self.check_output("3 1 2 ３".encode(), 1, b"expected integer point indices")
