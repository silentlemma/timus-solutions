"""Check cents with the archive's explicit binary64 numerical exceptions."""

from decimal import Decimal, localcontext
import math
from pathlib import Path
import re
import sys

CENT = Decimal("0.01")
ULP_BUDGET = 8


def main():
    _, reference, output = sys.argv[1:]
    expected = Path(reference).read_text(encoding="utf-8").strip()
    actual = Path(output).read_text(encoding="utf-8").strip()
    pattern = r"[0-9]+\.[0-9]{2}"
    if re.fullmatch(pattern, actual) is None or re.fullmatch(pattern, expected) is None:
        print("expected one finite nonnegative number with exactly two decimal places")
        return 1
    reference_float = float(expected)
    if not math.isfinite(reference_float):
        print("this finite fixture exceeds the checker range")
        return 1
    with localcontext() as context:
        context.prec = max(len(expected), len(actual)) + 20
        # Apply the owner's two explicit exceptions only to their regressions.
        fixture = Path(sys.argv[1]).stem
        tolerance = Decimal(0)
        if fixture == "15":
            if actual not in ("14.28", "14.29"):
                print("wrong boundary-regression answer")
                return 1
            return 0
        elif fixture == "16":
            tolerance = ULP_BUDGET * Decimal.from_float(math.ulp(reference_float))
        if abs(Decimal(actual) - Decimal(expected)) > tolerance:
            print("answer exceeds the cent/ULP fixture tolerance")
            return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
