"""Check one finite area with an absolute tolerance against the stored answer."""

from decimal import Decimal, InvalidOperation
from pathlib import Path
import re
import sys

ABSOLUTE_TOLERANCE = Decimal("0.0011")
DECIMAL = re.compile(r"[+-]?(?:[0-9]+(?:\.[0-9]*)?|\.[0-9]+)(?:[eE][+-]?[0-9]+)?")


def fail(message):
    print(message)
    sys.exit(1)


def main():
    _, expected, output = sys.argv[1:4]
    try:
        tokens = Path(output).read_text(encoding="utf-8").split()
    except UnicodeDecodeError:
        fail("output is not valid UTF-8")
    if len(tokens) != 1 or DECIMAL.fullmatch(tokens[0]) is None:
        fail("expected one finite decimal area")
    try:
        actual = Decimal(tokens[0])
        reference = Decimal(Path(expected).read_text(encoding="utf-8").strip())
        # Stored areas have three decimals and are at most 10000 square metres.
        # Both endpoints fit exactly in the default context; comparison is exact
        # even when the candidate supplies more significant digits.
        lower = reference - ABSOLUTE_TOLERANCE
        upper = reference + ABSOLUTE_TOLERANCE
        if not actual.is_finite() or actual < lower or actual > upper:
            fail("absolute area error exceeds 0.0011")
    except InvalidOperation:
        fail("invalid decimal area")


if __name__ == "__main__":
    main()
