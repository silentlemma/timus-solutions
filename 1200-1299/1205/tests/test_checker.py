"""Check routes near the binary64 upper limit with the standalone checker."""

import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

CHECKER = Path(__file__).with_name("checker.py")
NETWORK = """0.5 1
4
0 0
1.7976931348623151e308 0
1.7976931348623154e308 0
1.7976931348623157e308 0
1 2
2 3
3 4
1 4
0 0
0 0
1.7976931348623157e308 0
"""
DIRECT = "1.7976931348623157e308\n2 1 4\n"
VIA = "1.7976931348623157e308\n4 1 2 3 4\n"


class RouteTests(unittest.TestCase):
    def check_route(self, network, reference, candidate, expected):
        with tempfile.TemporaryDirectory() as directory:
            paths = [Path(directory) / name for name in ("input", "reference", "candidate")]
            for path, text in zip(paths, (network, reference, candidate), strict=True):
                path.write_text(text, encoding="ascii")
            result = subprocess.run(
                [sys.executable, CHECKER, *paths], capture_output=True, text=True, check=False
            )
            self.assertEqual(result.stderr, "")
            self.assertEqual(result.returncode, expected, result.stdout)

    def test_equal_routes(self):
        for candidate in (DIRECT, VIA):
            with self.subTest(candidate=candidate):
                self.check_route(NETWORK, DIRECT, candidate, 0)

    def test_impossibly_fast_walk(self):
        network = CHECKER.with_name("13.in").read_text(encoding="ascii")
        reference = CHECKER.with_name("13.out").read_text(encoding="ascii")
        self.check_route(network, reference, "8e307\n0\n", 1)
