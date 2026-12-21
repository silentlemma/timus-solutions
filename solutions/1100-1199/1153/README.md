# 1153. Recovering N from the sum 1 + 2 + … + N with up to 600 digits

[Timus 1153](https://acm.timus.ru/problem.aspx?space=1&num=1153) · difficulty 332 · math

Original problem by Evgeny Bryzgalov, from the Ural Team Programming Championship, Perm, April 2001, English round.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

A computer added up the integers from 1 to `N`, `0 < N < 10³⁰⁰`, and
printed the sum `S`, but `N` is lost. Given `S`, which is always such a
sum, find `N`.

Time limit: 1 second. Memory limit: 64 MB.

## Input

`S`.

## Output

`N`.

## Checking

Repository tests compare the output tokens exactly; whitespace between tokens is insignificant.

## Examples

### Example 1

Input:

```
78
```

Output:

```
12
```

## Solution

`S = N(N + 1)/2`, so `8S + 1 = 4N² + 4N + 1 = (2N + 1)²` is a perfect
square, and `N = (√(8S + 1) − 1) / 2`. The only difficulty is size: `S`
has up to 600 digits, so the square root needs big integers.

The long-hand method from school works digit by digit and needs only
multiplication by small numbers, addition, comparison and subtraction.
Split `8S + 1` into pairs of digits from the right. Keep the root found
so far, `r`, and a remainder. For each next pair, append it to the
remainder (multiply by 100 and add), then find the largest digit `x` with
`(20r + x)·x` not above the remainder, subtract that product, and append
`x` to the root. After the last pair the root is `2N + 1`; subtract one
and halve it from the top digit down. With about 300 pairs and at most
nine tries each over numbers of 600 digits, this is a few million digit
operations.

Pitfalls:

- `S` does not fit in any machine integer, nor does `N`;
- `8S + 1` may have an odd number of digits; a leading zero makes the
  pairs line up;
- `N = 1` gives `S = 1`, and the root of `9` is `3`.

The answers were checked on every test by computing `N(N + 1)/2` back
with Python integers.

## Optimized solutions

All four versions invert the same identity 8S + 1 = (2N + 1)² with an exact integer square root. Go uses fixed decimal arrays and brings down pairs of digits. For the root prefix r, it chooses the largest digit x with (20r + x)x at most the remainder, subtracts that contribution and appends x. It then subtracts one and halves the root. This takes O(L²) time and O(L) space, without general-purpose big integers or temporary strings. Python starts above the root at a power of two and applies integer Newton steps until they stop decreasing. With L input digits, O(L² log(L+1)) is a conservative bound using quadratic division.

Java keeps the BigInteger Newton iteration and replaces Scanner with a buffered byte reader for the single input token. Rust keeps decimal digit pairs but finds each trial digit by binary search instead of trying digits from nine down. This bounds the number of trials per position without changing the quadratic time bound. Its direct entry point explicitly flushes the answer before returning.

The optimized Go code finds each digit by binary search over 0 through 9. The trial product increases with the digit, so the largest feasible digit is unique.

Compared with the basic versions in the tables, the recorded runs show these differences. A single timing tick does not establish a repeatable speedup.

- **Python** — same time, less memory.
- **Java** — less time, less memory.
- **Rust** — less time, less memory.
- **Go** — less time, less memory.

## Language notes

These notes describe the simple implementations.

- Python uses `math.isqrt` on its built-in integers and Go uses
  `big.Int.Sqrt`.
- Java 8 has no `BigInteger.sqrt`, so it runs Newton's method,
  `x ← (x + D/x)/2`, from a power of two above the root.
- C++ and Rust have no big integers in the standard library and run the
  long-hand square root on decimal digits.

For the basic Go and Python versions, L counts the decimal input digits. B(L) denotes the combined cost of decimal conversion in both directions and the library integer square root on O(L) digits. The remaining shifts, additions and input handling take O(L) time. This model leaves the library's choice of algorithm open.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1153_math.cpp](1153_math.cpp) | G++ 13.2 x64 | math | O(L²) | AC | 0.015 s | 504 KB | 11280703 |
| [1153_math.go](1153_math.go) | Go 1.14 x64 | math | O(L + B(L)) | AC | 0.031 s | 1212 KB | 11280739 |
| [1153_math.java](1153_math.java) | Java 1.8 | math | O(L² log(L+1)) | AC | 0.140 s | 1676 KB | 11280808 |
| [1153_math.py](1153_math.py) | Python 3.12 x64 | math | O(L + B(L)) | AC | 0.093 s | 480 KB | 11280773 |
| [1153_math.rs](1153_math.rs) | Rust 1.75 x64 | math | O(L²) | AC | 0.046 s | 456 KB | 11280829 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1153_math_optimized.py](1153_math_optimized.py) | Python 3.12 x64 | math | O(L² log(L+1)) | AC | 0.093 s | 408 KB | 11311055 |
| [1153_math_optimized.java](1153_math_optimized.java) | Java 1.8 | math | O(L² log(L+1)) | AC | 0.125 s | 736 KB | 11324796 |
| [1153_math_implementation_optimized.rs](1153_math_implementation_optimized.rs) | Rust 1.75 x64 | math, implementation | O(L²) | AC | 0.031 s | 356 KB | 11328983 |
| [1153_math_binary_search_parsing_optimized.go](1153_math_binary_search_parsing_optimized.go) | Go 1.14 x64 | math, binary_search, parsing | O(L²) time; bounded decimal arrays | AC | 0.015 s | 312 KB | 11329520 |
