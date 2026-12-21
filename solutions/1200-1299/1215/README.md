# 1215. The smallest shell that still hits the target

[Timus 1215](https://acm.timus.ru/problem.aspx?space=1&num=1215) · difficulty 302 · geometry

Original problem by Anton Botov and Anatoly Uglov, from the USU Open Collegiate Programming Contest, October 2002, Junior Session.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

Given a point and a convex polygon, find the smallest diameter of a closed disk centred at the point that intersects the polygon, including its boundary. The 3 to 100 vertices are listed counterclockwise. All coordinates are integers in [−2000, 2000]. Round the diameter to three decimal places.

Time limit: 1 second. Memory limit: 64 MB.

## Input

The first line gives the two coordinates of the impact point and N. Each of the next N lines gives the two coordinates of one vertex in counterclockwise order.

## Output

The smallest diameter with three decimals.

## Checking

Repository tests compare the complete output text, ignoring only trailing whitespace. Preserve meaningful spaces, line breaks, case and punctuation.

## Examples

### Example 1

Input:

```
7 7 4
0 0
4 0
4 3
0 3
```

Output:

```
10.000
```

## Solution

The disk touches the target exactly when its radius is at least the
distance from the impact to the polygon, so the answer is twice that
distance. If the point is inside or on the boundary, the distance is 0;
since the corners go counterclockwise, that is the case when the point is
on the left of, or on, every edge, which integer cross products decide
exactly. Otherwise the nearest point of the polygon lies on its boundary,
so the distance is the smallest distance to an edge as a segment: to the
foot of the perpendicular when it falls inside the segment, else to the
nearer end. `O(N)`.

For exact rounding in the basic programs and optimized Java, let d be the point-to-segment distance. Minimize floor(4000² d²) over all segments. Taking the integer square root of the result gives floor(4000 d_min), since flooring commutes with the minimum and does not change the integer part of the root. This counts half-thousandths of the diameter. Add one and divide by two with integer division to round to thousandths. Test 10 has diameter 6400.002499999999999237… and must print 6400.002.

For a perpendicular projection d² = P/Q, where P is the squared cross product and Q is the squared edge length. In fixed-width arithmetic, scale the quotient and remainder separately to avoid forming 4000² P. Both Q and d² are at most 32,000,000, and the absolute cross product is at most 32,000,000. Its square and both scaled terms fit in signed 64 bits. Python uses isqrt directly. In the other basic versions and optimized Java a binary search below 2²⁵ suffices, since 4000 times the diagonal of the coordinate box is smaller.

All versions perform `O(N)` geometric work, plus `O(I)` input-byte processing for input length I. Simple C++/Go/Java retain two coordinate arrays: `O(N)` auxiliary space plus reader buffers. Simple Python retains the whole split input, vertices and an explicit edge list; simple Rust retains the input String, a parsed integer vector and vertices: both use `O(I + N)` space. Optimized Java changes the reader but retains the same coordinate arrays, `O(N + B)` space with bounded buffer B. Optimized Go/Rust retain only the first/previous vertex, best squared-distance fraction and fixed I/O buffers: `O(1)` space under the coordinate bounds. Their final corrected root/rounding uses bounded-width integers rather than arbitrary-size arithmetic.

Pitfalls:

- a point on the boundary counts as a hit with diameter `0.000`;
- distances to the whole lines of the edges are too small when the
  nearest point is a corner;
- the answer is a diameter, twice the distance.

The answers were compared with a separately written solution on 300
random targets with shots outside, inside and at the corners.

## Optimized solutions

Go and Rust process polygon edges as their vertices arrive, retaining only the first and previous vertices. Integer cross products test which side of each edge contains the point, and dot products select the nearest endpoint or the interior projection. Squared distances stay as integer fractions, compared with 128-bit cross-products. After finding the minimum, an integer-corrected square root and an exact half-unit comparison round the diameter to three decimal places. Both versions use fixed byte I/O buffers and constant auxiliary space. Go transfers its buffers directly through the standard handles.

Compared with the basic versions in the tables, the recorded runs show these differences. A single timing tick does not establish a repeatable speedup.

- **Go** — less time, less memory.
- **Rust** — less time, less memory.
- **Java** — less time, less memory.

## Language notes

These notes describe the simple implementations.

- All languages test the inside case with exact integer cross products
  and print with three decimals; Java formats with `Locale.US`.

The optimized Java program replaces Scanner with a fixed byte buffer, avoiding regular-expression and locale processing on input. It still stores coordinates in arrays. Optimized Java prints the decimal parts directly, padding the fractional part with a temporary leading digit instead of using a locale formatter.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1215_geometry.cpp](1215_geometry.cpp) | G++ 13.2 x64 | geometry | O(N) | AC | 0.015 s | 184 KB | 11344023 |
| [1215_geometry.go](1215_geometry.go) | Go 1.14 x64 | geometry | O(N) | AC | 0.031 s | 1068 KB | 11344024 |
| [1215_geometry.java](1215_geometry.java) | Java 1.8 | geometry | O(N) | AC | 0.125 s | 1840 KB | 11344027 |
| [1215_geometry.py](1215_geometry.py) | Python 3.12 x64 | geometry | O(N) | AC | 0.078 s | 656 KB | 11344025 |
| [1215_geometry.rs](1215_geometry.rs) | Rust 1.75 x64 | geometry | O(N) | AC | 0.062 s | 224 KB | 11344026 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1215_geometry_optimized.go](1215_geometry_optimized.go) | Go 1.14 x64 | geometry | O(N) | AC | 0.015 s | 284 KB | 11311224 |
| [1215_geometry_optimized.rs](1215_geometry_optimized.rs) | Rust 1.75 x64 | geometry | O(N) | AC | 0.015 s | 172 KB | 11311176 |
| [1215_geometry_optimized.java](1215_geometry_optimized.java) | Java 1.8 | geometry | O(N) | AC | 0.093 s | 448 KB | 11344028 |
