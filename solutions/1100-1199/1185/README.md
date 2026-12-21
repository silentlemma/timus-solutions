# 1185. The shortest wall that keeps a set distance from a polygonal castle

[Timus 1185](https://acm.timus.ru/problem.aspx?space=1&num=1185) · difficulty 301 · geometry

Original problem by Sergey Volchenkov and Roman Elizarov, from the ACM ICPC Northeastern European Regional Contest 2001–2002.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

A castle is a simple polygon with `3 ≤ N ≤ 1000` integer vertices given
clockwise. Find the length of the shortest closed wall around it that
never comes closer than `L` feet to the castle, rounded to a whole number
of feet.

Time limit: 1 second. Memory limit: 64 MB.

## Input

The first line contains two integers, the vertex count N (3 ≤ N ≤ 1000) and the minimum distance L in feet (1 ≤ L ≤ 1000). Each of the next N lines contains two space-separated integer coordinates x and y in feet (−10000 ≤ x, y ≤ 10000). The vertices are distinct and listed clockwise. Sides intersect only at endpoints shared by adjacent sides.

## Output

The length in feet, accurate to 8 inches.

## Checking

The checker requires one integer within 8 inches (2/3 foot) of the unrounded hull perimeter plus 2πL. It bounds the length using scaled integer square roots and Machin’s formula for π, refining only if necessary. In the example the length is 28 + 4π ≈ 40.566 feet. Both 40 and 41 qualify. The programs report the nearest foot.

## Examples

### Example 1

Input:

```
5 2
0 0
0 6
8 6
4 3
8 0
```

Output:

```
41
```

## Solution

Every valid wall encloses the radius-L disk around each castle point. Otherwise a segment from that point to an exterior point less than L away would cross the wall too close to the castle. Boundary points follow by closure. The convex hull of these disks is the convex hull of the castle expanded by the same disk, since convex combinations preserve the disk offsets and a common offset works for every point.

Taking the convex hull of a closed wall cannot increase its length. In each direction the projection of the wall travels at least twice its width, and the convex boundary travels exactly twice that width. Integrating over directions from 0 to π gives twice the length because each unit of arc contributes the integral of the absolute cosine, which is 2. This also proves that nested convex sets have ordered perimeters. Hence the expanded hull gives a lower bound. Its boundary meets the clearance requirement and attains that bound. Its straight parts have the hull side lengths, and the arcs of radius L turn through the exterior angles, a full turn in total. The answer is the hull perimeter plus `2πL`.

The hull comes from Andrew's monotone chain: sort the points, build the
lower and the upper chains, and drop points that do not turn left,
including collinear ones. Rounding to the nearest foot leaves an error of
at most 6 inches. `O(N log N)`.

The points and hull take O(N) space, plus O(I) for readers retaining I input bytes. Reading and comparison sorting take O(I + N log N) time under the following qualifications. Python first inserts tuples into a set, which takes expected O(N) time and up to O(N²) under pathological collisions. For the optimized Java primitive sort, substitute its sorting cost S(N) for N log N.

Pitfalls:

- the castle need not be convex, so its own perimeter is too long; dents
  are bridged by hull sides, as in the example;
- vertices in the middle of a straight side must not break the hull,
  hence dropping collinear points;
- the answer is rounded, not truncated.

The answers were compared with a separately written solution on 200
random castles and on every test.

## Optimized solutions

The monotone chain still needs points in lexicographic order. Go adds 10000 to each coordinate so both fit in 15 bits, with x in the high field. Java packs signed x above y with its sign bit flipped, so signed long comparison also orders y correctly on ties. Sorting compact keys avoids point objects. Java 8 primitive sorting typically takes O(N log N) time, with O(N²) as a conservative bound.

Compared with the basic versions in the tables, the recorded runs show these differences. A single timing tick does not establish a repeatable speedup.

- **Go** — same time, less memory.
- **Java** — less time, less memory.
- **Rust** — less time, less memory.

## Language notes

Basic Rust reads a complete string, sorts stably and builds separate chains. Optimized Rust reads native 4096-byte blocks, uses sort_unstable and appends both chains to one preallocated hull vector. Optimized Go also reads 4096-byte blocks. Keep cross products integral and round only after adding 2πL to the perimeter.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1185_geometry.cpp](1185_geometry.cpp) | G++ 13.2 x64 | geometry | O(N log N) | AC | 0.015 s | 236 KB | 11283368 |
| [1185_geometry.go](1185_geometry.go) | Go 1.14 x64 | geometry | O(N log N) | AC | 0.031 s | 1204 KB | 11283369 |
| [1185_geometry.java](1185_geometry.java) | Java 1.8 | geometry | O(N log N) | AC | 0.140 s | 3144 KB | 11283377 |
| [1185_geometry.py](1185_geometry.py) | Python 3.12 x64 | geometry | O(N log N) expected, O(N²) worst | AC | 0.078 s | 752 KB | 11283372 |
| [1185_geometry.rs](1185_geometry.rs) | Rust 1.75 x64 | geometry | O(N log N) | AC | 0.031 s | 264 KB | 11283379 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1185_geometry_optimized.go](1185_geometry_optimized.go) | Go 1.14 x64 | geometry | O(N log N) | AC | 0.031 s | 804 KB | 11344007 |
| [1185_geometry_optimized.java](1185_geometry_optimized.java) | Java 1.8 | geometry | O(N+S(N)) | AC | 0.109 s | 556 KB | 11325011 |
| [1185_geometry_implementation_parsing_optimized.rs](1185_geometry_implementation_parsing_optimized.rs) | Rust 1.75 x64 | geometry, implementation, parsing | O(N log N) | AC | 0.015 s | 124 KB | 11329170 |
