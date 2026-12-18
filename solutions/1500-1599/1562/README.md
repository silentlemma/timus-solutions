# 1562. GM-pineapple

[Timus 1562](https://acm.timus.ru/problem.aspx?space=1&num=1562) · difficulty 402 · geometry

Original problem by Denis Musin, from the Twelfth Ural State University Programming Championship, October 6, 2007.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

A pineapple is a prolate ellipsoid of revolution of width a and height
b (1 ≤ a < b ≤ 100, in centimetres). It lies on its side and is cut
across its axis into n pieces of equal thickness (1 ≤ n ≤ 100). One
cubic centimetre weighs one gram. Print the weight of every piece in
the order they are cut, to a microgram.

Time limit: 1 second. Memory limit: 64 MB.

## Input

a, b and n on one line; a and b may be fractional.

## Output

n lines, the weights in grams with six digits after the point.

## Checking

Repository tests compare numeric tokens with |actual-reference| <= 0.000001·max(1,|reference|), reject nonfinite values, and compare nonnumeric tokens exactly.

## Examples

### Example 1

Input:

```
15 20.5 8
```

Output:

```
103.773800
273.585474
386.793256
443.397147
443.397147
386.793256
273.585474
103.773800
```

## Solution

Put the axis along z with the middle at 0. The cross-section at height
z is a disc of radius (a/2)·√(1 − (2z/b)²), so its area is
π·a²/4·(1 − 4z²/b²). Its integral from 0 to z,

V(z) = π·a²/4·(z − 4z³/(3b²)),

gives the piece between cuts z₁ and z₂ as V(z₂) − V(z₁), with cuts at
−b/2 + b·i/n. The whole pineapple weighs π·a²·b/6, the sum of all
pieces. `O(n)`.

Pitfalls:

- a is the full width, not the radius;
- the sizes may be fractional (tests 05 and the example);
- generated sizes must still satisfy 1 ≤ a < b after rounding ties
  (gen1/gen4; regression seed 1318341 in mode 1);
- the end pieces of a long thin pineapple weigh only hundredths of a
  gram, and they still need six digits (test 04).

The formula uses O(n) arithmetic work and O(1) numeric working state. Output has Z = O(n) characters because dimensions are bounded and precision is fixed. Java and simple Rust retain the full O(Z) answer string; simple C++, Go and Python emit through ordinary bounded stream buffers. Optimized Go retains the answer in a fixed2048-byte output buffer, sufficient for at most100slices, and uses fixed256-byte refillable input. Whole-input Python/Rust readers additionally retain O(I) input bytes. Input processing is O(I), separate from the slice formula.

## Optimized solutions

The Go version normalizes the vertical coordinate to [−1, 1]. For a slice with midpoint m and half-width h, the mean of the squared coordinate is m² + h²/3. Multiply one minus this mean by the slice thickness and the central disc area to get its weight directly. After rounding to whole micrograms, a fixed buffer formats the weight with six decimal digits. syscall.Read and syscall.Write use standard handles, retry interrupted calls and complete partial writes.

Measured Go tradeoff: unchanged simple #11287682 records0.031s/1100KB; distinct normalized-formula #11311208 records0.031s/288KB. Recorded time is equal and memory is812KB lower. The midpoint formula avoids subtracting nearby antiderivative values and manual microgram formatting avoids per-line general formatting; both retain O(n) arithmetic work. These observed runs do not demonstrate a time speedup. With optimized memory below1024KB the current criterion compares time only.

`1562_geometry_optimized.java` replaces Scanner with fixed-buffer FastInput for the two decimal dimensions and positive slice count. The antiderivative, per-slice String.format and whole-answer StringBuilder remain unchanged. Its recorded0.140s/1116KB versus0.109s/2072KB simple pair shows lower memory and higher time, not a demonstrated computational speedup. Generic signed-parser helpers are not part of the geometric algorithm.

Compared with `1562_geometry.java`: time 0.109 s → 0.14 s; memory 2072 KB → 1 116 KB.

## Language notes

Use the shared [rating criteria](../../RATING_CRITERIA.md): top ten or top 15% for all five families; below 1024 KB compare time only. With 1–10 eligible rivals on the exact compiler, replace ranks by the robust first/second/third reference and the 15% allowance, with at least one displayed timer tick for time. Rival runs below 0.015 s are excluded before cohort selection; a candidate time below 0.015 s is instead floored to 0.015 s. Ties share a rank. A 30% improvement or a separate first-place language target is not a current admission route.

Current qualifying coverage reuses the unchanged simple C++, Go, Python and Rust sources; Java uses its distinct optimized file. The simple Java measurement alone misses the current target and is retained for teaching. Simple-only rows are not separate optimization targets, so the obsolete Java/Python/Rust teaching stars are removed. No identical copies are created. Every metric pair remains attached to its own exact Accepted source.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1562_geometry.cpp](1562_geometry.cpp) | G++ 13.2 x64 | geometry | O(n) | AC | 0.015 s | 156 KB | 11287681 |
| [1562_geometry.go](1562_geometry.go) | Go 1.14 x64 | geometry | O(n) | AC | 0.031 s | 1100 KB | 11287682 |
| [1562_geometry.java](1562_geometry.java) | Java 1.8 | geometry | O(n) | AC | 0.109 s | 2072 KB | 11287687 |
| [1562_geometry.py](1562_geometry.py) | Python 3.12 x64 | geometry | O(n) | AC | 0.093 s | 424 KB | 11287683 |
| [1562_geometry.rs](1562_geometry.rs) | Rust 1.75 x64 | geometry | O(n) | AC | 0.015 s | 268 KB | 11287689 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1562_geometry_optimized.go](1562_geometry_optimized.go) | Go 1.14 x64 | geometry | O(n) | AC | 0.031 s | 288 KB | 11311208 |
| [1562_geometry_optimized.java](1562_geometry_optimized.java) | Java 1.8 | geometry | O(n) | AC | 0.14 s | 1116 KB | 11324813 |
