"""Reject whole-square and scale-dependent area errors near a corner."""

from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


class CheckerTests(unittest.TestCase):
    def check_output(self, answer):
        root = Path(__file__).parent
        with tempfile.TemporaryDirectory() as temporary:
            output = Path(temporary) / "answer.out"
            if isinstance(answer, bytes):
                output.write_bytes(answer)
            else:
                output.write_text(answer, encoding="utf-8")
            return subprocess.run(
                [
                    sys.executable,
                    "-B",
                    str(root / "checker.py"),
                    str(root / "08.in"),
                    str(root / "08.out"),
                    str(output),
                ],
                capture_output=True,
                text=True,
                check=False,
            )

    def test_invalid_utf8_has_a_short_stdout_reason(self):
        result = self.check_output(b"\xff")
        self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
        self.assertIn("not valid UTF-8", result.stdout)
        self.assertNotIn("Traceback", result.stderr)

    def test_premature_whole_square_is_rejected(self):
        result = self.check_output("10000.000\n")
        self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
        self.assertIn("absolute area error", result.stdout)

    def test_rounded_reference_and_equivalent_notation_are_accepted(self):
        for answer in ("9997.973\n", " +9.997973e3 \n"):
            with self.subTest(answer=answer):
                result = self.check_output(answer)
                self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_absolute_tolerance_does_not_scale_with_area(self):
        for answer, code in (("9997.9741", 0), ("9997.9742", 1), ("9997.9718", 1)):
            with self.subTest(answer=answer):
                result = self.check_output(answer)
                self.assertEqual(result.returncode, code, result.stdout + result.stderr)

    def test_high_precision_values_outside_either_endpoint_are_rejected(self):
        for answer in (
            "9997.9741000000000000000000000000001",
            "9997.9718999999999999999999999999999",
        ):
            with self.subTest(answer=answer):
                result = self.check_output(answer)
                self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
                self.assertIn("absolute area error", result.stdout)

    def test_nonfinite_malformed_and_extra_tokens_are_rejected(self):
        for answer in ("NaN", "Infinity", "9_997.973", "9997.973 0", ""):
            with self.subTest(answer=answer):
                result = self.check_output(answer)
                self.assertEqual(result.returncode, 1, result.stdout + result.stderr)


if __name__ == "__main__":
    unittest.main()
