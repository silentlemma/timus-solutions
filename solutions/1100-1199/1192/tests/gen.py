"""One seeded throw: MODE SEED.

random: integer speed, integer angle, and moderate energy loss.
elastic: small integer speed and angle, with K fixed at 1.0001.
oracle: read one throw from stdin and certify its answer with rational bounds.
"""

from fractions import Fraction
import random
import sys


if hasattr(sys, "set_int_max_str_digits"):
    sys.set_int_max_str_digits(0)

PI_NUMERATOR = 31_415_926_535
ANGLE_DENOMINATOR = 900_000_000_000
INITIAL_DIGITS = 32
GUARD_DIGITS = 16
GRAVITY = 10
CENTS = 100


def retention_factor(token, digits):
    coefficient, _, exponent = token.lower().partition("e")
    exponent = int(exponent or "0")
    coefficient = coefficient.lstrip("+")
    whole = coefficient.partition(".")[0]
    raw = coefficient.replace(".", "")
    order = len(whole) - (len(raw) - len(raw.lstrip("0"))) - 1 + exponent
    if order > digits:
        # A lower bound on K bounds K/(K-1) without expanding a huge exponent.
        bound = 10**digits
        return Fraction(1), Fraction(bound, bound - 1)
    value = Fraction(token)
    if value <= 1:
        raise ValueError("K must exceed one")
    factor = value / (value - 1)
    return factor, factor


def rounded_cents(value):
    return (2 * value.numerator + value.denominator) // (2 * value.denominator)


def reference_distance(speed, angle, retention):
    if speed == 0 or angle == 0:
        return "0.00"
    argument = Fraction(angle * PI_NUMERATOR, ANGLE_DENOMINATOR)
    squared = argument * argument
    multiplier = Fraction(speed * speed * CENTS, GRAVITY)
    digits = INITIAL_DIGITS
    while True:
        factor_low, factor_high = retention_factor(retention, digits)
        term = total = argument
        index = 0
        while True:
            following = -term * squared / ((2 * index + 2) * (2 * index + 3))
            if index >= 1:
                low, high = sorted((total, total + following))
                low = max(Fraction(0), low) * factor_low * multiplier
                high = high * factor_high * multiplier
                first, last = rounded_cents(low), rounded_cents(high)
                if first == last:
                    whole, fractional = divmod(first, CENTS)
                    return f"{whole}.{fractional:02d}"
                # Only controls refinement; equal rounded bounds certify the answer.
                if factor_low != factor_high and abs(following) < Fraction(
                    1, 10 ** (digits + GUARD_DIGITS)
                ):
                    break
            total += following
            term = following
            index += 1
        digits *= 2


def main():
    sys.stdout.reconfigure(newline="\n")
    if sys.argv[1:] == ["oracle"]:
        speed, angle, retention = sys.stdin.read().split()
        print(reference_distance(int(speed), int(angle), retention))
        return
    mode, seed = sys.argv[1:]
    rng = random.Random(int(seed))
    if mode == "random":
        v = rng.randint(2, 500000)
        angle = rng.randint(2, 88)
        k = rng.randint(125, 1000)
        print(f"{v} {angle} {k // 100}.{k % 100:02d}")
    elif mode == "elastic":
        print(f"{rng.randint(2, 100)} {rng.randint(2, 88)} 1.0001")
    else:
        raise SystemExit("usage: gen.py {random|elastic} SEED")


if __name__ == "__main__":
    main()
