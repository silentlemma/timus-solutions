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

`1457_math_optimized.py`. Read all integer tokens from the binary input stream into one list. Its first element is the count N. Starting the sum at −N cancels that header, so the remaining sum is exactly the sum of the positions. This lets the built-in sum traverse the integer list without slicing it. Divide once by N and print six decimal places. Time and temporary storage are both O(N).

The simple CPython run #11286429 used 0.078 s / 504 KB. The earlier PyPy implementation #11324843 used 0.156 s / 248 KB. The new CPython run #11328147 used 0.062 s / 432 KB.

`1457_math_optimized.rs`. Keep the arithmetic mean that minimizes the sum of squared distances. Sum the N integer positions exactly, then perform only the final floating-point division and print six fractional digits. N<=1000 and positions<=10^6 bound the sum by 10^9, exactly representable in f64. Time O(N); numerical meaning and output precision are unchanged. Accumulate positions as they arrive, so the input String and value vector disappear. Auxiliary state O(1); printf emits the one f64 mean. The Rust variant reads and writes through the C runtime, without retaining a decoded input String or building a formatted output String. The simple Accepted source is preserved.

Compared with `1457_math.rs`: time 0.015 s → 0.031 s; memory 252 KB → 88 KB.

The optimized Java solution parses the numbers by hand instead of
`Scanner` and prints the mean without a formatter: it rounds the exact
value with integers, `(sum · 10⁶ + N / 2) / N`, and writes the integer
part and six digits of the fraction: 412 KB instead of 2612 KB, with
the same time.

## Language notes

The shared [criteria](../../RATING_CRITERIA.md) govern the current rating target: top ten or top 15% for ordinary samples, replaced by the selected-reference/jitter/tick rule for 1–10 exact-compiler rivals. Memory is ignored only strictly below 1024 KB. Rival results below 0.015 s are excluded; only our time is floored. There is no separate first-place or 30%-improvement admission rule.

In the saved sample, optimized CPython ranks 3/71 by time and 23/71 by memory; 432 KB makes time sufficient. The base at 0.078 s ranks 14/71 by time and does not qualify. Rust has no eligible current-compiler rival, but the recorded same-language fallback includes one Rust 1.25 result after excluding two faster-than-0.015 rows. Simple Rust passes time 1/2; optimized Rust passes time 2/2. Both ignore memory below 1024 KB. Thus Rust admission is established by the recorded fallback ranking, not by an empty sample or memory improvement. Historical paired runs above remain unchanged.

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
| [1457_math_optimized.rs](1457_math_optimized.rs) | Rust 1.75 x64 | math | O(N) | AC | 0.031 s | 88 KB | 11324854 |
