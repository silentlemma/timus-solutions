"""Exercise malformed plans and multiple valid minimum-cost spanning trees."""

from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


class CheckerTests(unittest.TestCase):
    def check_output(self, candidate, case="01"):
        root = Path(__file__).parent
        with tempfile.TemporaryDirectory() as temporary:
            output = Path(temporary) / "answer.out"
            if isinstance(candidate, bytes):
                output.write_bytes(candidate)
            else:
                output.write_text(candidate, encoding="utf-8")
            return subprocess.run(
                [
                    sys.executable,
                    "-B",
                    str(root / "checker.py"),
                    str(root / (case + ".in")),
                    str(root / (case + ".out")),
                    str(output),
                ],
                capture_output=True,
                text=True,
                check=False,
            )

    def rejected(self, candidate, case="01"):
        result = self.check_output(candidate, case)
        self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
        self.assertTrue(result.stdout.strip())
        self.assertLessEqual(len(result.stdout), 200)
        self.assertNotIn("Traceback", result.stderr)
        return result.stdout

    def test_reference_and_different_optimal_tree_are_accepted(self):
        root = Path(__file__).parent
        for candidate in ((root / "01.out").read_text(), "7\n0d00\nd000\n000a\n00a0\n"):
            with self.subTest(candidate=candidate):
                result = self.check_output(candidate)
                self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
                self.assertTrue(result.stdout.strip(), "checker must explain a valid plan")

    def test_bad_integer_has_a_short_stdout_reason(self):
        for value in ("x", "7_0", "７", "9" * 4000, "9" * 5000):
            with self.subTest(value=value[:20]):
                self.rejected(value + "\n0a\na0\n", "02")

    def test_short_later_row_is_checked_before_symmetry(self):
        reason = self.rejected("7\n000a\n00d0\n0\na000\n")
        self.assertIn("row 3", reason)
        self.rejected("7\n000a\n00d00\n0d00\na000\n")

    def test_invalid_utf8_has_a_short_stdout_reason(self):
        self.assertIn("not valid UTF-8", self.rejected(b"\xff"))

    def test_semantically_wrong_plans_and_extra_tokens_are_rejected(self):
        for candidate in (
            "6\n000a\n00d0\n0d00\na000\n",
            "7\n000a\n0000\n0d00\na000\n",
            "7\n0a00\na000\n000a\n00a0\n",
            "7\n000a\n00d0\n0d00\na000\nextra",
        ):
            with self.subTest(candidate=candidate):
                self.rejected(candidate)


if __name__ == "__main__":
    unittest.main()
