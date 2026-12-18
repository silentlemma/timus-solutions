"""Compare vertical-event parity with an independent continuous first-contact scan."""

import math
from pathlib import Path
import random
import unittest


def first_contact_quarter(length, height, turns):
    half, top = length / 200, height / 100
    omega, quarter = turns * math.pi / 30, 15 / turns

    def gap(time):
        return top - 9.81 * time * time / 2 - half * abs(math.sin(omega * time))

    for index in range(96):
        left, right = index * quarter, (index + 1) * quarter
        minimum = gap(right)
        if index % 2:

            def slope(time):
                return -9.81 * time - half * omega * math.cos(omega * time - (index // 2) * math.pi)

            # The slope is concave on an odd quarter; ternary search is independent
            # of both the exact integer classifier and the source curvature bisection.
            low, high = left, right
            for _ in range(80):
                first, second = (2 * low + high) / 3, (low + 2 * high) / 3
                if slope(first) < slope(second):
                    low = first
                else:
                    high = second
            peak = (low + high) / 2
            if slope(peak) > 0:
                low, high = left, peak
                for _ in range(80):
                    middle = (low + high) / 2
                    if slope(middle) < 0:
                        low = middle
                    else:
                        high = middle
                minimum = min(minimum, gap((low + high) / 2))
        if minimum <= 0:
            return index, gap(right)
    raise AssertionError("the centre must have reached the floor within 96 quarters")


def first_vertical_pair(length, height, turns):
    # A direct scan of events provides a different reference to the source binary search.
    threshold = (2 * height - length) * turns * turns
    return next(pair for pair in range(49) if 220725 * (2 * pair + 1) ** 2 >= threshold)


def exact_vertical_contact(length, height, turns):
    quotient, remainder = divmod((2 * height - length) * turns * turns, 220725)
    return (
        not remainder
        and quotient > 0
        and math.isqrt(quotient) ** 2 == quotient
        and math.isqrt(quotient) % 2
    )


class EndpointFaceTests(unittest.TestCase):
    def test_face_parity_against_full_first_contact_curve(self):
        tests = Path(__file__).parent
        cases = [tuple(map(int, path.read_text().split())) for path in sorted(tests.glob("*.in"))]
        rng = random.Random(1800)
        cases.extend(tuple(rng.randint(1, 1000) for _ in range(3)) for _ in range(160))
        for values in cases:
            if exact_vertical_contact(*values):
                continue  # The statement excludes vertical first contact.
            quarter, _ = first_contact_quarter(*values)
            self.assertEqual(quarter % 4 in (0, 3), first_vertical_pair(*values) % 2 == 0, values)

    def test_interior_touch_can_precede_the_representative_quarter(self):
        values = tuple(map(int, (Path(__file__).parent / "15.in").read_text().split()))
        quarter, ending_gap = first_contact_quarter(*values)
        representative = 2 * first_vertical_pair(*values)
        self.assertEqual(quarter % 2, 1)
        self.assertGreater(ending_gap, 0)
        self.assertEqual(representative, quarter + 1)
        self.assertEqual(quarter % 4 in (0, 3), representative % 4 in (0, 3))

    def test_event_bound_and_initial_butter_down_interval(self):
        self.assertEqual(first_vertical_pair(1, 1000, 1000), 48)
        self.assertEqual(first_vertical_pair(1000, 1, 1000), 0)
        self.assertGreater(220725 * 97**2, 2 * 1000**3)


if __name__ == "__main__":
    unittest.main()
