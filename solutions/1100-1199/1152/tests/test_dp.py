"""Independent dense-state answers, circular reachability and recursion witnesses."""

from collections import deque
from pathlib import Path
import json
import unittest


def shots(n):
    return [(1 << ((i - 1) % n)) | (1 << i) | (1 << ((i + 1) % n)) for i in range(n)]


def bottom_up(weights):
    n = len(weights)
    moves = shots(n)
    count = 1 << n
    living = [0] * count
    answer = [0] * count
    for mask in range(1, count):
        bit = mask & -mask
        living[mask] = living[mask ^ bit] + weights[bit.bit_length() - 1]
        answer[mask] = min(
            living[rest] + answer[rest] for move in moves if (rest := mask & ~move) != mask
        )
    return answer[-1]


class MaskOracleTests(unittest.TestCase):
    def test_small_stored_answers_by_dense_bottom_up_table(self):
        root = Path(__file__).parent
        manifest = json.loads((root / "tests.json").read_bytes())
        checked = 0
        for case in manifest["cases"]:
            if "generator" in case:
                continue
            words = [int(token) for token in (root / (case["name"] + ".in")).read_text().split()]
            n, weights = words[0], words[1:]
            if n > 8:
                continue
            with self.subTest(case=case["name"]):
                self.assertEqual(len(weights), n)
                expected = int((root / (case["name"] + ".out")).read_text())
                self.assertEqual(bottom_up(weights), expected)
                checked += 1
        self.assertEqual(checked, 5)

    def test_twenty_position_reachable_state_count(self):
        n = 20
        moves = shots(n)
        full = (1 << n) - 1
        seen = {full}
        pending = deque([full])
        while pending:
            mask = pending.popleft()
            for move in moves:
                rest = mask & ~move
                if rest not in seen:
                    seen.add(rest)
                    pending.append(rest)
        self.assertIn(0, seen)
        self.assertEqual(len(seen), 15126)

    def test_useful_overlapping_moves_can_reach_depth_n_minus_two(self):
        for n in (3, 5, 20):
            with self.subTest(n=n):
                moves = shots(n)
                mask = (1 << n) - 1
                for centre in range(n - 2):
                    rest = mask & ~moves[centre]
                    self.assertNotEqual(mask, rest)
                    mask = rest
                self.assertEqual(mask, 0)
        self.assertEqual(bottom_up([1] * 5), 2)


if __name__ == "__main__":
    unittest.main()
