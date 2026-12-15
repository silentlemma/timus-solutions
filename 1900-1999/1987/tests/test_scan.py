"""Check small laminar families by scanning all intervals for each point."""

import importlib.util
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


READABLE = load("readable_intervals", ROOT / "1987_greedy.py")
GENERATOR = load("interval_families", ROOT / "tests/gen.py")


def scan(segments, points):
    return [
        min(((b - a, i + 1) for i, (a, b) in enumerate(segments) if a <= p <= b), default=(0, -1))[
            1
        ]
        for p in points
    ]


def validate(segments, points):
    assert segments == sorted(segments, key=lambda pair: (pair[0], -pair[1]))
    assert len(set(segments)) == len(segments)
    assert points == sorted(points)
    assert all(1 <= a < b <= 10**9 for a, b in segments)
    assert all(1 <= p <= 10**9 for p in points)
    for i, (a, b) in enumerate(segments):
        for c, d in segments[i + 1 :]:
            assert b < c or d < a or a <= c < d <= b or c <= a < b <= d


class ScanTests(unittest.TestCase):
    def test_seeded_small_laminar_families(self):
        for seed in range(60):
            segments, points = GENERATOR.generate(seed, "small")
            validate(segments, points)
            left, right = zip(*segments)
            self.assertEqual(READABLE.locate(left, right, points), scan(segments, points), seed)

    def test_small_stored_answers(self):
        for path in sorted((ROOT / "tests").glob("*.in")):
            data = list(map(int, path.read_text().split()))
            n = data[0]
            segments = list(zip(data[1 : 1 + 2 * n : 2], data[2 : 1 + 2 * n : 2]))
            m, *points = data[1 + 2 * n :]
            self.assertEqual(len(points), m, path.name)
            if n * m <= 1000000 and n <= 200:
                validate(segments, points)
                self.assertEqual(
                    scan(segments, points),
                    list(map(int, path.with_suffix(".out").read_text().split())),
                    path.name,
                )


if __name__ == "__main__":
    unittest.main()
