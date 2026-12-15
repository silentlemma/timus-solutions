"""Enumerate covers of stored small cases using integer unit cells."""

import subprocess
import sys
import unittest
from itertools import combinations
from pathlib import Path
from tempfile import TemporaryDirectory

HERE = Path(__file__).parent


class CoverTest(unittest.TestCase):
    def test_examples(self):
        for path in HERE.glob("*.in"):
            lines = path.read_text().splitlines()
            target = set(range(int(lines[0])))
            intervals = [set(range(*map(int, row.split()))) for row in lines[1:-1]]
            answer = next(
                (
                    k
                    for k in range(1, len(intervals) + 1)
                    if any(target <= set().union(*subset) for subset in combinations(intervals, k))
                ),
                None,
            )
            result = path.with_suffix(".out").read_text().strip()
            self.assertEqual(answer, None if result == "No solution" else int(result.split()[0]))

    def test_checker(self):
        with TemporaryDirectory() as work:
            output = Path(work) / "output"
            for name, response, ok in (
                ("02", b"2\n-1 4\n3 9\n", True),
                ("02", b"2 -1 4 3 9", False),
                ("02", b"2\n-1 4\n4 9\n", False),
                ("02", b"2\n-1 4\n-1 4\n", False),
                ("02", b"2\n3 9\n-1 4\n", False),
                ("02", b"2\n-1 4\n4 7\n", False),
                ("02", b"--2", False),
                ("02", b"\xff", False),
                ("01", b"No solution", True),
                ("01", b"No\nsolution", False),
            ):
                output.write_bytes(response)
                proc = subprocess.run(
                    [
                        sys.executable,
                        HERE / "checker.py",
                        HERE / f"{name}.in",
                        HERE / f"{name}.out",
                        output,
                    ],
                    capture_output=True,
                )
                self.assertEqual(proc.returncode, 0 if ok else 1)
                self.assertTrue(proc.stdout.strip())
                self.assertFalse(proc.stderr)
