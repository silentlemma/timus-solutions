"""Unique-path breadth-first oracle for every stored query and reference."""

from collections import deque
from pathlib import Path
import unittest


def distance(graph, source, target):
    queue = deque([(source, 0)])
    seen = {source}
    while queue:
        vertex, cost = queue.popleft()
        if vertex == target:
            return cost
        for neighbour, weight in graph[vertex]:
            if neighbour not in seen:
                seen.add(neighbour)
                queue.append((neighbour, cost + weight))
    raise AssertionError("Input is not connected")


class PathTests(unittest.TestCase):
    def test_all_stored_query_distances(self):
        for path in sorted(Path(__file__).parent.glob("*.in")):
            numbers = iter(map(int, path.read_text().split()))
            count = next(numbers)
            graph = [[] for _ in range(count)]
            for _ in range(count - 1):
                left, right, weight = next(numbers), next(numbers), next(numbers)
                self.assertTrue(0 <= left < count and 0 <= right < count)
                self.assertTrue(0 <= weight <= 1000)
                graph[left].append((right, weight))
                graph[right].append((left, weight))
            queries = next(numbers)
            actual = [distance(graph, next(numbers), next(numbers)) for _ in range(queries)]
            self.assertEqual(list(numbers), [], path.name)
            expected = list(map(int, path.with_suffix(".out").read_text().split()))
            self.assertEqual(actual, expected, path.name)


if __name__ == "__main__":
    unittest.main()
