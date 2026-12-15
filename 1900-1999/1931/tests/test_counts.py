"""Exhaustive ranks and constructive checker acceptance, independent counters."""

import importlib.util
from itertools import permutations
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


READABLE = load("readable_counts", ROOT / "1931_simulation.py")
CHECKER = load("candidate_counts", ROOT / "tests/checker.py")


def counts(values):
    result = [0] * len(values)
    for newcomer in range(1, len(values)):
        incumbent = min(range(newcomer), key=lambda i: values[i])
        result[incumbent] += 1
        result[newcomer] += 1
    return result


class CountTests(unittest.TestCase):
    def test_all_permutations(self):
        for size in range(1, 8):
            for values in permutations(range(1, size + 1)):
                literal = counts(values)
                chosen = READABLE.most_compared(values)
                self.assertTrue(1 <= chosen <= size, values)
                self.assertEqual(literal[chosen - 1], max(literal), values)
                self.assertEqual(CHECKER.comparison_counts(values), literal)

    def test_small_stored_answers(self):
        for path in sorted((ROOT / "tests").glob("*.in")):
            n, *values = map(int, path.read_text().split())
            self.assertEqual(len(values), n, path.name)
            if n <= 200:
                literal = counts(values)
                chosen = int(path.with_suffix(".out").read_text())
                self.assertTrue(1 <= chosen <= n, path.name)
                self.assertEqual(literal[chosen - 1], max(literal), path.name)

    def test_tied_and_invalid_output(self):
        values = [3, 2, 1, 4]
        for output in ("2", "3\n"):
            self.assertTrue(CHECKER.check(values, output)[0])
        for output in ("", "word", "0", "5", "1", "4", "2 3", "2.0"):
            self.assertFalse(CHECKER.check(values, output)[0], output)
        self.assertTrue(CHECKER.check([10**9], "1")[0])
        two_digit_winner = list(range(2, 11)) + [1] + list(range(11, 20))
        self.assertTrue(CHECKER.check(two_digit_winner, "10")[0])
        self.assertFalse(CHECKER.check(two_digit_winner, "1_0")[0])
        self.assertFalse(CHECKER.check(two_digit_winner, "１０")[0])

    def test_reject_invalid_utf8_without_traceback(self):
        import subprocess
        import sys
        import tempfile

        with tempfile.TemporaryDirectory() as temporary:
            inp, out = Path(temporary) / "input", Path(temporary) / "output"
            inp.write_text("1\n9\n", encoding="ascii")
            out.write_bytes(b"\xff")
            result = subprocess.run(
                [sys.executable, str(ROOT / "tests/checker.py"), str(inp), "unused", str(out)],
                capture_output=True,
            )
        self.assertEqual(result.returncode, 1)
        self.assertNotIn(b"Traceback", result.stderr)


if __name__ == "__main__":
    unittest.main()
