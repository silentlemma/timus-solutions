"""Candidate-output failures must retain short stdout explanations."""

from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


class CheckerTests(unittest.TestCase):
    def check_output(self, source, answer):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            inp, output = root / "input.in", root / "answer.out"
            inp.write_text(source, encoding="utf-8")
            if isinstance(answer, bytes):
                output.write_bytes(answer)
            else:
                output.write_text(answer, encoding="utf-8")
            return subprocess.run(
                [
                    sys.executable,
                    "-X",
                    "utf8",
                    "-B",
                    str(Path(__file__).with_name("checker.py")),
                    str(inp),
                    "-",
                    str(output),
                ],
                capture_output=True,
                text=True,
                encoding="utf-8",
                check=False,
            )

    def test_invalid_utf8_has_a_short_stdout_reason(self):
        result = self.check_output("1\n1\n", b"\xff")
        self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
        self.assertIn("not valid UTF-8", result.stdout)
        self.assertNotIn("Traceback", result.stderr)

    def test_digit_like_and_underscore_tokens_have_a_short_reason(self):
        for answer in ("²", "0_1"):
            with self.subTest(answer=answer):
                result = self.check_output("1\n1\n", answer)
                self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
                self.assertTrue(result.stdout.strip())
                self.assertLess(len(result.stdout), 120)
                self.assertNotIn("Traceback", result.stderr)

    def test_conversion_limit_has_a_short_reason(self):
        result = self.check_output("1\n1\n", "1" * 5000)
        self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
        self.assertIn("decimal sign number", result.stdout)
        self.assertNotIn("Traceback", result.stderr)

    def test_alternative_decimal_spellings_and_whitespace_are_accepted(self):
        result = self.check_output("2\n2 1\n", "\n+01\t2\n001\n")
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_suboptimal_valid_permutation_is_rejected(self):
        result = self.check_output("2\n2 2\n", "1 1 2 2\n")
        self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
        self.assertIn("equal neighbours", result.stdout)


if __name__ == "__main__":
    unittest.main()
