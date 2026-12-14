"""Keep code-name choices semantic while enforcing the specified line layout."""

from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

POSSIBLE = "2\naa ab ac\nba bb bc\n1 2\n"
IMPOSSIBLE = "2\nxa xb xc\naa ab ac\n1 2\n"


class CheckerRegression(unittest.TestCase):
    def test_layout_choices_and_short_rejection_reasons(self):
        checker = Path(__file__).with_name("checker.py")
        cases = [
            (POSSIBLE, "aa\nba\n", "aa\nba\n", True),
            (POSSIBLE, "aa\nba\n", "ab\nbb\n", True),
            (POSSIBLE, "aa\nba\n", "aa\r\nba\r\n", True),
            (POSSIBLE, "aa\nba\n", "aa ba\n", False),
            (POSSIBLE, "aa\nba\n", "aa\nba\n\n", False),
            (POSSIBLE, "aa\nba\n", b"\xff\nba\n", False),
            (POSSIBLE, "aa\nba\n", "x" * 5000 + "\nba\n", False),
            (IMPOSSIBLE, "IMPOSSIBLE\n", "IMPOSSIBLE\n", True),
            (IMPOSSIBLE, "IMPOSSIBLE\n", "IMPOSSIBLE\n\n", False),
        ]
        for index, (source, expected, candidate, accepted) in enumerate(cases):
            with self.subTest(case=index), tempfile.TemporaryDirectory() as temporary:
                root = Path(temporary)
                paths = [root / name for name in ("source.in", "expected.out", "candidate.out")]
                for path, text in zip(paths, (source, expected, candidate)):
                    path.write_bytes(text if isinstance(text, bytes) else text.encode("utf-8"))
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
