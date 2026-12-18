"""Compare the vertex count with shortest paths between load configurations."""

import subprocess
import sys
import unittest
from pathlib import Path
from collections import deque
from itertools import combinations


def minimum(n, edges):
    moves = [(1 << a, 1 << b) for a, b in edges for a, b in ((a, b), (b, a))]
    start = (1 << n) - 1
    queue = deque([(start, 0)])
    seen = {start}
    while queue:
        mask, steps = queue.popleft()
        if mask == 1:
            return steps
        for source, target in moves:
            if source & mask:
                after = (mask ^ source) | target
                if after not in seen:
                    queue.append((after, steps + 1))
                    seen.add(after)
    return None


class GatherTest(unittest.TestCase):
    def test_all_graphs_through_five_vertices(self):
        for n in range(1, 6):
            pairs = list(combinations(range(n), 2))
            connected = 0
            for mask in range(1 << len(pairs)):
                edges = [edge for i, edge in enumerate(pairs) if mask & (1 << i)]
                steps = minimum(n, edges)
                if steps is not None:
                    connected += 1
                    self.assertEqual(steps, n - 1)
            self.assertEqual(connected, (1, 1, 4, 38, 728)[n - 1])

    def test_seeded_case(self):
        generator = Path(__file__).with_name("gen.py")
        data = subprocess.check_output([sys.executable, generator, "small", "1213", "8", "10"])
        target, *records, end = data.split()
        self.assertEqual(end, b"#")
        self.assertEqual(len(records), 17)
        names = {target: 0}
        edges = []
        for record in records:
            a, b = record.split(b"-")
            edges.append((names.setdefault(a, len(names)), names.setdefault(b, len(names))))
        self.assertEqual(len(names), 8)
        self.assertEqual(minimum(8, edges), 7)
