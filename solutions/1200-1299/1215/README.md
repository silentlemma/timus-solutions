# 1215. The smallest shell that still hits the target

[Timus 1215](https://acm.timus.ru/problem.aspx?space=1&num=1215) · difficulty 302 · geometry

Original problem by Anton Botov and Anatoly Uglov, from the USU Open Collegiate Programming Contest, October 2002, Junior Session.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

A shell lands at a given point and leaves a round crater as wide as the
shell. The target is a convex polygon with 3 to 100 corners listed
counterclockwise, all coordinates integers in `[−2000, 2000]`. Find the
smallest shell diameter whose crater touches the target, to three
decimals.

Time limit: 1 second. Memory limit: 64 MB.

## Input

The point of impact and `N`, then the `N` corners.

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

The crater touches the target exactly when its radius is at least the
distance from the impact to the polygon, so the answer is twice that
distance. If the point is inside or on the boundary, the distance is 0;
since the corners go counterclockwise, that is the case when the point is
on the left of, or on, every edge, which integer cross products decide
exactly. Otherwise the nearest point of the polygon lies on its boundary,
so the distance is the smallest distance to an edge as a segment: to the
foot of the perpendicular when it falls inside the segment, else to the
nearer end. `O(N)`.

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

The cached exact-source audit applies the shared [rating criteria](../../RATING_CRITERIA.md). Simple C++, simple CPython and both Rust versions qualify; Java fast coverage is `1215_geometry_optimized.java`, not its simple version. Both Java receipts take 0.109 s, but simple Java at 2004 KB requires memory too and fails, while optimized Java at 972 KB passes on time only. All meaningful simple sources remain unstarred teaching versions; no identical optimized copies are needed. CPython uses its exact-compiler reference comparison; Rust uses the same-language fallback. Below 1024 KB do not compare memory.

Go has no rivals in any version and no established numerical rank. Its optimized source has a separately saved statement/source-bound model-assisted comparison with manual batch-exception adjudication, not independent individual proof. These notes and own example leave its candidate/reference bytes and Task/Input/Output/Checking binding unchanged. The existing optimized-Go marker is retained neutrally, not treated as numerical failure proved by an empty table.

`1215_geometry_optimized.java`. Java retains the algorithm and its data structures described for the simple version. A fixed byte buffer and FastInput replace Scanner and its regular-expression and locale machinery. Integer tokens are parsed directly; strings still use UTF-8 decoding when requested, and decimal tokens retain explicit numeric conversion. Lookahead keeps a token only when needed. The output algorithm is unchanged. This removes general-purpose parsing overhead; the table describes algorithmic work, with input scanning linear in the number of bytes and a bounded input buffer.

Compared with `1215_geometry.java`: time 0.109 s → 0.109 s; memory 2004 KB → 972 KB.

## Language notes

These notes describe the simple implementations.

- All languages test the inside case with exact integer cross products
  and print with three decimals; Java formats with `Locale.US`.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1215_geometry.cpp](1215_geometry.cpp) | G++ 13.2 x64 | geometry | O(N) | AC | 0.015 s | 220 KB | 11283661 |
| [1215_geometry.go](1215_geometry.go) | Go 1.14 x64 | geometry | O(N) | AC | 0.031 s | 1084 KB | 11283662 |
| [1215_geometry.java](1215_geometry.java) | Java 1.8 | geometry | O(N) | AC | 0.109 s | 2004 KB | 11283664 |
| [1215_geometry.py](1215_geometry.py) | Python 3.12 x64 | geometry | O(N) | AC | 0.078 s | 568 KB | 11283663 |
| [1215_geometry.rs](1215_geometry.rs) | Rust 1.75 x64 | geometry | O(N) | AC | 0.031 s | 268 KB | 11283665 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1215_geometry_optimized.go](1215_geometry_optimized.go) \* | Go 1.14 x64 | geometry | O(N) | AC | 0.015 s | 284 KB | 11311224 |
| [1215_geometry_optimized.rs](1215_geometry_optimized.rs) | Rust 1.75 x64 | geometry | O(N) | AC | 0.015 s | 172 KB | 11311176 |
| [1215_geometry_optimized.java](1215_geometry_optimized.java) | Java 1.8 | geometry | O(N) | AC | 0.109 s | 972 KB | 11324786 |

\* Optimized Go retains its historical marker while numerical ranking is unknown. Its separate statement/source-bound qualitative review is described above; missing rivals do not prove a missed target.
