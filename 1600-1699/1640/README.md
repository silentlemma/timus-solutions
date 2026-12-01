# 1640. Circle of Winter

[Timus 1640](https://acm.timus.ru/problem.aspx?space=1&num=1640) · difficulty 178 · geometry

Original problem by Dmitry Ivankov (prepared by Alexander Ipatov), from the USU Junior Contest, October 2008.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

Given n distinct lattice points, none at the origin, construct a circle with radius at most 10000 metres. Its centre must differ from every input point, all input points must lie inside or on the circle, and at least one must lie on its boundary. There is no requirement to minimize the radius. Any valid centre and radius are accepted; a solution is guaranteed.

Time limit: 1 second. Memory limit: 64 MB.

## Input

The first line contains n, 1≤n≤100. The next n lines each contain integer coordinates x,y in metres, |x|,|y|≤1000. Points are pairwise distinct and (0,0) is excluded.

## Output

The centre and the radius, accurate to 10⁻⁹. Any valid answer is
accepted.

## Checking

The repository uses `judging: checker`, not exact comparison with the example circle. It requires exactly three finite numbers x,y,r with 0≤r≤10000+10⁻⁶. The centre must be at least 10⁻⁶ from each input point; all distances must be ≤r+10⁻⁶ and at least one must differ from r by ≤10⁻⁶. These are the local checker tolerances; the output contract separately requests 10⁻⁹ accuracy. Whitespace and equivalent numeric spellings may differ, but extra/missing tokens, nonfinite numbers and invalid circles fail.

## Examples

### Example 1

Input:

```
5
3 4
-3 4
0 -5
1 1
-2 0
```

Output:

```
0 0 5
```

### Example 2

Input:

```
2
1 1
-1 -1
```

Output:

```
0 0 1.4142135624
```

## Solution

Choose the origin, which is guaranteed not to be an input point. Set the radius to the maximum distance of a point from it. A farthest point is on the boundary and all others are inside or on it. The radius is at most 1000·√2<10000, so the construction is always valid. Scan the n points once in O(n) numerical work; reading arbitrary raw text of length I adds O(I) parsing. The centre of a minimum enclosing circle is not needed and might coincide with an input point.

## Optimized solutions

Java [1640_geometry_optimized.java](1640_geometry_optimized.java) reads signed integers through a refillable 4096-byte buffer instead of Scanner. It still calls Math.hypot per point and uses String.format with Locale.US and ten fractional places; the output was not replaced with a custom formatter. Its paired #11307283 is 0.093 s / 916 KB versus #11288469 at 0.140 s / 2032 KB: historical reductions of 33.57% time and 54.92% memory. Those measurements are observations, not a separate admission rule.

Rust [1640_geometry_optimized.rs](1640_geometry_optimized.rs) reads integer pairs through C getchar, tracks max(x²+y²) exactly in i64, and computes one square root at the end. Since the square sum is at most 2000000, it and its conversion to f64 are exact. C printf emits ten fractional digits without a decoded input String or a formatted Rust String. Numerical state is O(1), time O(n); C library buffers remain. #11325103 is 0.031 s / 96 KB, while teaching #11304017 is 0.062 s / 268 KB. All simple sources remain available.

## Language notes

Teaching C++/Go/Java stream points and keep only the largest radius, O(1) numerical storage plus library buffers. Python retains all split input tokens, O(I); teaching Rust retains both the whole String and a Vec<f64>, O(I+n). Java’s alternative has a fixed 4096-byte buffer and still uses locale-fixed general formatting. Rust’s alternative avoids the full-input/vector allocations and n hypot calls; its signed i64 squares and ten-place output are safe at the bounds.

The 18 November 2026 snapshot was historical: it lacked a comparable Rust result, so it did not establish a numerical rank then. That absence and measured base improvement are not current admission grounds. The current cached audit finds qualifying teaching C++, Go, Python and Rust; both optimized alternatives qualify, including Java coverage. Simple Java remains for clarity without the optimized speed requirement. Apply the common [rating criteria](../../RATING_CRITERIA.md), with time only strictly below 1024 KB, documented small-cohort/tick handling and no separate first-place or 30% improvement rule. All seven exact source files, substantive comments and paired Accepted table measurements are unchanged.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1640_geometry.cpp](1640_geometry.cpp) | G++ 13.2 x64 | geometry | O(n) | AC | 0.015 s | 148 KB | 11288466 |
| [1640_geometry.go](1640_geometry.go) | Go 1.14 x64 | geometry | O(n) | AC | 0.015 s | 1112 KB | 11288467 |
| [1640_geometry.java](1640_geometry.java) | Java 1.8 | geometry | O(n) | AC | 0.140 s | 2032 KB | 11288469 |
| [1640_geometry.py](1640_geometry.py) | Python 3.12 x64 | geometry | O(n) | AC | 0.078 s | 488 KB | 11288468 |
| [1640_geometry.rs](1640_geometry.rs) | Rust 1.75 x64 | geometry | O(n) | AC | 0.062 s | 268 KB | 11304017 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1640_geometry_optimized.java](1640_geometry_optimized.java) | Java 1.8 | geometry | O(n) | AC | 0.093 s | 916 KB | 11307283 |
| [1640_geometry_optimized.rs](1640_geometry_optimized.rs) | Rust 1.75 x64 | geometry | O(n) | AC | 0.031 s | 96 KB | 11325103 |
