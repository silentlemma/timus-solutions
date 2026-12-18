"""Check the mean directly, allowing either six-place midpoint rounding."""

import re
import sys
from decimal import Decimal, DecimalException, localcontext
from pathlib import Path

ROUNDING_RADIUS = Decimal("0.0000005")
DECIMAL = re.compile(r"[+-]?(?:[0-9]+\.[0-9]{6,}|\.[0-9]{6,})(?:[eE][+-]?[0-9]+)?")


def fail(message):
    print(message)
    sys.exit(1)


def main():
    input_path, _, output_path = sys.argv[1:4]
    fields = Path(input_path).read_text(encoding="utf-8").split()
    count = int(fields[0])
    positions = [int(value) for value in fields[1:]]
    total = sum(positions)
    words = Path(output_path).read_text(encoding="utf-8").split()
    if len(words) != 1 or not DECIMAL.fullmatch(words[0]):
        fail("expected one numeric token with at least six fractional digits")
    token = words[0]
    try:
        with localcontext() as context:
            context.prec = max(80, len(token) + 20)
            candidate = Decimal(token)
            if not candidate.is_finite():
                fail("expected a finite coordinate")
            if (
                not min(positions) - ROUNDING_RADIUS
                <= candidate
                <= max(positions) + ROUNDING_RADIUS
            ):
                fail("coordinate is outside the possible mean range")
            # Cross-multiply against the integer total, without rounding a reference mean.
            difference = Decimal(total) if candidate.is_zero() else abs(candidate * count - total)
            if difference > ROUNDING_RADIUS * count:
                fail("coordinate is not the mean within six-place rounding")
    except DecimalException:
        fail("invalid decimal coordinate")


if __name__ == "__main__":
    main()
