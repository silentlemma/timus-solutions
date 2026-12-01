# 1118. The number with the smallest sum of proper divisors per unit

[Timus 1118](https://acm.timus.ru/problem.aspx?space=1&num=1118) · difficulty 103 · number_theory

Original problem by Leonid Volkov, from the USU Open Collegiate Programming Contest, October 2001, Junior Session.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

The ratio of a positive integer `N` is the sum of its proper divisors
(those below `N`) divided by `N`. For `1 ≤ I ≤ J ≤ 10^6`, print a number
in `[I, J]` with the smallest ratio.

Time limit: 2 seconds. Memory limit: 64 MB.

## Input

`I J` on one line.

## Output

The number with the smallest ratio.

## Checking

The output is compared token by token; extra whitespace does not matter.

## Examples

### Example 1

Input:

```
32 36
```

Output:

```
35
```

## Solution

The number 1 has no proper divisors, ratio 0, and wins whenever `I = 1`.
A prime `p` has ratio `1/p`, so among primes the largest is best. It also
beats every composite `n ≤ J` in the range: a composite has a divisor
`d ≥ √n` besides 1, so its ratio is at least `(1 + √n)/n`, and the largest
prime below `J` is above `J/2` (Bertrand's postulate), which makes `1/p`
smaller. So scan down from `J` and stop at the first prime.

Only when the range holds no prime at all must the ratios be compared; such
a range lies inside a prime gap, at most 113 numbers below `10^6`. Each
divisor sum takes `O(√n)` by trial division, and two ratios are compared
exactly as `σ(a)·b < σ(b)·a`, the smaller number winning a tie. In all,
`O(g · √J)` for the longest gap `g`.

Pitfalls:

- `I = 1` must answer 1, not the largest prime;
- in a range without primes the best number need not be the largest, nor a
  square: `[24, 28]` gives 25, `[8, 10]` gives 9;
- comparing ratios in floating point is unnecessary, the cross product
  fits in 64 bits.

The answers were checked against a sieve of the divisor sums of every
number up to `10^6` with an exact comparison over the whole range, on
every test, on 200 random ranges below 3000 and on the longest prime gap
below a million.

## Optimized solutions

`1118_number_theory_optimized.rs`. Retain exact divisor-sum ratio comparison and the smallest-number tie rule. Detect primes by stopping at the first divisor instead of computing their full divisor sums. A largest prime p may return early when 3p>H: every composite has proper-divisor sum at least 3, so its ratio is at least 3/H, while the prime’s is 1/p. Otherwise scan the entire interval and cache the best divisor sum, avoiding its repeated recomputation. L=1 still returns one. Worst-case O((H-L+1)√H), O(1) auxiliary space; integer cross-products avoid floating comparisons.

The Rust implementation also changes the runtime path: it has a C
entry point and reads/writes through C-runtime getchar/putchar via FFI.
It parses endpoints into scalars and formats decimal output in a fixed
20-byte scratch array, with no retained input String or output builder.
These are I/O changes in addition to the prime-test/divisor-sum changes.

The 18 November 2026 notes describe a historical snapshot. Current
comparisons discard rival times below 0.015 s before cohort selection,
while our own smaller times are floored only for comparison. Paired
Accepted measurements remain raw. Use the shared current policy.

The optimized Java solution reads the input byte by byte instead of
using `Scanner` and merges the two passes into one: going down from `J`
it also keeps the number with the smallest ratio seen so far, so when it
reaches `I` without meeting a prime the answer is already known. On equal
ratios the smaller number, met later, replaces the earlier one.
Java: 0.093 s / 372 KB instead of 0.109 s / 1552 KB.

## Language notes

The added sources are compared using the 18 November 2026 snapshot of other authors on current judge compilers. There is no submission-ID or date cutoff. Ties share a place, and times below 0.015 s are compared as 0.015 s. The ranks below concern these new sources; existing sources retain their own historical Accepted metrics.

The current source-bound cache has eligible Rust rivals and confirms
ordinary time-rank admission at 48 KB, with memory excluded. Its
measured gain over the base is not a separate admission rule. Simple
C++/Python/Rust and optimized Java also pass time rank; Go passes both
small-cohort metrics. Simple Java remains a teaching version below target.

Current admission uses the shared [rating criteria](../../RATING_CRITERIA.md):
ordinary top-ten/top-15% comparisons or the exact-compiler small-cohort
reference when applicable, with time only below 1 MiB. A 30% gain and a
separate first-place language target are not admission criteria. Keep
meaningful teaching versions without optimization-target stars.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|------------|
| [1118_number_theory.cpp](1118_number_theory.cpp) | G++ 13.2 x64 | number_theory | O(g · √J), g ≤ 114 | AC | 0.015 s | 128 KB | 11279249 |
| [1118_number_theory.go](1118_number_theory.go) | Go 1.14 x64 | number_theory | O(g · √J), g ≤ 114 | AC | 0.031 s | 1060 KB | 11279251 |
| [1118_number_theory.java](1118_number_theory.java) | Java 1.8 | number_theory | O(g · √J), g ≤ 114 | AC | 0.109 s | 1552 KB | 11279254 |
| [1118_number_theory.py](1118_number_theory.py) | Python 3.12 x64 | number_theory | O(g · √J), g ≤ 114 | AC | 0.093 s | 440 KB | 11279252 |
| [1118_number_theory.rs](1118_number_theory.rs) | Rust 1.75 x64 | number_theory | O(g · √J), g ≤ 114 | AC | 0.031 s | 212 KB | 11279256 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|------------|
| [1118_number_theory_optimized.java](1118_number_theory_optimized.java) | Java 1.8 | number_theory | O(g · √J), g ≤ 114 | AC | 0.093 s | 372 KB | 11303559 |
| [1118_number_theory_optimized.rs](1118_number_theory_optimized.rs) | Rust 1.75 x64 | number_theory | O((H-L+1)√H) worst; O(1) space | AC | 0.015 s | 48 KB | 11325513 |
