"""Check schedules by subset enumeration, independently of greedy or chain DP."""

from contextlib import redirect_stdout
from io import StringIO
from itertools import combinations
from pathlib import Path
import random
import runpy
import sys
import tempfile
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]


def brute(segments):
    best = []
    for mask in range(1 << len(segments)):
        chosen = sorted(segment for i, segment in enumerate(segments) if mask >> i & 1)
        if len(chosen) > len(best) and all(b <= c for (_, b), (c, _) in zip(chosen, chosen[1:])):
            best = chosen
    return best


def encoded(segments):
    return str(len(segments)) + "\n" + "".join(f"{a} {b}\n" for a, b in segments)


def checker(segments, answer):
    with tempfile.TemporaryDirectory() as temporary:
        inp, out = Path(temporary) / "input", Path(temporary) / "output"
        inp.write_text(encoded(segments), encoding="ascii")
        out.write_text(answer, encoding="ascii")
        with patch.object(sys, "argv", ["checker", str(inp), "unused", str(out)]):
            reason = StringIO()
            code = 0
            with redirect_stdout(reason):
                try:
                    runpy.run_path(str(ROOT / "tests/checker.py"), run_name="__main__")
                except SystemExit as error:
                    code = error.code
            if not reason.getvalue().strip():
                raise AssertionError("checker must print a short verdict reason")
    return code == 0


class SubsetTests(unittest.TestCase):
    def test_subset_optima_and_readable_source(self):
        rng = random.Random(1112)
        universe = list(combinations(range(-3, 4), 2))
        for size in range(1, 10):
            for _ in range(20):
                segments = rng.choices(universe, k=size)
                expected = brute(segments)
                output = StringIO()
                with (
                    patch.object(sys, "stdin", StringIO(encoded(segments))),
                    redirect_stdout(output),
                ):
                    runpy.run_path(str(ROOT / "1112_greedy.py"), run_name="__main__")
                actual = output.getvalue()
                self.assertEqual(int(actual.split()[0]), len(expected), segments)
                self.assertTrue(checker(segments, actual), segments)

    def test_stored_small_answers(self):
        for path in sorted((ROOT / "tests").glob("*.in")):
            values = list(map(int, path.read_text().split()))
            segments = list(zip(values[1::2], values[2::2]))
            self.assertEqual(len(segments), values[0], path.name)
            if len(segments) <= 14:
                self.assertEqual(
                    int(path.with_suffix(".out").read_text().split()[0]),
                    len(brute(segments)),
                    path.name,
                )
            self.assertTrue(checker(segments, path.with_suffix(".out").read_text()), path.name)

    def test_reject_invalid_outputs(self):
        segments = [(-3, 0), (0, 2), (-2, 1)]
        for invalid in (
            "",
            "oops",
            "1\n-3 0\n",
            "2\n-3 0\n-2 1\n",
            "2\n0 2\n-3 0\n",
            "2\n-3 0\n0 3\n",
            "-1\n",
            "2 -3 0 0 2",
            "2\n-3  0\n0 2\n",
            "2\n-3\t0\n0 2\n",
        ):
            self.assertFalse(checker(segments, invalid), invalid)
        self.assertTrue(checker(segments, "2\n-3 0\n0 2\n"))


if __name__ == "__main__":
    unittest.main()
