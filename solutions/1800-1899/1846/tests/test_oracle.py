"""Independent multiset and active-lifetime oracles for the GCD programs."""

from collections import Counter, defaultdict
from math import gcd
from pathlib import Path
import json
import random
import subprocess
import sys
import unittest


def parse_case(text):
    words = text.split()
    count = int(words[0])
    operations = [(words[i], int(words[i + 1])) for i in range(1, len(words), 2)]
    if len(operations) != count:
        raise ValueError("fixture operation count mismatch")
    return operations


def direct_fold(operations):
    held = Counter()
    answers = []
    for sign, value in operations:
        held[value] += 1 if sign == "+" else -1
        if not held[value]:
            del held[value]
        total = 0
        for active in held:
            total = gcd(total, active)
        answers.append(total or 1)
    return answers


def lifetime_oracle(operations):
    count = len(operations)
    size = 1
    while size < count:
        size *= 2
    tags = [0] * (2 * size)
    opened = defaultdict(list)

    def cover(start, end, value):
        left, right = start + size, end + size
        while left < right:
            if left & 1:
                tags[left] = gcd(tags[left], value)
                left += 1
            if right & 1:
                right -= 1
                tags[right] = gcd(tags[right], value)
            left //= 2
            right //= 2

    for time, (sign, value) in enumerate(operations):
        if sign == "+":
            opened[value].append(time)
        else:
            cover(opened[value].pop(), time, value)
    for value, starts in opened.items():
        for start in starts:
            cover(start, count, value)

    answers = [1] * count
    stack = [(1, 0)]
    while stack:
        node, inherited = stack.pop()
        active = gcd(inherited, tags[node])
        if node >= size:
            if node - size < count:
                answers[node - size] = active or 1
        else:
            stack.append((node * 2, active))
            stack.append((node * 2 + 1, active))
    return answers


class LifetimeOracleTests(unittest.TestCase):
    def assert_answers(self, actual, expected):
        self.assertEqual(len(actual), len(expected))
        differences = [(i, a, b) for i, (a, b) in enumerate(zip(actual, expected)) if a != b]
        self.assertFalse(differences, differences[:5])

    def test_stored_outputs_match_direct_and_offline_oracles(self):
        root = Path(__file__).parent
        manifest = json.loads((root / "tests.json").read_bytes())
        checked = 0
        for case in manifest["cases"]:
            if "generator" in case:
                continue
            with self.subTest(case=case["name"]):
                operations = parse_case((root / (case["name"] + ".in")).read_text())
                expected = [int(x) for x in (root / (case["name"] + ".out")).read_text().split()]
                self.assert_answers(direct_fold(operations), expected)
                self.assert_answers(lifetime_oracle(operations), expected)
                checked += 1
        self.assertEqual(checked, 8)

    def test_seeded_histories_agree_without_an_online_tree(self):
        rng = random.Random(731)
        for trial in range(80):
            held, operations = [], []
            for _ in range(96):
                if held and rng.randrange(3) == 0:
                    index = rng.randrange(len(held))
                    operations.append(("-", held.pop(index)))
                else:
                    value = rng.randrange(1, 101)
                    operations.append(("+", value))
                    held.append(value)
            with self.subTest(trial=trial):
                self.assert_answers(lifetime_oracle(operations), direct_fold(operations))

    def test_generated_inputs_match_offline_oracle_and_readable_program(self):
        root = Path(__file__).parent
        manifest = json.loads((root / "tests.json").read_bytes())
        for case in manifest["cases"]:
            if "generator" not in case:
                continue
            with self.subTest(case=case["name"]):
                generated = subprocess.run(
                    [sys.executable, "-B", str(root / "gen.py"), *case["generator"].split()],
                    capture_output=True,
                    text=True,
                    check=True,
                ).stdout
                expected = lifetime_oracle(parse_case(generated))
                result = subprocess.run(
                    [
                        sys.executable,
                        "-B",
                        str(root.parent / (root.parent.name + "_segment_tree.py")),
                    ],
                    input=generated,
                    capture_output=True,
                    text=True,
                    check=False,
                )
                self.assertEqual(result.returncode, 0, result.stderr)
                actual = [int(x) for x in result.stdout.split()]
                self.assert_answers(actual, expected)


if __name__ == "__main__":
    unittest.main()
