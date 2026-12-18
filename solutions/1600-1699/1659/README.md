# 1659. Regular Triangles

[Timus 1659](https://acm.timus.ru/problem.aspx?space=1&num=1659) · difficulty 650 · geometry

Original problem by Vladimir Yakovlev, from the NEERC 2008 Eastern Subregional Quarterfinal.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

A regular triangle is given. Mark six more points, three strictly inside
it and three strictly outside, so that the nine points are the vertices
of at least nine regular triangles, the given one included. Any two of
the nine points must be at least 1 apart, every new point must be at
least 0.1 from the sides of the triangle, and sides count as equal when
they differ by at most 10⁻⁶.

Time limit: 1 second. Memory limit: 64 MB.

## Input

Three lines with the vertices of the triangle. The coordinates are at
most 100 in absolute value, and the sides are at least 10 long.

## Output

The three inner points, then the three outer points, one per line.

## Checking

The repository uses `judging: checker`: any valid six new points are accepted, rather than comparing against reference coordinates. It parses exactly twelve finite floating-point tokens, ignoring line breaks. The first three points must be strictly inside the input triangle; the last three must be outside. Every new point is checked against all three closed side segments, with minimum distance at least 0.1−10⁻⁶. All 36 pairs among the nine points must be at least 1−10⁻⁶ apart. Among all 84 triples, at least nine must have largest side minus smallest side at most 10⁻⁶. Missing/extra tokens, NaN and infinity fail; the reference-output argument is unused. The statement requests one point per line, and every implementation follows that format. The displayed answer is one valid construction, not a unique required output.

## Examples

### Example 1

Input:

```
0 0
12 0
6 10.392304845413
```

Output:

```
3.0000000000 1.7320508076
9.0000000000 1.7320508076
6.0000000000 6.9282032303
15.0000000000 8.6602540378
-3.0000000000 8.6602540378
6.0000000000 -6.9282032303
```

Any valid answer is accepted. The displayed example is our own side-12 triangle. Test 12 retains the former published input and a valid replacement answer. The original statement deliberately supplies an invalid answer for its sample: those points form only three regular triangles.

## Solution

Put the centre g of the triangle at the origin and let a, b and c be the
vectors to the vertices A, B and C; they have equal length, lie 120°
apart, and a + b + c = 0. Take the inner points at t·a, t·b, t·c and the
outer points at −s·a, −s·b, −s·c. Each set is a regular triangle on its
own, which together with the given one makes three.

The other six come from triples like A, the inner point t·b, and the
outer point −s·c. Turning the plane by 60° in the right direction sends
a to −c and b to −a, so it sends the side from t·b to A, which is
a − t·b, to −c + t·a. That vector equals −s·c − t·b exactly when
s = 1 + t (use a + b = −c), so with this choice the triple is regular.
Every vertex pairs with both of its neighbours this way, which gives six
triangles and nine in all.

The solution takes t = 1/2 and s = 3/2. With sides of at least 10 every
distance stays comfortably above the limits: the inner triangle has side
at least 5, an inner point is a quarter of the circumradius (at least
1.44) from the nearest side, and an outer point is a whole circumradius
beyond the nearest side. `O(1)`.

Pitfalls:

- the vertices may come in either order, clockwise or not; the
  construction does not care;
- the outer points of a large triangle land well outside the box of the
  input, which the statement allows;
- the answer is checked rather than compared, by a checker that counts
  the regular triangles and tests every distance.

## Optimized solutions

All eight files use the same two homotheties about the centroid, with scales 1/2 and −3/2. No alternative geometric algorithm or lookup table is needed: three vertices and six output points give O(1) arithmetic and coordinate storage. The distinct alternatives reduce I/O and temporary objects rather than the number of constructed points.

Python `1659_geometry_optimized.py` unpacks six floats from binary standard input, retains a three-pair tuple, binds stdout.write once and writes six f-strings directly. The teaching Python builds a float list, then a point list and six formatted strings before joining them. Rust `1659_geometry_optimized.rs` reads one vertex per nonempty line through locked BufRead, keeps a fixed three-pair array and writes directly through locked stdout. The teaching Rust reads all text, collects a `Vec<f64>`, and accumulates output with format! in a String. Go `1659_geometry_optimized.go` uses ScanWords/strconv.ParseFloat, a fixed point array and initial 512-byte scanner/output arrays; AppendFloat builds one output byte slice before one Write. The teaching Go uses fmt.Fscan/Fprintf through buffered streams. These are real implementation differences while preserving the teaching sources and comments.

The following paired Accepted measurements are preserved. Rust and Go alternatives use less reported memory but have larger raw reported times; their names do not establish an intrinsic speedup. One timer tick and measurements from different runs cannot prove a controlled acceleration.

Python submission 11318089 took 0.062 s and used 364 KB. The simple version took 0.093 s and used 476 KB.

Rust submission 11318101 took 0.015 s and used 240 KB. The simple version took 0.001 s and used 272 KB.

Go submission 11318105 took 0.031 s and used 940 KB. The simple version took 0.015 s and used 1116 KB.

**Timus submissions for the simple versions**

G++ 13.2 x64 №11321944 · Java 1.8 №11321945 · Rust 1.75 x64 №11321946 · Go 1.14 x64 №11322066 · Python 3.12 x64 №11322068.

## Language notes

All versions use double-precision coordinates and ten digits after the decimal point. C++ uses scanf/printf; Java reads all text, parses six doubles and formats with Locale.US, so the decimal separator stays a dot. The Rust alternative expects each vertex pair on its own line as specified. All computations use the centroid, not the coordinate origin; vertex order and translation therefore do not change validity. Input coordinates are bounded, output coordinates are not restricted to the input square. With fixed-size coordinate tokens, table complexity O(1) refers to geometry; reading I characters and writing B characters costs O(I+B), and read-all variants retain that input.

Current coverage follows the shared [rating criteria](../../RATING_CRITERIA.md). C++ and Java teaching files suffice; no duplicate optimized files are needed. Teaching Go also qualifies: its 1116 KB requires both metrics; the single exact-version rival #11027673 at 0.015 s / 1092 KB gives limits 0.031 s / 1255.80 KB. The Go alternative is below 1024 KB and passes time only. Python teaching #11322068 at 0.093 s / 476 KB misses the 0.078 s sparse time limit, so Python coverage comes from #11318089 at 0.062 s / 364 KB; the simple source remains for correctness and clarity. The seven exact-version Python rivals select third #10632237 at 0.062 s / 580 KB. Rust has one eligible older Rust 1.45 rival after same-language fallback, not an exact-version sparse reference: both Rust files pass ordinary rank comparison. Its raw 0.001 s Accepted is retained in the table but floored to 0.015 s for comparison. All existing Accepted IDs, compiler versions and measurement pairs are unchanged.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|---|
| [1659_geometry.cpp](1659_geometry.cpp) | G++ 13.2 x64 | geometry | O(1) | AC | 0.015 s | 136 KB | 11321944 |
| [1659_geometry.go](1659_geometry.go) | Go 1.14 x64 | geometry | O(1) | AC | 0.015 s | 1116 KB | 11322066 |
| [1659_geometry.java](1659_geometry.java) | Java 1.8 | geometry | O(1) | AC | 0.078 s | 1056 KB | 11321945 |
| [1659_geometry.py](1659_geometry.py) | Python 3.12 x64 | geometry | O(1) | AC | 0.093 s | 476 KB | 11322068 |
| [1659_geometry.rs](1659_geometry.rs) | Rust 1.75 x64 | geometry | O(1) | AC | 0.001 s | 272 KB | 11321946 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|---|
| [1659_geometry_optimized.py](1659_geometry_optimized.py) | Python 3.12 x64 | geometry | O(1) | AC | 0.062 s | 364 KB | 11318089 |
| [1659_geometry_optimized.rs](1659_geometry_optimized.rs) | Rust 1.75 x64 | geometry | O(1) | AC | 0.015 s | 240 KB | 11318101 |
| [1659_geometry_optimized.go](1659_geometry_optimized.go) | Go 1.14 x64 | geometry | O(1) | AC | 0.031 s | 940 KB | 11318105 |
