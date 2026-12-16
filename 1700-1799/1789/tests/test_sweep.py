"""Check the construction independently of the output checker."""

import subprocess
import sys
import unittest
from collections import deque
from pathlib import Path

MAX_PEDESTALS = 100
MAX_TOUCHES = 1000
BFS_LIMIT = 12


def survivors(mask, touch, full):
    # Bit i represents pedestal i + 1. A miss forces exactly one step.
    missed = mask & ~(1 << (touch - 1))
    return ((missed << 1) | (missed >> 1)) & full


def shortest_length(n):
    full = (1 << n) - 1
    pending = deque([(full, 0)])
    seen = {full}
    while pending:
        mask, depth = pending.popleft()
        if not mask:
            return depth
        for touch in range(1, n + 1):
            after = survivors(mask, touch, full)
            if after not in seen:
                pending.append((after, depth + 1))
                seen.add(after)
    raise AssertionError("no winning sequence")


class SweepTest(unittest.TestCase):
    def test_sweep(self):
        solution = Path(__file__).resolve().parents[1] / "1789_constructive.py"
        for n in range(2, MAX_PEDESTALS + 1):
            with self.subTest(n=n):
                output = subprocess.check_output(
                    [sys.executable, "-B", str(solution)], input=f"{n}\n".encode()
                )
                count, *touches = map(int, output.split())
                self.assertEqual(count, len(touches))
                self.assertLessEqual(count, MAX_TOUCHES)
                full = (1 << n) - 1
                mask = full
                for touch in touches:
                    self.assertTrue(1 <= touch <= n)
                    mask = survivors(mask, touch, full)
                self.assertEqual(mask, 0)
                if n <= BFS_LIMIT:
                    self.assertEqual(count, shortest_length(n))
