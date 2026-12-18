# 1305. Convex Hull

[Timus 1305](https://acm.timus.ru/problem.aspx?space=1&num=1305) · difficulty 704 · geometry

Original problem from the Second Ural Team Student Programming Championship, Yekaterinburg, April 3–4, 1998.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

Given N points, 1 ≤ N ≤ 100 000, with integer coordinates from 0 to 1000
(points may repeat), build their "regular convex hull": the smallest
convex set containing them whose boundary is a closed polyline with
every side either parallel to an axis or at 45° to the axes. Print its
vertices counterclockwise, each once, from any starting vertex, with
no three consecutive vertices (cyclically) on one line.

Time limit: 1 second. Memory limit: 64 MB.

## Input

N, then N lines with x followed by y, separated by spaces.

## Output

The vertices, one per line as x followed by y, separated by spaces.
Do not print a vertex count or repeat the starting vertex.

## Checking

The hull is unique, but its walk may start at any vertex. The checker
accepts the expected vertex list turned round to any starting point.

## Examples

### Example 1

Input:

```
5
1 1
5 1
5 4
1 4
3 2
```

Output:

```
1 1
5 1
5 4
1 4
```

## Solution

A side of the hull can only point in one of eight directions, so its
outward normal is one of (1, 0), (1, 1), (0, 1), (−1, 1) and their
opposites. The smallest convex set with such sides is the intersection
of the tightest half-plane for each normal:

minX ≤ x ≤ maxX, minY ≤ y ≤ maxY, minS ≤ x + y ≤ maxS, minD ≤ x − y ≤ maxD.

One pass over the points finds these eight extremes. Going
counterclockwise from the bottom side, each corner is where an axis
line meets a diagonal one, for example (minS − minY, minY) and
(maxD + minY, minY) at the ends of the bottom side. All eight corners
have integer coordinates. Every one of the eight lines touches a real
point, so the corners always come in this order, but a side may have
zero length, and then its two corners coincide. Equal neighbours (also
around the end) are merged, and that is all the cleaning needed: the
sides that remain point in different directions of the eight, each
turning left from the one before, so no corner is left in the middle of
a straight side. A single point or a segment is what remains when all
sides but none or two vanish.

The geometric work takes `O(N)` time; complete processing takes
`O(I+N)` for I input bytes including whitespace. There are at most
eight output vertices. Let B be bounded I/O storage and H the longest
input line in bytes. Simple C++, Go and Java use `O(B)` auxiliary
space. Simple Python retains input tokens and the x, y, sum and
difference lists: `O(I+N+B)`. Simple Rust retains the input String
and point Vec: `O(I+N+B)`. Optimized C++, Go, Java and Rust use
`O(B)` space. Optimized Python retains one line and its split words:
`O(H+B)`. This is `O(1)` for the usual bounded-width one-point-per-line
representation; arbitrary spaces may increase H. All versions retain
only a bounded number of corners and bounded output.

Pitfalls:

- a single point, even repeated, is printed once (tests 02 and 03);
- points on one line in one of the eight directions give a segment with
  two vertices (tests 04 and 05), but any other slope widens into a
  real polygon (test 06);
- several corners can coincide in a row, as at every tip of the
  diamond in test 09, where the axis-parallel sides have length 0.

An independent exact-rational oracle intersects every pair of the
eight supporting lines, rejects infeasible intersections and builds
their ordinary convex hull. Both actual Python main functions are
checked on all 511 nonempty subsets of a 3 × 3 grid and 300 seeded
point sets. All stored/generated cases and language outputs are
checked against this hull, accepting cyclic shifts and handling
single points and segments separately.

## Language notes

- The simple C++, Go and Java versions keep only the eight extremes while reading; Python
  and Rust read all the points first, which still fits easily.

## Optimized solutions

All versions use the same eight supporting bounds and cyclic duplicate
removal. C++ replaces `scanf` and a dynamic hull vector with an
8192-byte `fread` parser and an eight-element `std::array` compacted
by `std::unique`. Go replaces `Scanner`/`Atoi` and `fmt` with buffered
byte parsing and `strconv.AppendInt` into a 128-byte output array.
Java replaces `StreamTokenizer` and `ArrayList<int[]>` with an
8192-byte parser, two fixed coordinate arrays and cyclic duplicate
skipping; its bounded `StringBuilder` remains. Python replaces the
whole-input split and four N-element integer lists with a line/word
generator, streamed point pairs and scalar comparisons; the current
line and its words remain live. Rust replaces the input String,
point Vec and repeated extrema scans with `BufReader::bytes` decimal
parsing, scalar updates and a fixed corner array. The hull is the
same, possibly with a different starting vertex. The saved Python
run uses less memory but more time.

Python 3.12 x64, submission 11319476. Time 0.093 → 0.156 s, memory 25612 → 540 KB.

G++ 13.2 x64, submission 11319478. Time 0.093 → 0.015 s, memory 180 → 88 KB.

Rust 1.75 x64, submission 11319507. Time 0.015 → 0.015 s, memory 3692 → 204 KB.

Go 1.14 x64, submission 11319554. Time 0.031 → 0.015 s, memory 1664 → 908 KB.

Java 1.8, submission 11322001. Time 0.109 → 0.062 s, memory 492 → 400 KB.

**Timus submissions for the simple versions**

G++ 13.2 x64 №11322246 · Go 1.14 x64 №11322247 · Java 1.8 №11322248 · Python 3.12 x64 №11322250 · Rust 1.75 x64 №11322251.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|---|
| [1305_geometry.cpp](1305_geometry.cpp) | G++ 13.2 x64 | geometry | O(N) | AC | 0.093 s | 180 KB | 11322246 |
| [1305_geometry.go](1305_geometry.go) | Go 1.14 x64 | geometry | O(N) | AC | 0.031 s | 1664 KB | 11322247 |
| [1305_geometry.java](1305_geometry.java) | Java 1.8 | geometry | O(N) | AC | 0.109 s | 492 KB | 11322248 |
| [1305_geometry.py](1305_geometry.py) | Python 3.12 x64 | geometry | O(N) | AC | 0.093 s | 25612 KB | 11322250 |
| [1305_geometry.rs](1305_geometry.rs) | Rust 1.75 x64 | geometry | O(N) | AC | 0.015 s | 3692 KB | 11322251 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|---|
| [1305_geometry_optimized.py](1305_geometry_optimized.py) | Python 3.12 x64 | geometry | O(N) | AC | 0.156 s | 540 KB | 11319476 |
| [1305_geometry_optimized.cpp](1305_geometry_optimized.cpp) | G++ 13.2 x64 | geometry | O(N) | AC | 0.015 s | 88 KB | 11319478 |
| [1305_geometry_optimized.rs](1305_geometry_optimized.rs) | Rust 1.75 x64 | geometry | O(N) | AC | 0.015 s | 204 KB | 11319507 |
| [1305_geometry_optimized.go](1305_geometry_optimized.go) | Go 1.14 x64 | geometry | O(N) | AC | 0.015 s | 908 KB | 11319554 |
| [1305_geometry_optimized.java](1305_geometry_optimized.java) | Java 1.8 | geometry | O(N) | AC | 0.062 s | 400 KB | 11322001 |
