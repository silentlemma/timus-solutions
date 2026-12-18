"""Explicit encounter table and exhaustive tiny queues, without index flags."""

from collections import deque
from itertools import product
import importlib.util
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("readable_traffic", ROOT / "2020_simulation.py")
READABLE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(READABLE)

PRIORITY = {
    ("F", "F"): (True, True),
    ("F", "L"): (True, False),
    ("F", "R"): (True, True),
    ("L", "F"): (False, True),
    ("L", "L"): (True, True),
    ("L", "R"): (False, True),
    ("R", "F"): (True, True),
    ("R", "L"): (True, False),
    ("R", "R"): (True, True),
}


def literal(south, north):
    south, north = deque(south), deque(north)
    elapsed = 0
    while south or north:
        go_south, go_north = (
            PRIORITY[south[0], north[0]] if south and north else (bool(south), bool(north))
        )
        if go_south:
            south.popleft()
        if go_north:
            north.popleft()
        elapsed += 1
    return elapsed


class PriorityTests(unittest.TestCase):
    def test_all_tiny_queue_pairs(self):
        words = [
            "".join(values) for length in range(1, 4) for values in product("FLR", repeat=length)
        ]
        for south in words:
            for north in words:
                expected = literal(south, north)
                self.assertEqual(READABLE.solve(south, north), expected, (south, north))
                self.assertEqual(READABLE.solve(north, south), expected, (south, north))

    def test_all_stored_expected_answers(self):
        for path in sorted((ROOT / "tests").glob("*.in")):
            south, north = path.read_text().split()
            expected = int(path.with_suffix(".out").read_text())
            self.assertEqual(literal(south, north), expected, path.name)
        self.assertEqual(literal("LFRL", "RRLF"), 6)
        self.assertEqual(literal("RFL", "FRL"), 3)


if __name__ == "__main__":
    unittest.main()
