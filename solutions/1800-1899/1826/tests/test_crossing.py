"""Independent checks for the crossing schedule. Run this file directly."""

import io
import json
import random
import runpy
import sys
import unittest
from contextlib import redirect_stdout
from heapq import heappop, heappush
from itertools import combinations, combinations_with_replacement
from pathlib import Path
from unittest.mock import patch

HERE = Path(__file__).resolve().parent


def exact_cost(times):
    # The bits identify the people at B. The pass is at B on return trips.
    full = (1 << len(times)) - 1
    distance = {(0, False): 0}
    queue = [(0, 0, False)]
    while queue:
        cost, mask, returning = heappop(queue)
        if distance[mask, returning] != cost:
            continue
        if mask == full:
            return cost
        available = [i for i in range(len(times)) if bool(mask & (1 << i)) == returning]
        for chosen in combinations(available, 1 if returning else 2):
            after = mask ^ sum(1 << i for i in chosen)
            state = (after, not returning)
            total = cost + max(times[i] for i in chosen)
            if state not in distance or total < distance[state]:
                distance[state] = total
                heappush(queue, (total, *state))
    raise AssertionError("unreachable destination")


def by_pair_count(times):
    # Start with the fastest escorting everyone and try every number of
    # slow pairs. This also covers zero pairs when only two people travel.
    a, b, *rest = sorted(times)
    escort = b + sum(rest) + len(rest) * a
    return min(
        escort + sum(2 * b - a - rest[-2 * pair] for pair in range(1, count + 1))
        for count in range(len(rest) // 2 + 1)
    )


def run_script(path, data="", arguments=()):
    output = io.StringIO()
    with (
        patch.object(sys, "argv", [str(path), *arguments]),
        patch.object(sys, "stdin", io.StringIO(data)),
        redirect_stdout(output),
    ):
        runpy.run_path(str(path), run_name="__main__")
    return output.getvalue()


def solve(times):
    data = "\n".join(map(str, [len(times), *times])) + "\n"
    return int(run_script(HERE.parent / "1826_greedy.py", data))


class CrossingTests(unittest.TestCase):
    def test_small(self):
        for size in range(2, 8):
            for times in combinations_with_replacement(range(1, 5), size):
                self.assertEqual(solve(times), exact_cost(times), times)

    def test_random(self):
        rng = random.Random(1826)
        for _ in range(200):
            times = [rng.randint(1, 600) for _ in range(rng.randint(2, 8))]
            self.assertEqual(solve(times), exact_cost(times), times)

    def test_fixtures(self):
        for case in json.loads((HERE / "tests.json").read_bytes())["cases"]:
            if "generator" in case:
                data = run_script(HERE / "gen.py", arguments=case["generator"].split())
            else:
                data = (HERE / (case["name"] + ".in")).read_text()
            size, *times = map(int, data.split())
            self.assertEqual(size, len(times))
            cost = by_pair_count(times)
            self.assertEqual(solve(times), cost)
            if "generator" not in case:
                answer = int((HERE / (case["name"] + ".out")).read_text())
                self.assertEqual(answer, cost)


if __name__ == "__main__":
    unittest.main()
