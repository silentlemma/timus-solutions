"""Check the rejection messages that the local runner reads on stdout."""

import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


class CheckerTests(unittest.TestCase):
    def test_answers(self):
        here = Path(__file__).resolve().parent
        with tempfile.TemporaryDirectory() as directory:
            output = Path(directory) / "answer"
            args = [sys.executable, here / "checker.py", here / "01.in", here / "01.out", output]
            output.write_bytes((here / "01.out").read_bytes())
            subprocess.run(args, check=True)
            for answer in (b"\xc2\xb2", b"\xff", b"9" * 5000, b"0", b"6", b"4 4"):
                with self.subTest(answer=answer[:16]):
                    output.write_bytes(answer)
                    result = subprocess.run(args, capture_output=True, check=False)
                    self.assertEqual(result.returncode, 1)
                    self.assertTrue(result.stdout.strip())
                    self.assertLessEqual(len(result.stdout), 200)
                    self.assertFalse(result.stderr)

            # A structurally valid but suboptimal answer must fail on the objective.
            output.write_bytes(b"1")
            result = subprocess.run(args, capture_output=True, check=False)
            self.assertEqual(result.returncode, 1)
            self.assertEqual(result.stdout.strip(), b"student 1 pleases 2, but 3 is possible")
            self.assertFalse(result.stderr)

            # A different optimum from the stored answer is equally valid.
            args[2:4] = [here / "02.in", here / "02.out"]
            output.write_bytes(b"2")
            self.assertNotEqual(output.read_bytes(), args[3].read_bytes().strip())
            subprocess.run(args, check=True)
