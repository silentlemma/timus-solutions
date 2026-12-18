"""Exercise line layout separately from the full-size constructive task tests."""

import contextlib
import importlib.util
import io
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch


class CheckerRegression(unittest.TestCase):
    def test_exact_single_line_and_optional_final_terminator(self):
        path = Path(__file__).with_name("checker.py")
        spec = importlib.util.spec_from_file_location("sequence_checker", path)
        checker = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(checker)
        cases = [
            ("abc", True),
            ("abc\n", True),
            ("abc\r\n", True),
            ("\nabc", False),
            ("abc\n\n", False),
            ("abc\n\n\n", False),
            (" abc", False),
            ("abc ", False),
            ("a\nbc", False),
            ("Abc", False),
            ("aaa", False),
            (b"\xffbc", False),
        ]
        for candidate, accepted in cases:
            with self.subTest(candidate=candidate), tempfile.TemporaryDirectory() as temporary:
                output = Path(temporary) / "candidate.out"
                output.write_bytes(
                    candidate if isinstance(candidate, bytes) else candidate.encode("utf-8")
                )
                diagnostic = io.StringIO()
                with (
                    patch.object(checker, "LENGTH", 3),
                    patch.object(checker, "LIMITS", {1: 1, 2: 1, 3: 1}),
                    patch.object(sys, "argv", [str(path), "unused", "unused", str(output)]),
                    contextlib.redirect_stdout(diagnostic),
                ):
                    if accepted:
                        checker.main()
                        self.assertEqual(diagnostic.getvalue(), "")
                    else:
                        with self.assertRaises(SystemExit) as failure:
                            checker.main()
                        self.assertEqual(failure.exception.code, 1)
                        self.assertTrue(diagnostic.getvalue().strip())


if __name__ == "__main__":
    unittest.main()
