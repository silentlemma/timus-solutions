"""One entry per line is required; ordering is free and duplicates are significant."""

from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


class CheckerRegression(unittest.TestCase):
    def test_line_layout_and_duplicate_counts(self):
        checker = Path(__file__).with_name("checker.py")
        cases = [
            ("ab\nab\n", "ab\nab\n", True),
            ("ab\nab\n", "ab\nab", True),
            ("ab\nab\n", "ab\r\nab\r\n", True),
            ("ab\nac\n", "ac\nab\n", True),
            ("", "", True),
            ("", "\n", True),
            ("ab\nab\n", "ab ab\n", False),
            ("ab\nab\n", "ab\n", False),
            ("ab\nab\n", "ab\nab\n\n", False),
            ("ab\nab\n", "ab\nac\n", False),
            ("ab\n", b"\xff\n", False),
            ("ab\n", "a" * 5000 + "\n", False),
        ]
        for index, (expected, candidate, accepted) in enumerate(cases):
            with self.subTest(case=index), tempfile.TemporaryDirectory() as temporary:
                root = Path(temporary)
                paths = [root / name for name in ("source.in", "expected.out", "candidate.out")]
                entries = expected.split()
                names = entries or ["ba"]
                source = str(len(names)) + "\n" + "\n".join(names) + "\na\n"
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
