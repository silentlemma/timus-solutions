"""Literal finite-horizon minimax for every start pair of small valid arrays."""

from functools import lru_cache
import importlib.util
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("readable_game", ROOT / "2000_games.py")
READABLE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(READABLE)


def game(values):
    n = len(values)
    initial = sum(1 << i for i, value in enumerate(values) if value)

    @lru_cache(maxsize=None)
    def minimax(mask, first, second, player, remaining):
        if not mask or not remaining:
            return 0
        current = second if player else first
        reward = values[current] if mask >> current & 1 else 0
        rest = mask & ~(1 << current)
        outcomes = []
        for nxt in (current - 1, current + 1):
            if 0 <= nxt < n:
                result = minimax(
                    rest,
                    first if player else nxt,
                    nxt if player else second,
                    1 - player,
                    remaining - 1,
                )
                outcomes.append(result if player else reward + result)
        return min(outcomes) if player else max(outcomes)

    return lambda first, second: minimax(initial, first, second, 0, 4 * n)


class MinimaxTests(unittest.TestCase):
    def test_all_start_pairs_against_literal_actions(self):
        arrays = ([0] * 10, [2, 0, 0, 0, 3, 0, 0, 0, 0, 2], [0, 0, 1, 0, 0, 0, 2, 0, 0, 0])
        for values in arrays:
            oracle = game(values)
            for first in range(10):
                for second in range(10):
                    expected = oracle(first, second)
                    actual = READABLE.solve(values, first, second)
                    self.assertEqual(
                        actual, (expected, sum(values) - expected), (values, first, second)
                    )

    def test_positive_weight_can_be_collected_before_zero_cells_are_visited(self):
        values = [1] + [0] * 9
        self.assertEqual(game(values)(0, 9), 1)
        self.assertEqual(READABLE.solve(values, 0, 9), (1, 0))

    def test_stored_reference_totals_and_formula(self):
        tests = ROOT / "tests"
        for path in sorted(tests.glob("*.in")):
            tokens = list(map(int, path.read_text().split()))
            n = tokens[0]
            values = tokens[1 : n + 1]
            first, second = tokens[n + 1 :]
            actual = READABLE.solve(values, first - 1, second - 1)
            expected = tuple(map(int, path.with_suffix(".out").read_text().split()))
            self.assertEqual(sum(expected), sum(values), path.name)
            self.assertEqual(actual, expected, path.name)


if __name__ == "__main__":
    unittest.main()
