"""Regressions for route correctness and the required two-line output layout."""

from itertools import permutations
from pathlib import Path
import unittest

from checker import check


class CheckerTests(unittest.TestCase):
    def test_correct_two_line_output_accepts_ordinary_whitespace(self):
        distance = [[0] * 5 for _ in range(5)]
        for data in (b"0\n1 2 3 4 5\n", b" \r\n 0 \r\n1 2 3 4 5 \r\n "):
            with self.subTest(data=data):
                self.assertTrue(check(distance, data))

    def test_cost_requires_ascii_decimal_digits(self):
        distance = [[0 if a == b else 10000 for b in range(5)] for a in range(5)]
        self.assertTrue(check(distance, b"40000\n1 2 3 4 5\n"))
        self.assertFalse(check(distance, b"40_000\n1 2 3 4 5\n"))
        self.assertFalse(check(distance, "４００００\n1 2 3 4 5\n".encode()))

    def test_all_permutations_against_the_four_legal_routes(self):
        legal = {
            (1, 2, 3, 4, 5),
            (1, 3, 2, 4, 5),
            (1, 3, 4, 2, 5),
            (1, 4, 3, 2, 5),
        }
        suboptimal = 0
        for fixture in sorted(Path(__file__).parent.glob("*.in")):
            values = list(map(int, fixture.read_text().split()))
            distance = [values[i : i + 5] for i in range(0, 25, 5)]

            def cost(route):
                return sum(distance[a - 1][b - 1] for a, b in zip(route, route[1:]))

            best = min(map(cost, legal))
            for route in permutations(range(1, 6)):
                actual = cost(route)
                expected = route in legal and actual == best
                suboptimal += route in legal and actual > best
                output = f"{actual}\n{' '.join(map(str, route))}\n".encode()
                with self.subTest(fixture=fixture.name, route=route):
                    self.assertEqual(check(distance, output), expected)
        # This specifically exercises an honest witness/cost that misses the optimum.
        self.assertGreater(suboptimal, 0)

    def test_invalid_layout_or_witness_is_rejected(self):
        distance = [[0] * 5 for _ in range(5)]
        for data in (
            b"0 1 2 3 4 5\n",
            b"0\n1 2 3\n4 5\n",
            b"0 1\n2 3 4 5\n",
            b"0\n1 2 3 4\n",
            b"0\n1 2 3 4 5 5\n",
            b"wrong\n1 2 3 4 5\n",
            b"1\n1 2 3 4 5\n",
            b"0\n1 2 4 3 5\n",
            b"0\n1 2 2 4 5\n",
            b"",
        ):
            with self.subTest(data=data):
                self.assertFalse(check(distance, data))


if __name__ == "__main__":
    unittest.main()
