# 1120. The longest run of consecutive positive integers with a given sum

[Timus 1120](https://acm.timus.ru/problem.aspx?space=1&num=1120) · difficulty 87 · math

Original problem by Leonid Volkov, from the USU Open Collegiate Programming Contest, October 2001, Junior Session.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

Given `1 ≤ S ≤ 10^9`, find positive integers `A` and `N` with
`S = A + (A + 1) + … + (A + N − 1)` and `N` as large as possible.

Time limit: 0.5 seconds. Memory limit: 64 MB.

## Input

`S`.

## Output

`A N`.

## Checking

The output is compared token by token; extra whitespace does not matter.

## Examples

### Example 1

Input:

```
45
```

Output:

```
1 9
```

## Solution

The run sums to `N·A + N(N − 1)/2`, so for a given `N` the start is
`A = (S − N(N − 1)/2) / N`, which must be a positive integer. `A ≥ 1`
means `N(N + 1)/2 ≤ S`, so `N` is at most about `√(2S) ≈ 44721`. Try `N`
downwards from that bound and stop at the first one that divides; `N = 1`
always works. `O(√S)`.

Pitfalls:

- a square root may round up: start from `⌊√(2S)⌋` and lower `N` while
  `N(N + 1)/2 > S`;
- `N(N + 1)/2` for `N ≈ 44721` is about `10^9` and fits in 32 bits, but the
  C++, Go, Java and Rust solutions use 64-bit integers; Python uses
  arbitrary-precision integers;
- a power of two has no odd divisor greater than 1, so only `N = 1` works
  (test 08).

The manifest contains thirteen stored cases checked against saved expected answers. Enumerating starts and lengths for small S provides an independent validation method. For larger S, use the divisor characterization: N divides2S and2S/N-N+1 must be positive and even. These methods are separate from the bundled runner.

## Optimized solutions

The Java alternative parses the value byte by byte from System.in instead of Scanner and updates the residual numerator for the next shorter length in O(1), retaining the descending-length search.

optimized Rust implementation. Find the largest length satisfying N(N+1)/2<=S by integer binary search; then test lengths downwards until S-N(N-1)/2 is divisible by N. This removes floating-point square root without changing the descending search. Under S<=10^9 all binary-search products fit i64. Time O(log S+√S)=O(√S), auxiliary space O(1). The Rust variant reads and writes through the C runtime, without retaining a decoded input String or building a formatted output String. The simple Accepted source is preserved.

## Language notes

The 18 November 2026 notes describe a historical snapshot. Current
comparisons discard rival times below 0.015 s before cohort selection,
while our own smaller times are floored only for comparison. Paired
Accepted measurements remain raw. Use the shared current policy.

Current admission uses the shared [rating criteria](../../RATING_CRITERIA.md):
ordinary top-ten/top-15% comparisons or the exact-compiler small-cohort
reference when applicable, with time only below 1 MiB. A 30% gain and a
separate first-place language target are not admission criteria. Keep
meaningful teaching versions without optimization-target stars.

The readable basic implementations already provide source-verified qualifying coverage for Python; a separate fast file is not required for those families. The current solution tables retain each remaining implementation's own Accepted and paired measurements.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|------------|
| [1120_math.cpp](1120_math.cpp) | G++ 13.2 x64 | math | O(√S) | AC | 0.015 s | 128 KB | 11279266 |
| [1120_math.go](1120_math.go) | Go 1.14 x64 | math | O(√S) | AC | 0.031 s | 1064 KB | 11279268 |
| [1120_math.java](1120_math.java) | Java 1.8 | math | O(√S) | AC | 0.109 s | 1640 KB | 11279273 |
| [1120_math.py](1120_math.py) | Python 3.12 x64 | math | O(√S) | AC | 0.078 s | 444 KB | 11279271 |
| [1120_math.rs](1120_math.rs) | Rust 1.75 x64 | math | O(√S) | AC | 0.046 s | 220 KB | 11279275 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|------------|
| [1120_math_optimized.java](1120_math_optimized.java) | Java 1.8 | math | O(√S) | AC | 0.093 s | 368 KB | 11303709 |
| [1120_math_optimized.rs](1120_math_optimized.rs) | Rust 1.75 x64 | math | O(√S) | AC | 0.031 s | 56 KB | 11324861 |
