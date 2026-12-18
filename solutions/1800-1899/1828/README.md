# 1828. Approximation by a Progression

[Timus 1828](https://acm.timus.ru/problem.aspx?space=1&num=1828) · difficulty 478 · math

Original problem by Alexey Samsonov, from the XII USU Open Personal Contest, March 19, 2011.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

Given integers a₁, …, aₙ, find the arithmetic progression b₁, …, bₙ,
not necessarily of integers, that minimises Σ(aᵢ − bᵢ)².

Time limit: 0.5 seconds. Memory limit: 64 MB. The optimum is unique for n≥2.

## Input

n (2 ≤ n ≤ 10⁴), then a₁, …, aₙ, each at most 10⁴ in absolute value.

## Output

The first term and the common difference, with absolute or relative
error at most 10⁻⁶.

## Checking

The judge allows absolute or relative error at most 10⁻⁶ for each of the two numbers. Local float:1e-6 requires exactly two finite numeric tokens, comparing each with |actual−reference|≤10⁻⁶·max(1,|reference|). Whitespace and scientific notation are accepted; extra tokens, NaN and infinity are rejected.

## Examples

### Example 1

Input:

```
5
3 -1 4 8 6
```

Output:

```
1.000000000 1.500000000
```

### Example 2

Input:

```
5
-3 -3 -3 -3 -3
```

Output:

```
-3.000000000 0.000000000
```

## Solution

A progression is bᵢ = b + d·xᵢ with xᵢ = i − 1, so this is the least
squares line fitted to the points (xᵢ, aᵢ). Setting the derivatives in b
and d to zero gives the normal equations, whose solution is

d = (n·Σxa − Σx·Σa) / (n·Σx² − (Σx)²),  b = (Σa − d·Σx) / n.

All four sums are integers that fit in 64 bits (n·Σxa stays below
10¹⁶). C++, Go, Java and Rust then use floating point; Python keeps
exact fractions until output. The denominator is n²(n² − 1)/12, never 0
for n ≥ 2. `O(n)`.

The normal-equation determinant is positive for n≥2, so the quadratic objective is strictly convex and this stationary point is the unique minimum. Auxiliary storage differs: teaching C++, Go and Java accumulate sums while reading and use O(1) state. Teaching Python stores all parsed numbers and a slice, O(n); teaching Rust stores a vector and the input String. With I input bytes, retained input in Python/Rust adds O(I) peak storage. All four compact versions stream in O(1) auxiliary space. Reading costs O(I); canonical bounded integer tokens give I=O(n), matching table time O(n).

In the first own example, x̄=2 and ā=4. The centered covariance is 15 and squared position sum is 10: d=1.5 and b=4−1.5·2=1. The second example is constant, so b=−3 and d=0.

Pitfalls:

- the progression is fitted to positions 0 … n − 1, not to the values
  alone: the mean is not enough;
- Σx² is about 3·10¹¹ and n·Σx² about 3·10¹⁵, beyond 32 bits;
- the first term is b₁, the value at the first position, not the
  intercept at some other origin.

## Optimized solutions

New C++/Go/Java/Rust stream only A=Σaᵢ and B=Σ(i−1)aᵢ. Simplifying the same normal equations gives first=((4n−2)A−6B)/(n(n+1)) and step=(12B−6(n−1)A)/(n(n²−1)). Thus no Σx² accumulator or subtraction of rounded floating-point coefficients is needed. Numerators have magnitude below10¹³, denominators below10¹² under the input bounds. Exact integer long division generates nine decimal digits and rounds using twice the final remainder; each remainder-times-ten is below 10¹³, so all arithmetic fits signed64 bits. Output rounding error is at most0.5·10⁻⁹. Time O(n), auxiliary space O(1), bounded I/O without floating-point formatters. All bases remain; Python reuses its admitted base.

Teaching Python supplies qualifying coverage without a duplicate optimized file. Its admission uses the exact-compiler small-cohort comparison below, not ordinary ranks. Teaching sources remain alongside the different integer-output implementations.

## Language notes

Follow the common [rating criteria](../../RATING_CRITERIA.md). Below 1024 KB only time matters. Ordinary cohorts use top ten OR top 15%; 1–10 foreign entries on the exact compiler instead use the prescribed reference, a 15% memory allowance when needed, and the larger of 15% extra time and one displayed tick. Foreign times below 0.015 s are excluded before selecting cohorts; our shorter times are floored. No separate 30% improvement rule applies.

Python has three exact CPython 3.12 rivals. Third reference 10629429 measures 0.109 s/2080 KB. Limits are time max(0.12535,0.125)=0.12535 s and memory 2392 KB; the teaching run 0.093 s/1936 KB passes both. This reference override is mandatory even though ordinary family ranks are also displayed. The retained simple Python row therefore has no optimization-target marker.

C++ has 27 eligible current rivals, time 1/28 for both files; both are below 1024 KB. Java has 13 current rivals: teaching time 1/14 at 964 KB and compact time 4/14 at 388 KB both qualify by time. Go has no current rivals and falls back to one Go 1.3 submission; ordinary time 2/2 and memory 1/2 qualify for the 1256 KB teaching source, while compact 332 KB needs only time. A small fallback cohort does not activate the exact-compiler override.

Rust has no eligible foreign submission in any compiler version, so its numerical rank is unknown. The compact Rust star is historical and retained, not evidence of a measured failure; a separate individual review against the Accepted C++ integer-output reference closes qualitative coverage without inventing a rank.

Selected pairs are C++ 0.015 s/120 KB→0.015 s/68 KB, Go 0.031 s/1256 KB→0.031 s/332 KB, Java 0.093 s/964 KB→0.109 s/388 KB, Rust 0.031 s/536 KB→0.015 s/44 KB. Java trades displayed time for memory; tied ticks do not prove acceleration. Compact C++/Go/Java use 8192-byte input and bounded output; Rust uses C getchar/putchar with a direct C entry and constant-size digit scratch. The integer formulas are the same across all four. Python converts exact Fractions to floating point only for final formatting. Simple versions and every Accepted measurement are preserved.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1828_math.cpp](1828_math.cpp) | G++ 13.2 x64 | math | O(n) | AC | 0.015 s | 120 KB | 11328311 |
| [1828_math.go](1828_math.go) | Go 1.14 x64 | math | O(n) | AC | 0.031 s | 1256 KB | 11290410 |
| [1828_math.java](1828_math.java) | Java 1.8 | math | O(n) | AC | 0.093 s | 964 KB | 11328312 |
| [1828_math.py](1828_math.py) | Python 3.12 x64 | math | O(n) | AC | 0.093 s | 1936 KB | 11328313 |
| [1828_math.rs](1828_math.rs) | Rust 1.75 x64 | math | O(n) | AC | 0.031 s | 536 KB | 11328314 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1828_math_optimized.cpp](1828_math_optimized.cpp) | G++ 13.2 x64 | math | O(n) | AC | 0.015 s | 68 KB | 11315311 |
| [1828_math_optimized.go](1828_math_optimized.go) | Go 1.14 x64 | math | O(n) | AC | 0.031 s | 332 KB | 11315314 |
| [1828_math_optimized.java](1828_math_optimized.java) | Java 1.8 | math | O(n) | AC | 0.109 s | 388 KB | 11315307 |
| [1828_math_optimized.rs](1828_math_optimized.rs) \* | Rust 1.75 x64 | math | O(n) | AC | 0.015 s | 44 KB | 11315315 |

\* Accepted compact Rust; numerical rank is unknown because there are no eligible rivals. Its historical marker is retained; a separate source-bound algorithm review closes qualitative coverage.
