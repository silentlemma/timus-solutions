# 1073. The fewest square plots that cost exactly N

[Timus 1073](https://acm.timus.ru/problem.aspx?space=1&num=1073) · difficulty 140 · number_theory

Original problem by Stanislav Vasiliev, from the Ural State University Personal Contest Online, February 2001, Students Session.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

A square plot with side `a` costs `a²`. Spend exactly `N` (`1 ≤ N ≤ 60000`)
on as few plots as possible, that is, write `N` as a sum of the fewest
squares of positive integers. Print how many plots that takes.

Time limit: 1 second. Memory limit: 64 MB.

## Input

`N`.

## Output

The smallest number of squares.

## Checking

The output is compared token by token; extra whitespace does not matter.

## Examples

### Example 1

Input:

```
21
```

Output:

```
3
```

## Solution

The answer is never more than 4: by Lagrange's theorem every positive
integer is a sum of four squares. The other cases are easy to tell
apart.

- 1 if `N` is a perfect square.
- 2 if `N − a²` is a perfect square for some `1 ≤ a < √N`; that is at most
  244 checks.
- 4 if `N = 4^a (8b + 7)`: by Legendre's three-square theorem these are
  exactly the numbers that are not sums of three squares. Divide by 4
  while possible and look at the remainder modulo 8.
- 3 otherwise.

`O(√N)`.

All stored theorem-based solutions use O(1) auxiliary arithmetic
words: square tests, scans and removal of powers of four store no table
and use no recursion. General input/output buffering is separate. The
optional dynamic program discussed below would need O(N) table entries;
it is an alternative, not a repository implementation.

A dynamic programming solution over all amounts,
`best[v] = 1 + min best[v − a²]`, also fits in the limits for compiled
languages at `O(N√N)`, about 10 million steps, but it is slow in Python,
and the theorems make it unnecessary.

Pitfalls:

- the factor `4^a` matters: 28 = 4 · 7 also needs four squares, so testing
  only `N mod 8 = 7` is not enough;
- a square root in floating point is rounded before squaring back, so a
  result like `6.9999…` does not hide a perfect square.

The formula was checked against the dynamic programming for every `N` up
to 60000.

## Optimized solutions

optimized Java implementation. Keep the square-count number theory: test one square, remove powers of four, and apply Legendre's 8b+7 case for four squares. For the two-square test use a monotone pair scan, starting at 1 and floor(sqrt(n)), instead of taking a square root for each candidate. Too small a sum increments the left endpoint; too large decrements the right. If no pair exists the answer is three. Removing powers of four preserves the minimum count. O(sqrt(N)) time, O(1) storage; N<=60000 keeps products in int. Read the single integer byte by byte without Scanner. The unchanged teaching source stays readable. The actual Java count function was compared against independent dynamic programming for every input 1..60000.

Exact-source Java 1.8 Accepted : 0.093 s / 344 KB. Saved 2026-11-20 compiler-cohort comparison: time 2/210, memory 2/210. Below 1024 KB strict admission uses time only: top ten or top 15%, with ties sharing a rank and percentile cutoff rounded up. The cached audit confirms time-only admission, matching the unstarred Java row; no separate first-place target applies. The previously documented optimized run  was 0.125 s / 352 KB; that is a separate historical pair, not this source's current measurement. Teaching sources remain unchanged.

- optimized Java implementation: 0.093 s / 344 KB; retained teaching base basic Java implementation: 0.109 s / 1596 KB.

### Measured gains

The current Java Accepted reduces memory from 1596 KB to 344 KB
(about 78.4%). This is a measured gain, not an independent admission gate.
Current admission follows the shared [rating criteria](../../RATING_CRITERIA.md)
and optimized Java qualifies by time only below 1 MiB. Teaching sources
are preserved and a separate first-place requirement does not apply.

## Language notes

The list below records the historical 31 October 2026 snapshot, not
an exhaustive list of current qualifying sources. The current cached
audit also confirms simple Python by time only. C++/Rust below 1 MiB
compare time only; Go base compares both small-cohort reference metrics.
Reuse qualifying bases without identical optimized copies.

- basic C++ implementation.
- basic Go implementation.
- basic Rust implementation.

- Python uses exact `math.isqrt`. The other languages use a floating-point
  square root to obtain an integer candidate, then verify its square with exact
  integer arithmetic; precision suffices for that candidate throughout this range.
  The optimized Java pair scan separately starts from a floored square root.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1073_number_theory.cpp](1073_number_theory.cpp) | G++ 13.2 x64 | number_theory | O(√N) | AC | 0.015 s | 132 KB | 11278937 |
| [1073_number_theory.go](1073_number_theory.go) | Go 1.14 x64 | number_theory | O(√N) | AC | 0.031 s | 1076 KB | 11278938 |
| [1073_number_theory.java](1073_number_theory.java) | Java 1.8 | number_theory | O(√N) | AC | 0.109 s | 1596 KB | 11278942 |
| [1073_number_theory.py](1073_number_theory.py) | Python 3.12 x64 | number_theory | O(√N) | AC | 0.078 s | 440 KB | 11278940 |
| [1073_number_theory.rs](1073_number_theory.rs) | Rust 1.75 x64 | number_theory | O(√N) | AC | 0.015 s | 228 KB | 11278944 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1073_number_theory_optimized.java](1073_number_theory_optimized.java) | Java 1.8 | number_theory | O(sqrt(N)) time; O(1) storage | AC | 0.093 s | 344 KB | 11327336 |
