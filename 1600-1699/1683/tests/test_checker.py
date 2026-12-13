"""Regression cases for candidate syntax and the checker diagnostic protocol."""

from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

CASES = [
    ("2\n", "1\n1\n", "1 1\n", True),
    ("2\n", "1\n1\n", "+1 +1\n", True),
    ("1\n", "0\n\n", "0\n\n", True),
    ("9\n", "4\n4 2 1 1\n", "4 4 2 1 1\n", True),
    ("2\n", "1\n1\n", "1 x\n", False),
    ("2\n", "1\n1\n", "x 1\n", False),
    ("2\n", "1\n1\n", "1 1_0\n", False),
    ("2\n", "1\n1\n", "1 2\n", False),
    ("2\n", "1\n1\n", "1 1 1\n", False),
    ("2\n", "1\n1\n", "\n", False),
]


class CheckerRegression(unittest.TestCase):
    def test_candidate_output_and_diagnostics(self):
        checker = Path(__file__).with_name("checker.py")
        for index, (source, expected, candidate, accepted) in enumerate(CASES):
            with self.subTest(case=index), tempfile.TemporaryDirectory() as temporary:
                root = Path(temporary)
                paths = [root / name for name in ("source.in", "expected.out", "candidate.out")]
                for path, text in zip(paths, (source, expected, candidate)):
                    path.write_text(text, encoding="utf-8")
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
