"""Check the two displacements independently of the generated reference output."""

import re
import sys
from decimal import Decimal, DecimalException, localcontext
from pathlib import Path

NUMBER = re.compile(rb"[+-]?(?:[0-9]+(?:\.[0-9]*)?|\.[0-9]+)(?:[eE][+-]?[0-9]+)?")
EPS = Decimal("1e-10")


def check(data, output):
    words = output.split()
    if len(words) != 2 or any(not NUMBER.fullmatch(w) for w in words):
        raise ValueError("expected two finite decimal coordinates")
    keys = data.partition(b"0")[0]
    with localcontext() as ctx:
        ctx.prec = 50
        unit = Decimal(1) / Decimal(2).sqrt()
        rising = keys.count(b"9") - keys.count(b"1")
        falling = keys.count(b"3") - keys.count(b"7")
        x = keys.count(b"6") - keys.count(b"4") + (rising + falling) * unit
        y = keys.count(b"8") - keys.count(b"2") + (rising - falling) * unit
        for word, expected in zip(words, (x, y), strict=True):
            actual = Decimal(word.decode("ascii"))
            if not actual.is_finite() or abs(actual - expected) > EPS * max(1, abs(expected)):
                raise ValueError("coordinate outside tolerance")


if __name__ == "__main__":
    try:
        check(Path(sys.argv[1]).read_bytes(), Path(sys.argv[3]).read_bytes())
    except (ValueError, DecimalException) as error:
        print("Invalid position:", str(error)[:100])
        sys.exit(1)
    print("Both coordinates are within tolerance")
