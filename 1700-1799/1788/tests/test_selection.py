"""Actual partial matchings and unsorted selection DP as independent oracles."""

from pathlib import Path
import random
import unittest


def selection(values, sheltered, multiplier):
    best = [0] + [10**12] * sheltered
    for coefficient in values:
        following = [10**12] * (sheltered + 1)
        for used, cost in enumerate(best):
            following[used] = min(following[used], cost + multiplier * coefficient)
            if used < sheltered:
                following[used + 1] = min(following[used + 1], cost)
        best = following
    return best[sheltered]


def choose(girls, boys):
    return min(
        selection(girls, k, 1) + selection(boys, k, k)
        for k in range(min(len(girls), len(boys)) + 1)
    )


def match(girls, boys):
    def search(girl, used, wet):
        if girl == len(girls):
            pairs = used.bit_count()
            return wet + pairs * sum(b for j, b in enumerate(boys) if not used >> j & 1)
        answer = search(girl + 1, used, wet + girls[girl])
        for boy in range(len(boys)):
            if not used >> boy & 1:
                answer = min(answer, search(girl + 1, used | 1 << boy, wet))
        return answer

    return search(0, 0, 0)


class SelectionTests(unittest.TestCase):
    def test_partial_matchings_against_unsorted_selection(self):
        rng = random.Random(1788)
        for n in range(1, 5):
            for m in range(1, 5):
                for _ in range(5):
                    girls = [rng.randint(1, 1000) for _ in range(n)]
                    boys = [rng.randint(1, 1000) for _ in range(m)]
                    self.assertEqual(choose(girls, boys), match(girls, boys))

    def test_all_stored_expected_costs_and_maximum(self):
        for path in sorted(Path(__file__).parent.glob("*.in")):
            values = list(map(int, path.read_text().split()))
            n, m = values[:2]
            self.assertEqual(len(values), 2 + n + m)
            expected = int(path.with_suffix(".out").read_text())
            self.assertEqual(choose(values[2 : 2 + n], values[2 + n :]), expected, path.name)
        self.assertEqual(choose([1000] * 100, [1000]), 99000)
        self.assertEqual(match([2, 80, 1], [10, 8, 12, 9, 11]), 41)


if __name__ == "__main__":
    unittest.main()
