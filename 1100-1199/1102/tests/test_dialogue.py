"""Check stored answers by forward prefix reachability."""

import unittest
from itertools import product
from pathlib import Path

WORDS = ("out", "output", "puton", "in", "input", "one")


def accepts(line):
    good = [True] + [False] * len(line)
    for i in range(len(line)):
        if good[i]:
            for word in WORDS:
                if line.startswith(word, i):
                    good[i + len(word)] = True
    return good[-1]


class DialogueTest(unittest.TestCase):
    def test_answers(self):
        seen = set()
        for path in Path(__file__).parent.glob("*.in"):
            count, *lines = path.read_text().splitlines()
            self.assertEqual(len(lines), int(count))
            seen.update(lines)
            expected = ["YES" if accepts(line) else "NO" for line in lines]
            self.assertEqual(expected, path.with_suffix(".out").read_text().split())
        for size in range(1, 4):
            for parts in product(WORDS, repeat=size):
                self.assertIn("".join(parts), seen)
