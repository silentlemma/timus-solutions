# 1457. Mean Position for Squared Distances

[Timus 1457](https://acm.timus.ru/problem.aspx?space=1&num=1457) · difficulty 69 · math

Original problem by Nikita Rybak, Dmitry Kovalioff and Ilya Grebnov, from Timus Top Coders: Second Challenge.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

Given N integer coordinates P[i] on a line (1≤N≤1000, 0≤P[i]≤10⁶), find a real coordinate x minimizing the average squared distance (1/N)·Σ(x−P[i])². Print x with at least six fractional digits.

Time limit: 1 second. Memory limit: 64 MB.

## Input

The first line contains N (1≤N≤1000). The second line contains all N integer positions P[i], with 0≤P[i]≤1000000.

## Output

The best point.

## Checking

The task-specific local checker recomputes the integer total A and count N from the input. It accepts one finite numeric token with at least six fractional digits when |N·x−A|≤N/(2·10⁶). This is a fixed absolute error of at most 0.0000005, allowing either rounding at an exact six-place midpoint. Decimal cross-multiplication keeps the check independent of the stored reference's rounding.

## Examples

### Example 1

Input:

```
4
0 2 7 10
```

Output:

```
4.750000
```

## Solution

The average of (x − P[i])² is a parabola in x whose derivative
2 (x − mean) vanishes at the arithmetic mean of the positions, so the
answer is the sum divided by N. The sum is at most 10⁹ and fits in a signed
32-bit integer. `O(N)`.

Pitfalls:

- rounding to six digits may differ between languages when the mean
  ends exactly in a five, as 1/128 does (test 05); any answer within the
  required precision is accepted.

## Optimized solutions

optimized Python implementation. Read all integer tokens from the binary input stream into one list. Its first element is the count N. Starting the sum at −N cancels that header, so the remaining sum is exactly the sum of the positions. This lets the built-in sum traverse the integer list without slicing it. Divide once by N and print six decimal places. Time and temporary storage are both O(N).

Optimized Java parses integers manually instead of Scanner and formats the mean without a general formatter. It rounds with exact integer arithmetic, (sum*10^6+N/2)/N, then writes the integer part and exactly six fractional digits.

Recorded comparisons: Java: equal time with less memory; Python: lower time and memory. These are paired judge observations, not a portable speed guarantee.

## Language notes

The shared [criteria](../../RATING_CRITERIA.md) govern the current rating target: top ten or top 15% for ordinary samples, replaced by the selected-reference/jitter/tick rule for 1–10 exact-compiler rivals. Memory is ignored only strictly below 1024 KB. Rival results below 0.015 s are excluded; only our time is floored.

The readable basic implementations already provide source-verified qualifying coverage for Rust; a separate fast file is not required for those families. The current solution tables retain each remaining implementation's own Accepted and paired measurements.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|------------|
| [1457_math.cpp](1457_math.cpp) | G++ 13.2 x64 | math | O(N) | AC | 0.001 s | 144 KB | 11286425 |
| [1457_math.go](1457_math.go) | Go 1.14 x64 | math | O(N) | AC | 0.015 s | 1120 KB | 11286427 |
| [1457_math.java](1457_math.java) | Java 1.8 | math | O(N) | AC | 0.109 s | 2612 KB | 11286431 |
| [1457_math.py](1457_math.py) | Python 3.12 x64 | math | O(N) | AC | 0.078 s | 504 KB | 11286429 |
| [1457_math.rs](1457_math.rs) | Rust 1.75 x64 | math | O(N) | AC | 0.015 s | 252 KB | 11286434 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|------------|
| [1457_math_optimized.java](1457_math_optimized.java) | Java 1.8 | math | O(N) | AC | 0.109 s | 412 KB | 11303608 |
| [1457_math_optimized.py](1457_math_optimized.py) | Python 3.12 x64 | math | O(N) | AC | 0.062 s | 432 KB | 11328147 |
