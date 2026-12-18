"""Require one finite three-decimal path length within an absolute tolerance."""

from decimal import Decimal, InvalidOperation
from pathlib import Path
import re
import sys

TOLERANCE = Decimal("0.0011")


def fail(reason):
    print(reason)
    sys.exit(1)


def main():
    _, expected_path, output_path = sys.argv[1:]
    expected = Path(expected_path).read_text(encoding="utf-8").split()
    actual = Path(output_path).read_text(encoding="utf-8").split()
    if len(expected) != 1:
        fail("reference must contain one path length")
    if len(actual) != 1 or re.fullmatch(r"[+-]?[0-9]+\.[0-9]{3}", actual[0]) is None:
        fail("expected one finite path length with exactly three decimal places")
    try:
        reference, answer = Decimal(expected[0]), Decimal(actual[0])
    except InvalidOperation:
        fail("invalid path length")
    if not reference.is_finite() or not answer.is_finite():
        fail("path length must be finite")
    if reference < 0 or answer < 0:
        fail("path length cannot be negative")
    if abs(answer - reference) > TOLERANCE:
        fail("path length differs from reference by more than 0.0011")


if __name__ == "__main__":
    main()
