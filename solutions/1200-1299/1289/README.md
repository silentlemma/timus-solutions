# 1289. One-Way Ticket

[Timus 1289](https://acm.timus.ru/problem.aspx?space=1&num=1289) · difficulty 399 · math

Original problem by Leonid Volkov, from the Ural State University Personal Contest 2004.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

The compartments of a ship are numbered from 0 to 10^N − 1, every number
written with exactly N digits, leading zeros included; N is even and at
most 200 000. A compartment is free of ore on the way back when the
digital root of the first half of its number equals the digital root of
the second half. Count these compartments.

The digital root of a number is found by adding up its digits again and
again until a single digit remains; the digital root of 0 is 0.

Time limit: 1 second. Memory limit: 64 MB.

## Input

The even number N.

## Output

The count, in full.

## Checking

Token comparison, as in `tests.json`: output one complete nonnegative
decimal integer in canonical form. Whitespace around it is ignored;
leading zeros, extra tokens or omitted digits do not match. The entire
answer is compared, even when it has 200000 digits.

## Examples

### Example 1

Input:

```
8
```

Output:

```
11108890
```

## Solution

Let m = N / 2 and look at one half, a number from 0 to 10^m − 1. Its
digital root is 0 only for the number 0. For positive numbers the
digital root runs 1, 2, …, 9, 1, 2, … and 10^m − 1 is a multiple of 9,
so each root from 1 to 9 is taken by exactly k = (10^m − 1) / 9 numbers,
where k = 11…1 is written with m ones. The count is therefore

1 + 9 · k².

It has up to 200 000 digits, but no big-integer arithmetic is needed.
Since 9 · k = 10^m − 1, we get 9 · k² = k · 10^m − k: m ones followed by
m zeros, minus m ones. For m ≥ 2 this subtraction gives
1…1 0 8…8 9 (m − 1 ones, m − 1 eights), and adding 1 turns the final
89 into 90:

- m = 0: 1;
- m = 1: 10;
- m ≥ 2: m − 1 ones, a 0, m − 2 eights, then 90.

For example N = 6 gives 110890. The answer is printed as a string,
`O(N+1)` time and `O(N+1)` auxiliary space: all five simple versions
materialize the answer, including temporary repeated strings or builders.
The `+1` covers the one-digit result for `N=0`. Input text and buffered
I/O add their own storage; Python and Rust read the complete input, Java
reads its line. This is a string-construction algorithm, not big-integer
arithmetic whose digit conversion limit must be disabled.

Pitfalls:

- with N = 0 there is one compartment, and it counts (test 02);
- N = 2 does not follow the general pattern (test gen4);
- the answer for N = 200 000 has 200 000 digits (test gen3).

## Optimized solutions

Optimized Go and Rust stream the same decimal runs: for `h=N/2`,
`h=0` gives 1 and `h=1` gives 10; otherwise write `h−1` ones, a zero,
`h−2` eights and 90. Time remains `O(N+1)`, which matches output size.
Each repeated-digit block is at most 1024 bytes, so output workspace
is `O(B)` independent of `N`, including fixed buffered I/O. Rust also
retains its input line: `O(B+L)` including line length `L`; canonical
input contains just one bounded integer. No complete answer is stored.

The base [1289_math.cpp](1289_math.cpp), [1289_math.java](1289_math.java)
and [1289_math.py](1289_math.py) already cover their fast positions
without duplicate files. The saved audit admits Java (`0.093 s / 1272 KB`)
by ordinary ranking on both metrics, and C++ (`0.001 s / 396 KB`),
Python (`0.078 s / 648 KB`) and both Rust versions by ordinary time
ranking. Below 1024 KB only time is required. Raw 0.001-second receipts
remain recorded as measured; our comparison uses the shared 0.015-second
floor, while faster rival rows are excluded by the
[rating criteria](../../RATING_CRITERIA.md).

Go has no numerical reference. Its unchanged optimized source has a
previously recorded model-assisted qualitative review; adding Checking
changes that review’s statement binding, which needs explicit follow-up.
The existing Go marker is retained, with unknown numerical ranking
distinguished from failure. Meaningful simple sources remain without
optimization-target stars. Every source and paired Accepted receipt is
otherwise unchanged.

## Language notes

These notes describe the simple implementations.

- Python: since 3.11 converting an integer of more than 4300 digits to
  text raises an error unless the limit is lifted, one more reason to
  build the digits directly.

## Solutions

The earlier qualitative approval of `1289_math_optimized.go` has been individually revalidated against `1289_math.cpp` under the current documented constraints and checking rule. Both Accepted source hashes are unchanged, and the current repository suites passed for the candidate and reference. The renewed statement binding is recorded in the private review ledger. This is qualitative evidence for that source, not a numerical rank or approval of every distinct implementation.

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1289_math.cpp](1289_math.cpp) | G++ 13.2 x64 | math | O(N+1) | AC | 0.001 s | 396 KB | 11284549 |
| [1289_math.go](1289_math.go) | Go 1.14 x64 | math | O(N+1) | AC | 0.015 s | 1688 KB | 11284552 |
| [1289_math.java](1289_math.java) | Java 1.8 | math | O(N+1) | AC | 0.093 s | 1272 KB | 11284557 |
| [1289_math.py](1289_math.py) | Python 3.12 x64 | math | O(N+1) | AC | 0.078 s | 648 KB | 11284553 |
| [1289_math.rs](1289_math.rs) | Rust 1.75 x64 | math | O(N+1) | AC | 0.001 s | 596 KB | 11284561 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1289_math_optimized.go](1289_math_optimized.go) \* | Go 1.14 x64 | math | O(N+1) | AC | 0.015 s | 904 KB | 11311103 |
| [1289_math_optimized.rs](1289_math_optimized.rs) | Rust 1.75 x64 | math | O(N+1) | AC | 0.015 s | 180 KB | 11310566 |

\* Go has Accepted but no numerical ranking reference. Its earlier qualitative review needs the statement-binding follow-up above; the retained marker does not assert a measured failure.
