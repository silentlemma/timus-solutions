"""Model gear changes as separate edges, independent of the 0-1 queue code."""

from heapq import heappop, heappush
from pathlib import Path
import unittest


def shortest(count, roads, start, target):
    graph = [[(state ^ 1, 1)] for state in range(2 * count)]
    for lower, upper in roads:
        graph[2 * lower].append((2 * upper, 0))
        graph[2 * upper + 1].append((2 * lower + 1, 0))
    distance = [10**9] * len(graph)
    queue = []
    for state in (2 * start, 2 * start + 1):
        distance[state] = 0
        heappush(queue, (0, state))
    while queue:
        cost, state = heappop(queue)
        if cost != distance[state]:
            continue
        if state // 2 == target:
            return cost
        for neighbour, weight in graph[state]:
            candidate = cost + weight
            if candidate < distance[neighbour]:
                distance[neighbour] = candidate
                heappush(queue, (candidate, neighbour))
    raise AssertionError("Start and target must be connected")


class GearTests(unittest.TestCase):
    def test_all_stored_reference_answers(self):
        for path in sorted(Path(__file__).parent.glob("*.in")):
            values = iter(map(int, path.read_text().split()))
            count, size = next(values), next(values)
            roads = [(next(values) - 1, next(values) - 1) for _ in range(size)]
            start, target = next(values) - 1, next(values) - 1
            self.assertEqual(list(values), [], path.name)
            self.assertTrue(0 <= start < count and 0 <= target < count and start != target)
            self.assertTrue(all(0 <= a < count and 0 <= b < count and a != b for a, b in roads))
            self.assertEqual(len({tuple(sorted(road)) for road in roads}), size)
            expected = int(path.with_suffix(".out").read_text())
            self.assertEqual(shortest(count, roads, start, target), expected, path.name)

    def test_free_gear_choice_and_directed_cycles(self):
        self.assertEqual(shortest(2, [(0, 1)], 0, 1), 0)
        self.assertEqual(shortest(2, [(0, 1)], 1, 0), 0)
        self.assertEqual(shortest(4, [(0, 1), (1, 2), (3, 2)], 0, 3), 1)
        self.assertEqual(shortest(4, [(2, 0), (0, 3), (3, 1), (1, 2)], 3, 2), 0)


if __name__ == "__main__":
    unittest.main()
