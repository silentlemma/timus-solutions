"""Probe integer output grammar independently of structural validity."""

import re
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

FIXTURE = "05"
UNICODE_DIGIT_OFFSET = 0xFEE0


class IntegerOutputTests(unittest.TestCase):
    def setUp(self):
        self.folder = Path(__file__).parent
        self.reference = (self.folder / (FIXTURE + ".out")).read_text()

    def invoke(self, output):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "actual.out"
            path.write_text(output, encoding="utf-8")
            return subprocess.run(
                [
                    sys.executable,
                    str(self.folder / "checker.py"),
                    str(self.folder / (FIXTURE + ".in")),
                    str(self.folder / (FIXTURE + ".out")),
                    str(path),
                ],
                capture_output=True,
                check=False,
            ).returncode

    def change_first(self, replacement):
        match = re.search(r"[0-9]+", self.reference)
        self.assertIsNotNone(match)
        return (
            self.reference[: match.start()]
            + replacement(match.group())
            + self.reference[match.end() :]
        )

    def test_collapsed_rows_rejected(self):
        self.assertNotEqual(self.invoke(" ".join(self.reference.split())), 0)

    def test_uneven_rows_rejected(self):
        rows = [line.split() for line in self.reference.splitlines()]
        rows[0].append(rows[1].pop(0))
        self.assertNotEqual(self.invoke("\n".join(" ".join(row) for row in rows)), 0)

    def test_reference_passes(self):
        self.assertEqual(self.invoke(self.reference), 0)

    def test_underscore_spelling_rejected(self):
        # int("0_" + token) would preserve the value, including count fields.
        self.assertNotEqual(self.invoke(self.change_first(lambda token: "0_" + token)), 0)

    def test_non_ascii_digit_rejected(self):
        self.assertNotEqual(
            self.invoke(
                self.change_first(
                    lambda token: chr(ord(token[0]) + UNICODE_DIGIT_OFFSET) + token[1:]
                )
            ),
            0,
        )

    def test_ascii_signed_spelling_passes(self):
        self.assertEqual(self.invoke(self.change_first(lambda token: "+" + token)), 0)


if __name__ == "__main__":
    unittest.main()
