"""Validate rolling DP against path enumeration and ordinary graph relaxation."""

from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
import random
import runpy
import sys
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]


def encode(layers):
    blocks = []
    for layer in layers:
        rows = [str(len(layer))]
        for incoming in layer:
            rows.append(" ".join(f"{u + 1} {w}" for u, w in incoming) + " 0")
        blocks.append("\n".join(rows))
    return str(len(layers)) + "\n" + "\n*\n".join(blocks) + "\n"


def enumerate_paths(layers):
    paths = [(0, 0)]
    for layer in layers:
        paths = [
            (v, cost + w)
            for u, cost in paths
            for v, incoming in enumerate(layer)
            for source, w in incoming
            if source == u
        ]
    return min(cost for _, cost in paths)


def relax(text):
    values = iter(int(token) for token in text.split() if token != "*")
    levels = next(values)
    previous, edges, vertex_count = [0], [], 1
    for _ in range(levels):
        count = next(values)
        current = list(range(vertex_count, vertex_count + count))
        vertex_count += count
        for vertex in current:
            source = next(values)
            while source:
                edges.append((previous[source - 1], vertex, next(values)))
                source = next(values)
        previous = current
    # Reverse edge order deliberately prevents layer-order DP from doing this in one pass.
    distance = [None] * vertex_count
    distance[0] = 0
    for _ in range(vertex_count - 1):
        changed = False
        for u, v, w in reversed(edges):
            if distance[u] is not None and (distance[v] is None or distance[u] + w < distance[v]):
                distance[v] = distance[u] + w
                changed = True
        if not changed:
            break
    return min(distance[v] for v in previous if distance[v] is not None)


class PathTests(unittest.TestCase):
    def test_three_hundred_small_maps(self):
        rng = random.Random(1210)
        for index in range(300):
            layers, previous = [], 1
            for _ in range(rng.randint(1, 5)):
                width = rng.randint(1, 3)
                layer = []
                for vertex in range(width):
                    incoming = [
                        (u, rng.choice([-32768, 32767, -1, 0, 0, 1]))
                        for u in range(previous)
                        if rng.random() < 0.4
                    ]
                    # Preserve a first-vertex route, leaving other vertices free to be unreachable.
                    if vertex == 0 and not any(u == 0 for u, _ in incoming):
                        incoming.append((0, rng.randint(-10, 10)))
                    rng.shuffle(incoming)
                    layer.append(incoming)
                layers.append(layer)
                previous = width
            text = encode(layers)
            expected = enumerate_paths(layers)
            self.assertEqual(relax(text), expected, index)
            output = StringIO()
            with patch.object(sys, "stdin", StringIO(text)), redirect_stdout(output):
                runpy.run_path(str(ROOT / "1210_dp.py"), run_name="__main__")
            self.assertEqual(int(output.getvalue()), expected, index)

    def test_stored_reference_answers(self):
        for path in sorted((ROOT / "tests").glob("*.in")):
            self.assertEqual(
                relax(path.read_text()), int(path.with_suffix(".out").read_text()), path.name
            )


if __name__ == "__main__":
    unittest.main()
