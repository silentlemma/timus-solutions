"""Enumerate all white segments and remove proper subsets on tiny grids."""

from contextlib import redirect_stdout
from io import BytesIO, StringIO, TextIOWrapper
from pathlib import Path
import runpy
import sys
from unittest.mock import patch
import unittest

ROOT = Path(__file__).resolve().parents[1]


def definition(rows, columns, black):
    segments = set()
    for row in range(1, rows + 1):
        for left in range(1, columns + 1):
            for right in range(left, columns + 1):
                piece = frozenset((row, col) for col in range(left, right + 1))
                if not piece & black:
                    segments.add(piece)
    for column in range(1, columns + 1):
        for top in range(1, rows + 1):
            for bottom in range(top, rows + 1):
                piece = frozenset((row, column) for row in range(top, bottom + 1))
                if not piece & black:
                    segments.add(piece)
    return sum(not any(piece < other for other in segments) for piece in segments)


def readable(rows, columns, black):
    raw = (
        f"{rows} {columns} {len(black)}\n" + "".join(f"{row} {column}\n" for row, column in black)
    ).encode()
    result = StringIO()
    with TextIOWrapper(BytesIO(raw), encoding="ascii") as stream:
        with patch.object(sys, "stdin", stream), redirect_stdout(result):
            runpy.run_path(str(ROOT / "1628_implementation.py"), run_name="__main__")
    return int(result.getvalue().strip())


class MaximalTests(unittest.TestCase):
    def test_every_mask_on_tiny_grids_against_actual_basic(self):
        for rows in range(1, 4):
            for columns in range(1, 4):
                cells = [(r, c) for r in range(1, rows + 1) for c in range(1, columns + 1)]
                for mask in range(1 << len(cells)):
                    black = [cell for i, cell in enumerate(cells) if mask >> i & 1]
                    expected = definition(rows, columns, set(black))
                    self.assertEqual(
                        readable(rows, columns, black), expected, (rows, columns, mask)
                    )
                    if len(black) > 1:
                        self.assertEqual(readable(rows, columns, list(reversed(black))), expected)

    def test_small_stored_references_and_large_uniform_grids(self):
        for path in sorted((ROOT / "tests").glob("*.in")):
            values = list(map(int, path.read_text().split()))
            rows, columns, count = values[:3]
            self.assertEqual(len(values), 3 + 2 * count)
            black = set(zip(values[3::2], values[4::2]))
            self.assertEqual(len(black), count)
            if rows * columns <= 25:
                expected = definition(rows, columns, black)
            elif count == 0:
                expected = rows + columns if min(rows, columns) > 1 else 1
            elif count == rows * columns:
                expected = 0
            else:
                continue
            self.assertEqual(int(path.with_suffix(".out").read_text()), expected, path.name)
        self.assertEqual(readable(30000, 30000, []), 60000)
        self.assertEqual(readable(1, 30000, []), 1)
        self.assertEqual(readable(30000, 1, []), 1)
        black = [(r, c) for r in (1, 2) for c in range(1, 30001)]
        self.assertEqual(readable(2, 30000, black), 0)


if __name__ == "__main__":
    unittest.main()
