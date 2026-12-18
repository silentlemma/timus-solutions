"""Independently verify weak-order counts in every stored expected output."""

from itertools import product
from math import factorial
from pathlib import Path
import json
import unittest


def stirling_counts():
    limit = 10
    partitions = [[0] * (limit + 1) for _ in range(limit + 1)]
    partitions[0][0] = 1
    for n in range(1, limit + 1):
        for groups in range(1, n + 1):
            partitions[n][groups] = (
                partitions[n - 1][groups - 1] + groups * partitions[n - 1][groups]
            )
    return [
        sum(factorial(groups) * partitions[n][groups] for groups in range(n + 1))
        for n in range(limit + 1)
    ]


class WeakOrderOracleTests(unittest.TestCase):
    def test_small_counts_by_all_surjective_rank_assignments(self):
        counts = stirling_counts()
        for n in range(1, 7):
            with self.subTest(n=n):
                total = 0
                for groups in range(1, n + 1):
                    labels = set(range(groups))
                    total += sum(
                        set(assignment) == labels for assignment in product(range(groups), repeat=n)
                    )
                self.assertEqual(total, counts[n])

    def test_all_stored_expected_answers_match_stirling_formula(self):
        root = Path(__file__).parent
        manifest = json.loads((root / "tests.json").read_bytes())
        counts = stirling_counts()
        self.assertEqual(counts[10], 102247563)
        checked = 0
        for case in manifest["cases"]:
            if "generator" in case:
                continue
            with self.subTest(case=case["name"]):
                queries = (root / (case["name"] + ".in")).read_text().split()
                expected = []
                for token in queries:
                    value = int(token)
                    if value < 0:
                        break
                    expected.append(counts[value])
                actual = [
                    int(token) for token in (root / (case["name"] + ".out")).read_text().split()
                ]
                self.assertEqual(actual, expected)
                checked += 1
        self.assertEqual(checked, 12)


if __name__ == "__main__":
    unittest.main()
