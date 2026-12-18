"""Check one two-decimal answer with a magnitude-independent absolute tolerance."""

from decimal import Decimal
from pathlib import Path
import re
import sys

ABSOLUTE_TOLERANCE = Decimal("0.005")


def main():
    _, reference, output = sys.argv[1:]
    expected = Path(reference).read_text(encoding="utf-8").split()
    actual = Path(output).read_text(encoding="utf-8").split()
    if len(actual) != 1 or not re.fullmatch(r"[0-9]+\.[0-9]{2}", actual[0]):
        print("expected one number with exactly two fractional digits")
        return 1
    if len(expected) != 1:
        print("invalid stored reference: expected one numeric token")
        return 1
    if abs(Decimal(actual[0]) - Decimal(expected[0])) > ABSOLUTE_TOLERANCE:
        print("answer differs from the reference by more than 0.005")
        return 1
    return 0


sys.exit(main())
