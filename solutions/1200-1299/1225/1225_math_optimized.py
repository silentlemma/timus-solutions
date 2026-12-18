from os import _exit, write

WORD_BITS = 64
RADIX = 1 << WORD_BITS
DIGIT_MASK = RADIX - 1

DENOMINATOR = RADIX * RADIX - RADIX - 1


def count(stripes):
    # In 1/(1-x-x*x), coefficient k is Fib(k+1). Substitute x=1/RADIX
    # and scale by RADIX**(stripes-1): Fib(stripes) becomes the units digit.
    # Under the input bound, the coefficients fit and the fractional tail cannot carry.
    encoded = (1 << (WORD_BITS * (stripes + 1))) // DENOMINATOR
    return 2 * (encoded & DIGIT_MASK)


def main():
    stripes = int(open(0, "rb", buffering=0).read())
    # Write directly before skipping buffered streams and interpreter cleanup.
    write(1, (str(count(stripes)) + "\n").encode())
    _exit(0)


main()
