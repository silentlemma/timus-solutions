"""Check cube moves using a coordinate labelling independent of the edge list."""

import subprocess
import sys
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

HERE = Path(__file__).parent


class CubeTest(unittest.TestCase):
    def check(self, counts, moves, valid):
        with TemporaryDirectory() as work:
            source, output = Path(work) / "in", Path(work) / "out"
            source.write_text(" ".join(map(str, counts)))
            output.write_bytes(moves)
            proc = subprocess.run(
                [sys.executable, HERE / "checker.py", source, source, output], capture_output=True
            )
            self.assertEqual(proc.returncode, 0 if valid else 1)
            self.assertTrue(0 < len(proc.stdout.strip()) <= 200)
            self.assertFalse(proc.stderr)

    def test_pairs(self):
        order = "ABDCEFHG"
        for i in range(8):
            for j in range(i):
                counts = [int(c in (order[i], order[j])) for c in "ABCDEFGH"]
                self.check(counts, (order[i] + order[j] + "-\n").encode(), (i ^ j).bit_count() == 1)

    def test_replay(self):
        empty = [0] * 8
        self.check(empty, b"", True)
        self.check(empty, b"AB+\nAB-\n" * 500, True)
        for text in (b"AB-\nAB+", b"AB+", b"AB+ AB-", b"AB+\nAB-\n" * 501, b"IMPOSSIBLE", b"\xff"):
            self.check(empty, text, False)
        self.check([1] + [0] * 7, b"IMPOSSIBLE", True)
        self.check([1, 0, 0, 0, 0, 0, 1, 0], b"BC+\nAB-\nCG-\n", True)
