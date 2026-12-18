"""Reject duplicate cables without forbidding cyclic plans or free whitespace."""

from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


class CheckerTests(unittest.TestCase):
    def check_output(self, network, answer):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            source = root / "input.in"
            output = root / "answer.out"
            source.write_text(network, encoding="utf-8")
            if isinstance(answer, bytes):
                output.write_bytes(answer)
            else:
                output.write_text(answer, encoding="utf-8")
            return subprocess.run(
                [
                    sys.executable,
                    "-B",
                    str(Path(__file__).with_name("checker.py")),
                    str(source),
                    "-",
                    str(output),
                ],
                capture_output=True,
                text=True,
                check=False,
            )

    def test_invalid_utf8_has_a_short_stdout_reason(self):
        result = self.check_output("2 1\n1 2 1\n", b"\xff")
        self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
        self.assertIn("not valid UTF-8", result.stdout)
        self.assertNotIn("Traceback", result.stderr)

    def test_repeated_cable_in_either_orientation_is_rejected(self):
        network = "5 4\n1 2 3\n2 3 1\n3 4 4\n4 5 2\n"
        for repeated in ("1 2", "2 1"):
            with self.subTest(repeated=repeated):
                result = self.check_output(network, "4 5 1 2 2 3 3 4 4 5 " + repeated)
                self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
                self.assertIn("selected more than once", result.stdout)

    def test_valid_tree_with_single_line_output_is_accepted(self):
        result = self.check_output(
            "5 4\n1 2 3\n2 3 1\n3 4 4\n4 5 2\n",
            "4 4 1 2 2 3 3 4 4 5\n",
        )
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_distinct_optimal_cycle_is_accepted(self):
        result = self.check_output("3 3\n1 2 1\n2 3 1\n3 1 1\n", "1 3\n1 2 2 3 3 1\n")
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_embedded_underscore_is_rejected(self):
        result = self.check_output("2 1\n1 2 1000000\n", "1_000_000 1 1 2\n")
        self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
        self.assertIn("decimal integer", result.stdout)

    def test_signed_decimal_and_whitespace_are_accepted(self):
        result = self.check_output("2 1\n1 2 1000000\n", "\n+1000000 +1\n+1\t+2\n")
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)


if __name__ == "__main__":
    unittest.main()
