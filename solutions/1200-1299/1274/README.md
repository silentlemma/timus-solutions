# 1274. Fractional arithmetic

[Timus 1274](https://acm.timus.ru/problem.aspx?space=1&num=1274) · difficulty 678 · math

Original problem by Sergey Volchenkov, Vladimir Pinaev and Michael Kopachev, from the Central Russia regional quarterfinal of the ACM ICPC 2003–2004, Rybinsk, October 15–16, 2003.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

Add, subtract, multiply or divide two fractions written as mixed
numbers, such as `-7 3/4`, `8 1/2`, `-7/11`, `0` or `11`. The sign is
written only for negative numbers, a zero integer part is left out
when there is a fraction, and the fraction is left out when it is zero.
Input fractions may be reducible; the answer must be written the same
way, fully reduced. Integer parts and numerators are at most 30 000,
denominators from 1 to 30 000, for the input and the answer alike.

Time limit: 1 second. Memory limit: 64 MB.

## Input

The first fraction, the operation sign, the second fraction, each on
its own line. The operation is one of `+`, `-`, `*`, `/`. Every written
fractional numerator is strictly smaller than its denominator; the second
operand of division is nonzero. The input and result obey the stated bounds.

## Output

The result.

## Checking

Token-by-token comparison, as in `tests.json`. Output the fully reduced result
in the required mixed-number form. A mixed result has two tokens; a pure
integer or fraction has one. Whitespace between tokens is ignored, but an
equivalent unreduced fraction, an omitted sign or extra tokens are rejected.

## Examples

### Example 1

Input:

```
-4 2/6
*
-1 1/2
```

Output:

```
6 1/2
```

## Solution

Turn each operand into a signed numerator over a denominator:
w n/d becomes ±(w·d + n)/d. Apply the operation with the usual
formulas, move a negative denominator's sign to the numerator, and
divide both by their greatest common divisor. Then write the sign, the
integer part and the remainder over the denominator, leaving out
whichever parts are zero. Intermediate products stay below 10¹⁸, well
inside 64 bits: with `M = 30000`, each converted numerator has magnitude
at most `M² + M - 1`, whose square is below 10¹⁸. Let `I` be the number of
input bytes and `B` the fixed I/O buffers. Parsing plus Euclid takes
`O(I + log M)` word operations. Simple C++, Go and Python use `O(I + B)`
auxiliary space for text and buffers. Simple Java and Rust additionally
use an `O(log M)` recursive Euclid stack, so their space is
`O(I + B + log M)`. With the fixed numeric domain and canonical three-line
format, all these storage bounds are bounded constants.

Pitfalls:

- a zero result is written `0`, without a sign (tests 02, 09);
- an integer result has no fraction part, and a result of magnitude below
  one has no integer part (tests 04, 06);
- dividing by a negative number moves the sign into the denominator,
  which must be moved back (test 04);
- the operation `-` on its own line must not be mistaken for the sign of
  a fraction.

All nine sources pass the 18 test cases; their outputs are also checked
independently with Python's exact `Fraction` arithmetic.

## Language notes

- The simple versions separate the sign while parsing the operand fields
  and print an integer, a proper fraction or a mixed number. The byte-based
  alternatives below use the same arithmetic and formatting rules.

## Optimized solutions

Go parses the digits directly from the buffered input bytes. Go 1.14 x64, submission 11318448. Time 0.046 → 0.015 s, memory 1048 → 968 KB.

Python reads byte strings and reduces the fractional remainder after extracting the whole part. Python 3.12 x64, submission 11318456. Time 0.078 → 0.093 s, memory 556 → 540 KB.

**Timus submissions for the simple versions**

G++ 13.2 x64 №11321879 · Go 1.14 x64 №11322040 · Java 1.8 №11322043 · Python 3.12 x64 №11322042 · Rust 1.75 x64 №11322044.

Java reuses a fixed byte buffer to read each line and parses the digits in place. Java 1.8, submission 11321991. Time 0.093 → 0.078 s, memory 740 → 356 KB.

Rust reduces the fraction with Euclid's algorithm and formats the integers into a fixed buffer. Rust 1.75 x64, submission 11323303. Time 0.046 → 0.062 s, memory 232 → 44 KB.

The optimized Go and Java versions use fixed buffers (`O(B)` auxiliary
space) for the specified short lines. Optimized Python uses `O(I + B)`
space for line/field objects and the I/O buffers. Optimized Rust uses a
128-byte input array and a 64-byte output array on canonical input, with
an `O(I + B)` heap fallback for padded input. Their Euclid loops use
constant stack space. All versions take `O(I + log M)` word operations.

The comparisons above use the exact paired receipts in the tables, rather
than minima from different runs. Python and Rust use less memory in these
recorded runs but take longer. The saved audit admits every listed version
by the ordinary ranking rule; below 1024 KB it compares time only, while
the simple Go receipt requires both time and memory.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|---|
| [1274_math.cpp](1274_math.cpp) | G++ 13.2 x64 | math | O(I + log M) | AC | 0.015 s | 408 KB | 11321879 |
| [1274_math.go](1274_math.go) | Go 1.14 x64 | math | O(I + log M) | AC | 0.046 s | 1048 KB | 11322040 |
| [1274_math.java](1274_math.java) | Java 1.8 | math | O(I + log M) | AC | 0.093 s | 740 KB | 11322043 |
| [1274_math.py](1274_math.py) | Python 3.12 x64 | math | O(I + log M) | AC | 0.078 s | 556 KB | 11322042 |
| [1274_math.rs](1274_math.rs) | Rust 1.75 x64 | math | O(I + log M) | AC | 0.046 s | 232 KB | 11322044 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|---|
| [1274_math_optimized.go](1274_math_optimized.go) | Go 1.14 x64 | math | O(I + log M) | AC | 0.015 s | 968 KB | 11318448 |
| [1274_math_optimized.py](1274_math_optimized.py) | Python 3.12 x64 | math | O(I + log M) | AC | 0.093 s | 540 KB | 11318456 |
| [1274_math_optimized.java](1274_math_optimized.java) | Java 1.8 | math | O(I + log M) | AC | 0.078 s | 356 KB | 11321991 |
| [1274_math_optimized.rs](1274_math_optimized.rs) | Rust 1.75 x64 | math | O(I + log M) | AC | 0.062 s | 44 KB | 11323303 |
