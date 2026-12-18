"""Round the bouncing distance using adaptive integer intervals."""

import sys

if hasattr(sys, "set_int_max_str_digits"):
    sys.set_int_max_str_digits(0)

DEFAULT_DIGITS = 32
DECIMAL = 10
GRAVITY = 10
CENTS = 100
MINIMUM_DIGITS = 3
TAYLOR_ODD_START = 3
PI_NUMERATOR = 31415926535  # the value of pi fixed by the statement, scaled by 10^10
ANGLE_DENOMINATOR = 900000000000


def retention_bounds(token, digits, scale):
    text = token.lower().lstrip("+")
    coefficient, mark, exponent_text = text.partition("e")
    exponent = 0
    if mark:
        negative = exponent_text.startswith("-")
        limit = len(text) + digits + DECIMAL
        for ch in exponent_text.lstrip("+-"):
            exponent = min(limit, exponent * DECIMAL + ord(ch) - ord("0"))
        if negative:
            exponent = -exponent
    integer = coefficient.partition(".")[0]
    raw = coefficient.replace(".", "")
    significant = raw.lstrip("0")
    power = len(integer) - (len(raw) - len(significant)) - 1 + exponent
    if power >= digits + 2:
        # K >= 100*scale implies 0 < scale/(K-1) < 1.
        return scale, scale + 1
    numerator = int(significant)
    shift = power - len(significant) + 1
    denominator = 1
    if shift >= 0:
        numerator *= DECIMAL**shift
    else:
        denominator = DECIMAL**-shift
    loss = numerator - denominator
    if loss <= 0:
        raise ValueError("K must be greater than one")
    value, remainder = divmod(scale * numerator, loss)
    return value, value + bool(remainder)


def sine_bounds(angle, scale):
    numerator = angle * PI_NUMERATOR
    denominator = ANGLE_DENOMINATOR
    term_low, rem = divmod(scale * numerator, denominator)
    term_high = term_low + bool(rem)
    positive_low = positive_high = negative_low = negative_high = 0
    numerator *= numerator
    denominator *= denominator
    index = 0
    while True:
        if index % 2 == 0:
            positive_low += term_low
            positive_high += term_high
        else:
            negative_low += term_low
            negative_high += term_high
        divisor = denominator * (2 * index + 2) * (2 * index + TAYLOR_ODD_START)
        term_low = term_low * numerator // divisor
        term_high = (term_high * numerator + divisor - 1) // divisor
        if index >= 1 and term_high <= 1:
            break
        index += 1
    # Taylor's remaining tail is shorter than one scaled unit here.
    return max(0, positive_low - negative_high - 1), positive_high - negative_low + 1


# One flight covers v^2 sin(2a) / g; every bounce keeps the angle and
# divides v^2 by K, so flights form a geometric series with ratio 1/K.
def distance(speed, angle, retention, initial_digits=DEFAULT_DIGITS):
    if speed == 0 or angle == 0:
        return "0.00"
    digits = initial_digits
    while True:
        scale = DECIMAL**digits
        sine_low, sine_high = sine_bounds(angle, scale)
        factor_low, factor_high = retention_bounds(retention, digits, scale)
        denominator = scale * scale
        multiplier = speed * speed * (CENTS // GRAVITY)
        low = (2 * sine_low * factor_low * multiplier + denominator) // (2 * denominator)
        high = (2 * sine_high * factor_high * multiplier + denominator) // (2 * denominator)
        if low == high:
            text = str(low).zfill(MINIMUM_DIGITS)
            return text[:-2] + "." + text[-2:]
        digits *= 2


def main():
    speed, angle, retention = sys.stdin.read().split()
    print(distance(int(speed), int(angle), retention))


if __name__ == "__main__":
    main()
