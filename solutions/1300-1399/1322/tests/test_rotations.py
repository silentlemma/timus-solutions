"""Check the decoder against explicit rotations, including all tied row choices."""

import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).parent


class Rotations(unittest.TestCase):
    def test_round_trip(self):
        for path in ROOT.glob("*.in"):
            k, last = path.read_text().split()
            text = path.with_suffix(".out").read_text().strip()
            rows = sorted(text[i:] + text[:i] for i in range(len(text)))
            self.assertEqual(rows[int(k) - 1], text)
            self.assertEqual("".join(row[-1] for row in rows), last)
            for i, row in enumerate(rows, 1):
                if row == text:
                    encoded = f"{i}\n{last}\n".encode()
                    got = subprocess.check_output(
                        [sys.executable, ROOT.parent / "1322_strings.py"], input=encoded
                    )
                    self.assertEqual(got.split(), [text.encode()])
