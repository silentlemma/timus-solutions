"""Check slice masses against an independent high-precision absolute reference."""

import re
import sys
from decimal import Decimal, DecimalException, localcontext
from pathlib import Path

DECIMAL_PRECISION = 60
PI = Decimal("3.14159265358979323846264338327950288419716939937510")
ABSOLUTE_TOLERANCE = Decimal("0.000001")
REFERENCE_ALLOWANCE = Decimal("1e-40")
DECIMAL_TOKEN = re.compile(r"[+-]?(?:[0-9]+(?:\.[0-9]*)?|\.[0-9]+)(?:[eE][+-]?[0-9]+)?")


def reference_masses(input_text):
    tokens = input_text.split()
    width, height = Decimal(tokens[0]), Decimal(tokens[1])
    pieces = int(tokens[2])
    with localcontext() as context:
        context.prec = DECIMAL_PRECISION
        # Integrating the quadratic cross-section over an equal-width slab
        # gives this integer coefficient. No subtraction of rounded volumes.
        scale = PI * width * width * height / (12 * pieces**3)
        return [
            scale * (3 * pieces * pieces - 3 * (2 * index + 1 - pieces) ** 2 - 1)
            for index in range(pieces)
        ]


def check_masses(input_text, output_text):
    expected = reference_masses(input_text)
    tokens = [line.strip() for line in output_text.rstrip().split("\n")]
    if len(tokens) != len(expected) or any(len(token.split()) != 1 for token in tokens):
        return "expected one mass per line, one line per slice"
    if any(DECIMAL_TOKEN.fullmatch(token) is None for token in tokens):
        return "expected decimal masses without underscores"
    try:
        actual = [Decimal(token) for token in tokens]
        if any(not value.is_finite() for value in actual):
            return "expected finite decimal masses"
        with localcontext() as context:
            context.prec = DECIMAL_PRECISION
            for index, (value, reference) in enumerate(zip(actual, expected), 1):
                if abs(value - reference) > ABSOLUTE_TOLERANCE + REFERENCE_ALLOWANCE:
                    return "slice %d exceeds the absolute one-microgram tolerance" % index
    except DecimalException:
        return "expected finite decimal masses"
    return None


def main():
    input_path, expected_path, output_path = sys.argv[1:4]
    input_text = Path(input_path).read_text()
    reference_error = check_masses(input_text, Path(expected_path).read_text())
    if reference_error is not None:
        print("invalid expected data: " + reference_error)
        raise SystemExit(1)
    error = check_masses(input_text, Path(output_path).read_text())
    if error is not None:
        print(error)
        raise SystemExit(1)


if __name__ == "__main__":
    main()
