"""Check road-line syntax independently of valid-pair geometry."""

from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


class CheckerTests(unittest.TestCase):
    def check_output(self, answer):
        fixtures = Path(__file__).parent
        with tempfile.TemporaryDirectory() as temporary:
            output = Path(temporary) / "answer.out"
            output.write_text(answer, encoding="utf-8")
            return subprocess.run(
                [
                    sys.executable,
                    "-B",
                    str(fixtures / "checker.py"),
                    str(fixtures / "02.in"),
                    "-",
                    str(output),
                ],
                capture_output=True,
                text=True,
                check=False,
            )

    def test_two_roads_on_one_line_are_rejected(self):
        result = self.check_output("1 2 3 4\n")
        self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
        self.assertIn("one road per line", result.stdout)

    def test_one_road_across_two_lines_is_rejected(self):
        result = self.check_output("1\n2\n3 4\n")
        self.assertEqual(result.returncode, 1, result.stdout + result.stderr)

    def test_blank_line_inside_the_plan_is_rejected(self):
        result = self.check_output("1 2\n\n3 4\n")
        self.assertEqual(result.returncode, 1, result.stdout + result.stderr)

    def test_decimal_alternative_pairing_and_whitespace_are_accepted(self):
        result = self.check_output(" +1\t003 \n 2 +4\n\n")
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_crossing_plan_is_rejected(self):
        result = self.check_output("1 4\n2 3\n")
        self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
        self.assertIn("two roads cross", result.stdout)

    def test_embedded_underscore_is_rejected(self):
        result = self.check_output("0_1 2\n3 4\n")
        self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
        self.assertIn("decimal city indices", result.stdout)


if __name__ == "__main__":
    unittest.main()
