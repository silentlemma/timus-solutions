"""Shortest paths from every solved board using physical layer turns."""

import io
import json
import runpy
import subprocess
import sys
import unittest
from collections import deque
from contextlib import redirect_stdout
from itertools import permutations
from pathlib import Path
from unittest.mock import patch

TESTS = Path(__file__).resolve().parent
SIDE = 4
HALF = SIDE // 2
BOARD_COUNT = 1536


def orbit(row, column):
    for _ in range(SIDE):
        yield row * SIDE + column
        row, column = column, SIDE - 1 - row


def distances():
    # A solved board is constant on each quadrant. All colour assignments work.
    result = {}
    quadrants = [(r // HALF) * HALF + c // HALF for r in range(SIDE) for c in range(SIDE)]
    for colours in permutations(range(1, SIDE + 1)):
        result[tuple(colours[q] for q in quadrants)] = 0
    queue = deque(result)
    layers = [tuple(orbit(r, c)) for r in range(HALF) for c in range(HALF)]
    while queue:
        board = queue.popleft()
        for layer in layers:
            for step in (-1, 1):
                neighbour = list(board)
                for i, cell in enumerate(layer):
                    neighbour[cell] = board[layer[(i + step) % SIDE]]
                state = tuple(neighbour)
                if state not in result:
                    result[state] = result[board] + 1
                    queue.append(state)
    return result


class OrbitTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.distance = distances()

    def test_examples_and_generated_boards(self):
        manifest = json.loads((TESTS / "tests.json").read_text(encoding="utf-8"))
        for case in manifest["cases"]:
            with self.subTest(case=case["name"]):
                if "generator" in case:
                    data = subprocess.check_output(
                        [sys.executable, "-B", str(TESTS / "gen.py"), *case["generator"].split()]
                    )
                else:
                    data = (TESTS / (case["name"] + ".in")).read_bytes()
                board = tuple(map(int, data.split()))
                self.assertIn(board, self.distance)
                if "generator" not in case:
                    answer = (TESTS / (case["name"] + ".out")).read_text(encoding="utf-8")
                    self.assertEqual(answer.split(), [str(self.distance[board])])

    def test_both_python_solutions(self):
        self.assertEqual(len(self.distance), BOARD_COUNT)
        for board, moves in self.distance.items():
            rows = [board[i : i + SIDE] for i in range(0, len(board), SIDE)]
            data = "".join(" ".join(map(str, row)) + "\n" for row in rows)
            for name in ("1878_implementation.py", "1878_math.py"):
                output = io.StringIO()
                with patch("sys.stdin", io.StringIO(data)), redirect_stdout(output):
                    runpy.run_path(str(TESTS.parent / name), run_name="__main__")
                self.assertEqual(output.getvalue().split(), [str(moves)], (board, name))
