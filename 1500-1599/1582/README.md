# 1582. Bookmakers

[Timus 1582](https://acm.timus.ru/problem.aspx?space=1&num=1582) · difficulty 123 · math

Original problem by Sergey Pupyrev, prepared by Vladimir Yakovlev, from the ACM ICPC 2007–2008 NEERC Eastern Subregional Contest, Yekaterinburg, October 27, 2007.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

A match has three outcomes with the best odds k₁, k₂ and k₃ (0.01 …
100): a bet of x on the right outcome pays k·x, a wrong one pays
nothing. Split bets totalling 1000 pounds over the three outcomes so as
to get back the most in the worst case, and print that amount rounded to
the nearest integer.

Time limit: 1 second. Memory limit: 64 MB.

Stakes x₁,x₂,x₃ are nonnegative real amounts summing to 1000; stakes and payouts may be fractional, with no integer or currency-unit restriction. Round the final positive payout to the nearest integer, with an exact half rounded upward.

## Input

k₁, k₂ and k₃.

## Output

The guaranteed payout, rounded.

## Checking

Repository tests compare the complete output text, ignoring only trailing whitespace. Preserve meaningful spaces, line breaks, case and punctuation.

## Examples

### Example 1

Input:

```
6 6 6
```

Output:

```
2000
```

### Example 2

Input:

```
0.03 0.03 0.09
```

Output:

```
13
```

## Solution

Bet xᵢ on outcome i, with x₁ + x₂ + x₃ = 1000; outcome i pays kᵢ·xᵢ. To
guarantee a payout P, every outcome must pay at least P, so xᵢ ≥ P / kᵢ,
and adding the three inequalities gives 1000 ≥ P·(1/k₁ + 1/k₂ + 1/k₃).
The bets xᵢ = P / kᵢ reach this bound, so the best guaranteed payout is

P = 1000 / (1/k₁ + 1/k₂ + 1/k₃).

Read each decimal exactly as a / 10ˢ. Starting with N = 1 and D = 0,
for each odd update D = D·a + N·10ˢ, then N = N·a. Now P = 1000·N / D.
Use arbitrary-length integers and binary-search the largest integer m
such that 2·1000·N ≥ (2 m − 1)·D; this rounds exact halves up without
floating-point error. The answer is at most ⌊1000·100 / 3⌋, so the search
takes a constant number of steps. With L decimal digits in the input
(after expanding any exponent), time is `O(L^2)` and space is `O(L)`.

Pitfalls:

- with odds above 3 each, the guaranteed payout is more than the
  stake, as in the first example;
- an exact half rounds up: odds 2, 10 and 25 give 1562.5 and the answer
  1563, while `printf("%.0f")` would round to even and print 1562
  (test 08);
- binary floating point can turn an exact half into a value just below
  it: odds 0.02, 0.02 and 0.03 give exactly 7.5, so the answer is 8
  (test 10). Decimal precision is not bounded, so use exact arithmetic
  rather than adding an epsilon.

## Optimized solutions

alternative Python implementation. Keep the exact rational harmonic payout, but round it directly as floor((2*1000*numerator+denominator)/(2*denominator)) instead of binary-searching payouts. Parse decimal/scientific notation from bytes, remove zero padding before constructing powers, and build coefficient integers in nine-digit chunks. Chunking avoids the coefficient conversion digit limit without weakening precision or half-up rounding. The recorded Accepted is on PyPy 3.10. The exponent still uses int(), so an excessively zero-padded exponent can hit the conversion limit on CPython; unrestricted CPython input support is not claimed. I is input size and D the size of normalized integer operands; storage O(I+D), with big-integer operation costs depending on D. Positive odds and all three outcomes remain unchanged; flush before the standalone exit.

For this accepted PyPy source, let I be raw input bytes and W the maximum decimal width of normalized integer operands, including coefficients, powers and products. A conservative schoolbook upper bound is O(I+W²) time and O(I+W) space. Scanning/removing padding costs O(I); building a W-digit coefficient in nine-digit chunks costs O(W²) in total, and only three odds and a constant number of power/product/quotient operations are needed. Schoolbook multiplication and division give O(W²) bounds; faster built-ins may improve this. For valid odds in [0.01,100], the numerical exponent magnitude is bounded by mantissa length plus a constant, so parsing its zero padding does not require exponentially large integer state. The separate CPython exponent-conversion limitation above still applies.

Compared with basic Python implementation: time 0.078 s → 0.109 s; memory 532 KB → 292 KB.

The optimized Java solution reads the three odds with `BufferedReader`
and `StringTokenizer` instead of a `Scanner`, avoiding its regular
expressions and locale data. The arithmetic stays exact, with the odds
in `BigDecimal` and the comparisons in `BigInteger`, so only reading the
input gets cheaper: optimized Java implementation.

### Measured gains

The following are observed Accepted comparisons, with each source/compiler pair kept intact. Percentage changes are descriptive, not a separate 30% admission rule. Meaningful simple and distinct earlier implementations remain available. The Python comparison crosses runtimes: base  is CPython 3.12, while  is PyPy 3.10, so it does not isolate an algorithmic speedup.

- optimized Java implementation: time reduction +14.68%; memory reduction
  +57.08%; base: basic Java implementation.

optimized C++ implementation. Keep exact rational arithmetic and half-up rounding, with no floating-point epsilon. Store nonnegative integers in base-10^9 u32 limbs; normalize leading/trailing decimal padding and scientific scale before constructing the limb arrays. Accumulate N,D for P=1000 N/D, then binary-search the bounded rounded answer using 2000 N >= (2 m-1)D and small-factor products. Exact halves round upward. Let B be raw input length and Q the normalized decimal precision needed by the odds and their products: schoolbook work is O(B+Q²), with O(B+Q) storage. The raw digit buffer still costs O(B); padding is not expanded into large limb arrays.

Compared with basic C++ implementation: time 0.031 s → 0.015 s; memory 388 KB → 156 KB.

optimized Rust implementation. Keep exact rational arithmetic and half-up rounding, with no floating-point epsilon. Store nonnegative integers in base-10^9 u32 limbs; normalize leading/trailing decimal padding and scientific scale before constructing the limb arrays. Accumulate N,D for P=1000 N/D, then binary-search the bounded rounded answer using 2000 N >= (2 m-1)D and small-factor products. Exact halves round upward. Let B be raw input length and Q the normalized decimal precision needed by the odds and their products: schoolbook work is O(B+Q²), with O(B+Q) storage. The raw digit buffer still costs O(B); padding is not expanded into large limb arrays.

Compared with basic Rust implementation: time 0.046 s → 0.015 s; memory 212 KB → 64 KB.

## Language notes

Use the shared [rating criteria](../../RATING_CRITERIA.md): top ten or top 15% for all five families; below 1024 KB compare time only. With 1–10 eligible rivals on the exact compiler, replace ranks by the robust first/second/third reference and the 15% allowance, with at least one displayed timer tick for time. Rival runs below 0.015 s are excluded before cohort selection; a candidate time below 0.015 s is instead floored to 0.015 s. Ties share a rank. A 30% improvement or a separate first-place language target is not a current admission route.

Historical comparison, 18 November 2026, under the earlier comparator: alternative C++ was recorded at time 1/103 and memory 7/103; alternative Python at time 23/34 and memory 1/34. These archived places are not recomputed here and are not the current admission test. The earlier lack of a Rust comparison does not describe the current cached cohort.

Current coverage uses alternative C++ and Java, the existing Go and CPython bases, and qualifying Rust files. Below 1024 KB only time counts. The distinct PyPy direct-rounding source remains Accepted but misses the current numerical time target; it remains an unmarked basic algorithm alternative with its own paired Accepted measurements in the table. The CPython base already covers Python, so no duplicate alternative copy is needed. Neither the PyPy memory saving nor a historical 30% improvement establishes current admission.

Current table roles follow the [implementation policy](../../IMPLEMENTATION_POLICY.md). The basic table preserves readable solutions and useful different algorithms; a qualifying basic already closes its language. Separate optimized rows are selected by recorded time first and lower memory at equal time. Historical tuning names do not override the table roles.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1582_math.cpp](1582_math.cpp) | G++ 13.2 x64 | math | O(L^2) | AC | 0.031 s | 388 KB | 11304410 |
| [1582_math.go](1582_math.go) | Go 1.14 x64 | math | O(L^2) | AC | 0.031 s | 1192 KB | 11298030 |
| [1582_math.java](1582_math.java) | Java 1.8 | math | O(L^2) | AC | 0.109 s | 1780 KB | 11304013 |
| [1582_math.py](1582_math.py) | Python 3.12 x64 | math | O(L^2) | AC | 0.078 s | 532 KB | 11304014 |
| [1582_math.rs](1582_math.rs) | Rust 1.75 x64 | math | O(L^2) | AC | 0.046 s | 212 KB | 11304419 |
| [1582_math_optimized.py](1582_math_optimized.py) | PyPy 3.10 x64 | math | O(I+W²); O(I+W) space | AC | 0.109 s | 292 KB | 11325490 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1582_math_optimized.java](1582_math_optimized.java) | Java 1.8 | math | O(L^2) | AC | 0.093 s | 764 KB | 11304379 |
| [1582_math_optimized.cpp](1582_math_optimized.cpp) | G++ 13.2 x64 | math | O(B+Q²) | AC | 0.015 s | 156 KB | 11325058 |
| [1582_math_optimized.rs](1582_math_optimized.rs) | Rust 1.75 x64 | math | O(B+Q²) | AC | 0.015 s | 64 KB | 11325102 |
