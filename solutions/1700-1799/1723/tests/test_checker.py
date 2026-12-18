"""Malformed candidate output must produce a bounded rejection diagnostic."""

from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


class CheckerRegression(unittest.TestCase):
    def test_optimal_substrings_and_candidate_diagnostics(self):
        checker = Path(__file__).with_name("checker.py")
        cases = [
            (b"a\n", True),
            (b"b\n", True),
            (b"ab\n", True),
            (b"a b\n", False),
            (b"aa\n", False),
            (b"ba\n", False),
            (b"c\n", False),
            (b"\xff\n", False),
            (b"x" * 5000 + b"\n", False),
        ]
        for candidate, accepted in cases:
            with self.subTest(candidate=candidate[:20]), tempfile.TemporaryDirectory() as temporary:
                root = Path(temporary)
                paths = [root / name for name in ("source.in", "expected.out", "candidate.out")]
                values = (b"abab\n", b"a\n", candidate)
                for path, value in zip(paths, values):
                    path.write_bytes(value)
                result = subprocess.run(
                    [sys.executable, str(checker), *map(str, paths)],
                    capture_output=True,
                    text=True,
                    check=False,
                )
                if accepted:
                    self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
                else:
                    self.assertNotEqual(result.returncode, 0)
                    self.assertTrue(result.stdout.strip())
                    self.assertLessEqual(len(result.stdout.strip()), 200)
                    self.assertNotIn("Traceback", result.stderr)


if __name__ == "__main__":
    unittest.main()
