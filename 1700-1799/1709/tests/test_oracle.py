"""Check stored optima independently by tree enumeration and graph traversal."""

from itertools import product
from pathlib import Path
import json
import unittest


def tree_edges(sequence, n):
    degree = [1] * n
    for vertex in sequence:
        degree[vertex] += 1
    edges = set()
    for vertex in sequence:
        leaf = next(i for i, count in enumerate(degree) if count == 1)
        edges.add(tuple(sorted((leaf, vertex))))
        degree[leaf] -= 1
        degree[vertex] -= 1
    last = [i for i, count in enumerate(degree) if count == 1]
    edges.add(tuple(last))
    return edges


class ReferenceOracleTests(unittest.TestCase):
    def fixtures(self):
        root = Path(__file__).parent
        manifest = json.loads((root / "tests.json").read_bytes())
        for case in manifest["cases"]:
            if "generator" in case:
                continue
            words = (root / (case["name"] + ".in")).read_text().split()
            n, deletion, addition = map(int, words[:3])
            rows = words[3:]
            old = {(i, j) for i in range(n) for j in range(i + 1, n) if rows[i][j] == "1"}
            expected = int((root / (case["name"] + ".out")).read_text().split()[0])
            yield case["name"], n, deletion, addition, old, expected

    def test_small_optima_by_all_labelled_spanning_trees(self):
        checked = 0
        for name, n, deletion, addition, old, expected in self.fixtures():
            if n > 6:
                continue
            with self.subTest(case=name):
                optimum = None
                for sequence in product(range(n), repeat=n - 2):
                    tree = tree_edges(sequence, n)
                    cost = deletion * len(old - tree) + addition * len(tree - old)
                    optimum = cost if optimum is None else min(optimum, cost)
                self.assertEqual(expected, optimum)
                checked += 1
        self.assertGreaterEqual(checked, 3)

    def test_all_stored_optima_by_independent_component_traversal(self):
        checked = 0
        for name, n, deletion, addition, old, expected in self.fixtures():
            with self.subTest(case=name):
                adjacency = [[] for _ in range(n)]
                for a, b in old:
                    adjacency[a].append(b)
                    adjacency[b].append(a)
                seen = set()
                components = 0
                for start in range(n):
                    if start in seen:
                        continue
                    components += 1
                    stack = [start]
                    seen.add(start)
                    while stack:
                        for neighbour in adjacency[stack.pop()]:
                            if neighbour not in seen:
                                seen.add(neighbour)
                                stack.append(neighbour)
                optimum = deletion * (len(old) - n + components) + addition * (components - 1)
                self.assertEqual(expected, optimum)
                checked += 1
        self.assertEqual(checked, 8)


if __name__ == "__main__":
    unittest.main()
