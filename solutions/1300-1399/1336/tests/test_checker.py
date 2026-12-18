"""Invalid candidate numbers must be rejected with short, traceback-free reasons."""

from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


class CheckerRegression(unittest.TestCase):
    def test_candidate_conversion_and_diagnostic_protocol(self):
        checker = Path(__file__).with_name("checker.py")
        cases = [
            ("1 1\n", False),
            ("1\n1", True),
            ("1\r\n1\r\n", True),
            ("1\n1\n\n", False),
            ("1\n1\n", True),
            ("²\n1\n", False),
            ("9" * 5000 + "\n1\n", False),
            ("1_0\n1\n", False),
            ("0\n1\n", False),
            (str(10**100 + 1) + "\n1\n", False),
            ("1 1 1\n", False),
            ("2\n1\n", False),
            (b"\xff\n1\n", False),
        ]
        for index, (candidate, accepted) in enumerate(cases):
            with self.subTest(case=index), tempfile.TemporaryDirectory() as temporary:
                root = Path(temporary)
                source, expected, output = [root / name for name in ("in", "out", "candidate")]
                source.write_text("1\n", encoding="utf-8")
                expected.write_text("1\n1\n", encoding="utf-8")
                output.write_bytes(
                    candidate if isinstance(candidate, bytes) else candidate.encode("utf-8")
                )
                result = subprocess.run(
                    [sys.executable, str(checker), str(source), str(expected), str(output)],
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
