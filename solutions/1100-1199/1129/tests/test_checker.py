"""Regression tests for the colouring checker's acceptance of complete outputs."""

import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


class CheckerTests(unittest.TestCase):
    def accepts(self, data, answer):
        checker = Path(__file__).with_name("checker.py")
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            paths = [root / name for name in ("input", "expected", "answer")]
            for path, text in zip(paths, (data, "", answer)):
                path.write_text(text, encoding="utf-8")
            result = subprocess.run(
                [sys.executable, str(checker), *map(str, paths)],
                capture_output=True,
                text=True,
                check=False,
            )
        return result.returncode == 0

    def test_self_doors_need_opposite_colours(self):
        data = "2\n4 1 1 2 2\n4 1 1 2 2\n"
        self.assertTrue(self.accepts(data, "G Y G Y\nG Y G Y\n"))
        # Both rooms are balanced and cross-room doors agree, but self-doors fail.
        self.assertFalse(self.accepts(data, "G G Y Y\nG G Y Y\n"))

    def test_every_empty_room_has_a_row(self):
        for n in (1, 2, 3):
            with self.subTest(rooms=n):
                data = str(n) + "\n" + "0\n" * n
                self.assertTrue(self.accepts(data, "\n" * n))
                self.assertFalse(self.accepts(data, "\n" * (n - 1)))

    def test_trailing_empty_room_is_not_inferred(self):
        data = "3\n1 2\n1 1\n0\n"
        self.assertTrue(self.accepts(data, "G\nY\n\n"))
        self.assertFalse(self.accepts(data, "G\nY\n"))

    def test_last_nonempty_row_needs_no_terminal_newline(self):
        self.assertTrue(self.accepts("2\n1 2\n1 1\n", "G\nY"))

    def test_other_invalid_outputs_remain_rejected(self):
        data = "2\n1 2\n1 1\n"
        for answer in ("G\nG\n", "X\nY\n", "G Y\nY\n", "Impossible\n", "G\nY\nG\n"):
            with self.subTest(answer=answer):
                self.assertFalse(self.accepts(data, answer))


if __name__ == "__main__":
    unittest.main()
