"""Enumerate legal shifts independently, including raw high bytes."""

import subprocess
import sys
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

HERE = Path(__file__).parent


class RotationTest(unittest.TestCase):
    def test_examples(self):
        for path in HERE.glob("*.in"):
            n, s, t = path.read_text("utf8").encode("latin1").split()
            self.assertEqual(len(s), int(n))
            self.assertEqual(len(t), int(n))
            answers = {i for i in range(len(s)) if s[-i:] + s[:-i] == t}
            self.assertIn(int(path.with_suffix(".out").read_bytes()), answers or {-1})

    def test_witness(self):
        with TemporaryDirectory() as work:
            data, answer, output = (Path(work) / x for x in ("input", "answer", "output"))
            for s, t, expected, valid, invalid in (
                (
                    b"abab",
                    b"abab",
                    0,
                    [b"0", b"2"],
                    [b"1", b"4", b"-1", b"0_0", b"0 2", b"\xff", b"9" * 5000],
                ),
                (b"\x85\xa0\xff", b"\xff\x85\xa0", 1, [b"1"], [b"0", b"2"]),
                (b"abc", b"acb", -1, [b"-1"], [b"0", b""]),
            ):
                data.write_bytes(b"%d\n%s\n%s\n" % (len(s), s, t))
                answer.write_text(str(expected))
                for token in valid + invalid:
                    output.write_bytes(token)
                    proc = subprocess.run(
                        [sys.executable, HERE / "checker.py", data, answer, output],
                        capture_output=True,
                    )
                    self.assertEqual(proc.returncode, 0 if token in valid else 1)
                    self.assertFalse(proc.stderr)
                    self.assertTrue(0 < len(proc.stdout.strip()) <= 200)
