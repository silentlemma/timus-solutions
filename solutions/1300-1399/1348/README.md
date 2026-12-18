# 1348. Expanding a disk to reach and cover a segment

[Timus 1348](https://acm.timus.ru/problem.aspx?space=1&num=1348) · difficulty 177 · geometry

Original problem by Pavel Egorov, from the School Championship, March 2005.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

Given a closed disk of centre C and radius L, find the minimum increase of its radius to intersect segment AB and the minimum increase to contain the entire segment. All seven values are integers, L ≥ 0 and each coordinate has absolute value at most 10000.

Time limit: 1 second. Memory limit: 64 MB.

## Input

Read seven integers Ax, Ay, Bx, By, Cx, Cy and L separated by spaces or line breaks.

## Output

Print the increases for intersection and containment, in that order, one per line with two digits after the decimal point.

## Checking

Tests use exact text comparison after normalizing line endings and trimming final whitespace. An independent test computes the saved distances with decimal square roots. Case 12 has a first increase just below 0.375. Rounding the projected coordinates first can produce 0.38 instead of 0.37.

## Examples

### Example 1

Input:

```
1 6 9 6
5 3 1
```

Output:

```
2.00
4.00
```

## Solution

Project C onto AB using t = (C−A)·(B−A)/|B−A|² clamped to [0,1]. For A = B set t = 0. Take the distance to A+t(B−A) for intersection and the larger endpoint distance for containment. For either distance d the increase is max(0,d−L). In the example the distances are 3 and 5, so radius 1 needs 2 or 4 more.

The squared distance is a convex quadratic in t. Only a strictly interior projection needs the perpendicular distance. Its square is P/Q = cross(B−A,C−A)² / |B−A|². Otherwise use the smaller squared endpoint distance with Q = 1. This also handles a point segment. The maximum is always at an endpoint.

Since L is integral, round d to hundredths before subtracting 100L and clamping at zero. The result before subtraction reaches a positive integer j exactly when (2j−1)² ≤ floor(40000P/Q). Search for the last such j below 3000000, returning zero if there is none. Python counts odd thresholds directly with integer square root. Other versions split P into quotient and remainder before scaling. The absolute cross product is at most 8·10⁸, so P fits in signed 64 bits. Both P div Q and P mod Q are at most 8·10⁸, so multiplying either by 40000 is safe.

## Optimized solutions

C++ and Rust use C input and output functions. They accumulate digits of L only until the value covers the whole coordinate box, avoiding a token buffer. Java replaces Scanner with a buffered byte reader and passes the complete radius token to Double.parseDouble.

## Language notes

All distances are at most 20000√2, so any radius of 30000 or more gives two zeros. Even when a very long integer becomes positive infinity in a floating parser, capping it before integer conversion is safe. Cases 09–11 cover large radii. For k input characters the worst-case reading time is O(k). Geometry takes constant space and a bounded number of steps. Storing input text costs up to O(k) space, while native streaming uses constant explicit state plus library buffers.

The buffered Java version prints the whole part and the two fractional digits separately. The recorded runs improve both time and memory in C++ and Java. At the effective timing resolution, the Rust alternative uses less memory without a time penalty.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1348_geometry.cpp](1348_geometry.cpp) | G++ 13.2 x64 | geometry | O(k) | AC | 0.031 s | 388 KB | 11341438 |
| [1348_geometry.go](1348_geometry.go) | Go 1.14 x64 | geometry | O(k) | AC | 0.031 s | 1072 KB | 11341398 |
| [1348_geometry.java](1348_geometry.java) | Java 1.8 | geometry | O(k) | AC | 0.14 s | 1760 KB | 11341439 |
| [1348_geometry.py](1348_geometry.py) | Python 3.12 x64 | geometry | O(k) | AC | 0.062 s | 580 KB | 11341444 |
| [1348_geometry.rs](1348_geometry.rs) | Rust 1.75 x64 | geometry | O(k) | AC | 0.015 s | 248 KB | 11341448 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1348_geometry_optimized.cpp](1348_geometry_optimized.cpp) | G++ 13.2 x64 | geometry | O(k) | AC | 0.015 s | 116 KB | 11341460 |
| [1348_geometry_optimized.java](1348_geometry_optimized.java) | Java 1.8 | geometry | O(k) | AC | 0.093 s | 580 KB | 11341458 |
| [1348_geometry_optimized.rs](1348_geometry_optimized.rs) | Rust 1.75 x64 | geometry | O(k) | AC | 0.015 s | 88 KB | 11341464 |
