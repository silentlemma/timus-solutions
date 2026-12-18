"""Exercise both optimal diamond routes and invalid certificates."""

import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from checker import Bad, check

ROOT = Path(__file__).parent


def verify(case, answer):
    with tempfile.TemporaryDirectory() as directory:
        output = Path(directory) / "route"
        output.write_bytes(answer)
        check(ROOT / f"{case}.in", ROOT / f"{case}.out", output)


class Routes(unittest.TestCase):
    def test_valid(self):
        verify("01", b"4\n3\n1 2 4\n")
        verify("01", b"4\r\n3\r\n1 3 4")
        verify("02", b"-1")

    def test_invalid(self):
        for bad in (
            b"4 3 1 2 4",
            b"4\n2\n1 4",
            b"4\n3\n1 2 5",
            b"4\n3\n1 2 4 3",
            b"4\n3\n1 2_0 4",
            b"4\n3\n1 \xff 4",
            b"4\n4\n1 2 3 4",
            b"5\n3\n1 2 4",
            b"-1",
            b"",
        ):
            with self.assertRaises(Bad):
                verify("01", bad)
        with self.assertRaises(Bad):
            verify("02", b"-1 2")

    def test_chain(self):
        for seed in (5, 1806):
            output = subprocess.check_output([sys.executable, ROOT / "gen.py", str(seed), "4"])
            count, _, *chain = output.splitlines()
            self.assertEqual(int(count), 5000)
            self.assertEqual(len(chain), int(count))
            self.assertEqual(len(set(chain)), len(chain))
            for a, b in zip(chain, chain[1:]):
                self.assertEqual(sum(x != y for x, y in zip(a, b, strict=True)), 1)
