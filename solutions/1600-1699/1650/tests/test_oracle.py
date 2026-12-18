"""Rebuild totals daily without using the event grouping or a ranking structure."""

import subprocess
import sys
import unittest
from collections import Counter, defaultdict
from pathlib import Path

HERE = Path(__file__).parent


def simulate(data):
    lines = iter(data.splitlines())
    people = {}
    for _ in range(int(next(lines))):
        who, city, fortune = next(lines).split()
        people[who] = city, int(fortune)
    days, trips = map(int, next(lines).split())
    moves = defaultdict(list)
    for _ in range(trips):
        day, who, target = next(lines).split()
        moves[int(day)].append((who, target))
    credit = Counter()
    for day in range(1, days + 1):
        totals = Counter()
        for city, fortune in people.values():
            totals[city] += fortune
        best = max(totals.values())
        leaders = [city for city in totals if totals[city] == best]
        if len(leaders) == 1:
            credit[leaders[0]] += 1
        for who, city in moves[day]:
            people[who] = city, people[who][1]
    return [word for city in sorted(credit) for word in (city, str(credit[city]))]


class DailyTotals(unittest.TestCase):
    def test_fixed(self):
        for path in HERE.glob("*.in"):
            with self.subTest(case=path.stem):
                self.assertEqual(
                    simulate(path.read_text()), path.with_suffix(".out").read_text().split()
                )

    def test_small(self):
        for seed, mode in ((1, 1), (3, 3), (4, 1), (79, 1), (88, 1)):
            data = subprocess.check_output(
                [sys.executable, HERE / "gen.py", str(seed), str(mode)], text=True
            )
            for impl in (
                HERE.parent / "1650_segment_tree.py",
                HERE.parent / "1650_greedy_optimized.py",
            ):
                with self.subTest(seed=seed, impl=impl.name):
                    output = subprocess.check_output([sys.executable, impl], input=data, text=True)
                    self.assertEqual(simulate(data), output.split())
