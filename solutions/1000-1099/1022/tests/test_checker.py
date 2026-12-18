"""Validate decimal output grammar while accepting alternative valid orders."""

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

    def test_embedded_underscore_is_rejected(self):
        fixtures = Path(__file__).parent
        network = (fixtures / "07.in").read_text("utf-8")
        answer = (fixtures / "07.out").read_text("utf-8").replace("10", "1_0")
        result = self.check_output(network, answer)
        self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
        self.assertIn("non-integer token", result.stdout)

    def test_signed_decimal_alternative_order_and_whitespace_are_accepted(self):
        result = self.check_output("2\n0\n0\n", "\n +2\t0001 \n")
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)


if __name__ == "__main__":
    unittest.main()
