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

n lines, one piece weight in grams per line, accurate to one microgram. The implementations print six fractional digits, which is sufficient; that exact digit count is not an output requirement.

## Checking

The task-specific checker compares each output mass in grams with an independent Decimal reference at 60-digit working precision. For slice i starting at zero, integration gives `pi*a²*b*(3*n²-3*(2*i+1-n)²-1)/(12*n³)`. This positive-coefficient form avoids subtracting two rounded cumulative volumes. It permits absolute error at most 0.000001 g, with only 1e-40 g allowance for reference arithmetic; the tolerance is never multiplied by mass. The checker requires n lines with one finite decimal mass per line. Spaces around each mass and trailing whitespace are ignored. Ordinary scientific notation is accepted; underscores and other non-decimal token syntax are rejected before Decimal conversion. `python tests/test_checker.py` checks the microgram boundary and rejects a 0.2 g perturbation of a large slice, which the former relative comparison allowed.

## Examples

### Example 1

Input:

```
12.5 31.25 5
```

Output:

```
265.890003
634.045392
756.763855
634.045392
265.890003
```

## Solution

Put the axis along z with the middle at 0. The cross-section at height
z is a disc of radius (a/2)·√(1 − (2z/b)²), so its area is
π·a²/4·(1 − 4z²/b²). Its integral from 0 to z,

V(z) = π·a²/4·(z − 4z³/(3b²)),

gives the piece between cuts z₁ and z₂ as V(z₂) − V(z₁), with cuts at
−b/2 + b·i/n. The whole pineapple weighs π·a²·b/6, the sum of all
pieces. `O(n)`.

The volume function V is an oriented integral normalized by V(0) = 0. Thus V(z) is negative below the middle: the implementation comments use volume in this signed, antiderivative sense. A physical slice has ordered endpoints z₁ < z₂ and the positive mass V(z₂) − V(z₁). Taking an absolute value of each endpoint integral would be incorrect.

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

Measured Go tradeoff: unchanged simple records0.031s/1100KB; distinct normalized-formula records0.031s/288KB. Recorded time is equal and memory is812KB lower. The midpoint formula avoids subtracting nearby antiderivative values and manual microgram formatting avoids per-line general formatting; both retain O(n) arithmetic work. These observed runs do not demonstrate a time speedup. With optimized memory below1024KB the current criterion compares time only.

Optimized Java replaces Scanner with fixed-buffer FastInput for the decimal dimensions and slice count. The antiderivative, per-slice String.format and whole-answer StringBuilder remain unchanged. The current source-matched pair is faster and uses less memory than the teaching Java implementation. These complete-program measurements do not isolate the parser contribution; differing timings of unchanged bytes also show judge variation. Current receipts and measurements are listed in the tables.

## Language notes

Use the shared [rating criteria](../../../docs/RATING_CRITERIA.md): top ten or top 15% for all five families; below 1024 KB compare time only. With 1–10 eligible rivals on the exact compiler, replace ranks by the robust first/second/third reference and the 15% allowance, with at least one displayed timer tick for time. Rival runs below 0.015 s are excluded before cohort selection; a candidate time below 0.015 s is instead floored to 0.015 s. Ties share a rank. Apply the shared [rating criteria](../../../docs/RATING_CRITERIA.md). Memory strictly below 1024 KB is exempt; otherwise both metrics apply. Exact-compiler small cohorts use their designated reference and tick-aware time limit. A qualifying basic implementation closes its language family without a duplicate.

Current qualifying coverage reuses the readable basic C++, Go, Python and Rust implementations. Java is covered by its distinct optimized implementation. Basic Java remains as a teaching version even though its own measurements do not meet the numerical target. These roles and the source-specific evidence are independent: optimized Java does not qualify the basic Java source. Current rows have no obsolete target markers.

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
| [1562_geometry_optimized.java](1562_geometry_optimized.java) | Java 1.8 | geometry | O(n) | AC | 0.093 s | 1108 KB | 11345886 |
