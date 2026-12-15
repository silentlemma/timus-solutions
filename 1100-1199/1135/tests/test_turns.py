"""Literal synchronous transitions, independent of the inversion shortcut."""

from itertools import product
from pathlib import Path
import random
import unittest


def synchronous(row):
    total = seconds = 0
    while True:
        starts = [i for i in range(len(row) - 1) if row[i : i + 2] == "><"]
        if not starts:
            return total, seconds
        values = list(row)
        for i in starts:
            values[i], values[i + 1] = "<", ">"
        row = "".join(values)
        total += len(starts)
        seconds += 1


def pair_count(row):
    return sum(left == ">" and right == "<" for i, left in enumerate(row) for right in row[i + 1 :])


class TurnTests(unittest.TestCase):
    def test_all_short_rows(self):
        for length in range(1, 9):
            for values in product("<>", repeat=length):
                row = "".join(values)
                self.assertEqual(synchronous(row)[0], pair_count(row), row)

    def test_seeded_rows_and_pair_vs_second_distinction(self):
        rng = random.Random(1135)
        for _ in range(200):
            row = "".join(rng.choice("<>") for _ in range(rng.randint(1, 300)))
            self.assertEqual(synchronous(row)[0], pair_count(row))
        self.assertEqual(synchronous(">>><<<"), (9, 5))

    def test_stored_reference_counts(self):
        root = Path(__file__).resolve().parent
        for path in sorted(root.glob("*.in")):
            words = path.read_text().split()
            count = int(words[0])
            row = "".join(words[1:])
            self.assertEqual(len(row), count, path.name)
            self.assertTrue(set(row) <= {"<", ">"})
            self.assertEqual(synchronous(row)[0], int(path.with_suffix(".out").read_text()))


if __name__ == "__main__":
    unittest.main()
