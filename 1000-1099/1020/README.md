# 1020. The length of a thread around round nails

[Timus 1020](https://acm.timus.ru/problem.aspx?space=1&num=1020) · difficulty 100 · geometry

Original problem from the Second Team Programming Contest for Schoolchildren of the Sverdlovsk Region, October 7, 2000. Original authors: Alexander Petrov and Nikita Shamgunov.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

`N` round nail heads (`1 ≤ N ≤ 16`) of the same radius `R` stand at the
vertices of a convex polygon, given in order around it (clockwise or
counter-clockwise); the heads do not overlap and the coordinates are at most
100 in absolute value. A thread is pulled tight around all the heads. Find
its length, rounded to two digits after the decimal point.

Time limit: 1 second. Memory limit: 64 MB.

## Input

`N` and the real number `R`, then `N` lines with the real coordinates of the
centres, in order around the polygon.

## Output

The length of the thread with two digits after the decimal point.

## Checking

The statement requires the length rounded to two decimal places. Local
tests compare one finite numeric token using
`abs(actual - expected) <= 0.01 * max(1, abs(expected))`; extra whitespace
is ignored. This is the repository's `float:0.01` rule, not a fixed
absolute-error claim about the original judge.

## Examples

### Example 1

Input:

```
3 1
0 0
3 0
0 4
```

Output:

```
18.28
```

### Example 2

Input:

```
1 2.5
1.5 -2.0
```

Output:

```
15.71
```

## Solution

The thread consists of straight segments and arcs. Each straight segment is
tangent to two neighbouring heads on the outer side, so it is the side
between their centres shifted outwards by `R`: its length equals the side of
the polygon. At a nail the thread turns from one side's direction to the
next one's along an arc of radius `R`, by the exterior angle of the polygon
at that vertex. The exterior angles of a convex polygon add up to a full
turn, `2π`, so all the arcs together make one circle of radius `R`.

Answer: the perimeter of the polygon plus `2πR`, `O(N)`.

The `O(N)` bound counts geometric operations on floating-point coordinates.
The teaching versions store `O(N)` coordinate values; optimized C++ and
Java keep only the first/previous points, with `O(1)` geometric state.
Python and Rust retain complete input and add `O(I)` bytes for input
preparation, where `I` is input length. Optimized Java also has a growable
`O(T)` current-token buffer, with `T` the longest token length, plus fixed
I/O buffers. Reading the input costs `O(I)` byte processing; numeric-token
conversion has its own length-dependent cost. Here `N <= 16`.

Pitfalls:

- `N = 1`: the thread is just the circle `2πR`; `N = 2`: the "perimeter"
  is the distance there and back;
- the polygon may be given clockwise — the formula does not care;
- print with exactly two decimals.

## Optimized solutions

The optimized C++ solution walks the polygon while reading, without storing the vertices: 156 KB rather than 224 KB at the same measured time.

`1020_geometry_optimized.java`. Keep the streaming polygon-length calculation. A reusable growable character array collects the current numeric token; Double.parseDouble still receives a new String, so this is not a custom floating-point parser. It removes the per-token builder, decoder and temporary byte-array layers while retaining the 1 KB input buffer. Output still uses BigDecimal.valueOf(length), scale two, HALF_UP and toPlainString. The simple Java version remains.

Exact-source Accepted #11326599: 0.093 s / 796 KB. In the saved Java 1.8 sample of 2026-11-20: time rank 15/424, memory rank 9/424.

This unstarred Java source meets the shared
[rating criteria](../../RATING_CRITERIA.md); its 796 KB memory makes the
comparison time-only. There is no separate language target.

Compared with `1020_geometry.java`: time 0.109 s → 0.093 s; memory 2096 KB → 796 KB.

## Language notes

The same formula everywhere. The simple Java solution parses and prints
with `Locale.US`, so that the decimal separator is a point.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|------------|
| [1020_geometry.cpp](1020_geometry.cpp) | G++ 13.2 x64 | geometry | O(N) | AC | 0.015 s | 224 KB | 11278243 |
| [1020_geometry.go](1020_geometry.go) | Go 1.14 x64 | geometry | O(N) | AC | 0.015 s | 1084 KB | 11278244 |
| [1020_geometry.java](1020_geometry.java) | Java 1.8 | geometry | O(N) | AC | 0.109 s | 2096 KB | 11278246 |
| [1020_geometry.py](1020_geometry.py) | Python 3.12 x64 | geometry | O(N) | AC | 0.062 s | 392 KB | 11278245 |
| [1020_geometry.rs](1020_geometry.rs) | Rust 1.75 x64 | geometry | O(N) | AC | 0.031 s | 264 KB | 11278249 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|------------|
| [1020_geometry_optimized.cpp](1020_geometry_optimized.cpp) | G++ 13.2 x64 | geometry | O(N) | AC | 0.015 s | 156 KB | 11303701 |
| [1020_geometry_optimized.java](1020_geometry_optimized.java) | Java 1.8 | geometry | O(N) | AC | 0.093 s | 796 KB | 11326599 |
