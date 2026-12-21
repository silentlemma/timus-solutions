"""Independent checks for equal blocks of distinct languages. Run directly."""

import io
import runpy
import sys
import unittest
from contextlib import redirect_stdout
from itertools import combinations, groupby, product
from pathlib import Path
from unittest.mock import patch

HERE = Path(__file__).resolve().parent
UNKNOWN = "unknown"
KNOWN = ("alpha", "beta")


def pairwise(words):
    known = [(i, w) for i, w in enumerate(words) if w != UNKNOWN]
    possible = []
    for count in range(1, len(words) + 1):
        width, remainder = divmod(len(words), count)
        if not remainder and all(
            (a == b) == (i // width == j // width) for (i, a), (j, b) in combinations(known, 2)
        ):
            possible.append(count)
    return possible


def exhaustive(words):
    gaps = [i for i, word in enumerate(words) if word == UNKNOWN]
    # One fresh language per unknown suffices up to renaming.
    alphabet = KNOWN + tuple("new" + chr(ord("a") + i) for i in range(len(gaps)))
    possible = set()
    filled = list(words)
    for assignment in product(alphabet, repeat=len(gaps)):
        for i, name in zip(gaps, assignment):
            filled[i] = name
        runs = [(name, len(list(group))) for name, group in groupby(filled)]
        if len({name for name, _ in runs}) == len(runs) and len({n for _, n in runs}) == 1:
            possible.add(len(runs))
    return sorted(possible)


def program(data):
    result = io.StringIO()
    with patch.object(sys, "stdin", io.StringIO(data)), redirect_stdout(result):
        runpy.run_path(str(HERE.parent / "1889_bruteforce.py"), run_name="__main__")
    return result.getvalue().split()


def answer(counts):
    return list(map(str, counts)) if counts else ["Igor", "is", "wrong."]


class LanguageTests(unittest.TestCase):
    def test_short_announcements(self):
        for size in range(2, 7):
            for words in product((*KNOWN, UNKNOWN), repeat=size):
                if all(w == UNKNOWN for w in words):
                    continue
                counts = pairwise(words)
                self.assertEqual(counts, exhaustive(words), words)
                data = "\n".join([str(size), *words]) + "\n"
                self.assertEqual(program(data), answer(counts), words)

    def test_stored(self):
        for path in HERE.glob("*.in"):
            data = path.read_text()
            size, *words = data.split()
            self.assertEqual(len(words), int(size))
            expected = answer(pairwise(words))
            self.assertEqual(path.with_suffix(".out").read_text().split(), expected, path)
            self.assertEqual(program(data), expected, path)


if __name__ == "__main__":
    unittest.main()
