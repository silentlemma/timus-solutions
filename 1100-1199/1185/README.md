# 1185. The shortest wall that keeps a set distance from a polygonal castle

[Timus 1185](https://acm.timus.ru/problem.aspx?space=1&num=1185) · difficulty 301 · geometry

Original problem by Sergey Volchenkov and Roman Elizarov, from the ACM ICPC Northeastern European Regional Contest 2001–2002.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

**Current source verification.** The current solution tables below now use source-verified Accepted receipts for the revised files. Earlier review notes mentioning pending submissions or historical table pairs describe the checkpoint before resubmission; those pending-Accepted statements are superseded by this verification. Time and memory in each current row come from its single listed submission. Separate simple versions are retained for clarity and are not optimization targets.

## Task

A castle is a simple polygon with `3 ≤ N ≤ 1000` integer vertices given
clockwise. Find the length of the shortest closed wall around it that
never comes closer than `L` feet to the castle, rounded to a whole number
of feet.

Time limit: 1 second. Memory limit: 64 MB.

## Input

First line: integer vertex count N and gap L, 3<=N<=1000 and
1<=L<=1000; L is measured in feet. Then N integer pairs (x,y),
-10000<=x,y<=10000,
also in feet. Vertices are distinct and listed clockwise; polygon
sides intersect only at their shared adjacent endpoints.

## Output

The length in feet, accurate to 8 inches.

## Checking

Repository tests compare the output tokens exactly; whitespace between tokens is insignificant.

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

The shortest wall is convex, so it encloses the castle's convex hull,
and is the set of points at distance exactly `L` from the
hull. Along each hull side it runs parallel at distance `L`, adding the
side length. At each hull vertex it turns along a circular arc of radius
`L` by the exterior angle there, and the exterior angles of a convex
polygon add up to a full turn. So the length is the hull perimeter plus
`2πL`.

The hull comes from Andrew's monotone chain: sort the points, build the
lower and the upper chains, and drop points that do not turn left,
including collinear ones. Rounding to the nearest foot leaves an error of
at most 6 inches. `O(N log N)`.

Point/hull data and sort workspace use O(N) live storage. Retaining
I input bytes adds O(I); the Go parser variant uses ReadAll, while
the native Rust reader has a bounded 4096-byte input buffer. Time
is O(I+N log N) for the comparison-sort versions; primitive Java
uses the S(N) cost discussed above, plus linear hull work.

Pitfalls:

- the castle need not be convex, so its own perimeter is too long; dents
  are bridged by hull sides, as in the example;
- vertices in the middle of a straight side must not break the hull,
  hence dropping collinear points;
- the answer is rounded, not truncated.

The answers were compared with a separately written solution on 200
random castles and on every test.

## Optimized solutions

`1185_geometry_optimized.java`. Keep the monotone-chain convex hull and its perimeter plus 2πL, rounded once at the end. Pack each integer point in one long: signed x occupies the high 32 bits, while flipping the sign bit of y preserves its signed order in the low half. Primitive sorting then gives the same lexicographic order. Store the hull as indices in one int array instead of coordinate objects and temporary lists. Cross products remain exact long values; only edge lengths use hypot. Storage O(N). With S(N) the primitive-sort cost, the hull scan costs O(N) beyond sorting; Java 8 typically takes O(N log N), with a conservative quadratic sort allowance rather than a strict worst-case guarantee.

Compared with `1185_geometry.java`: time 0.140 s → 0.109 s; memory 3144 KB → 556 KB.

The Go version shifts both coordinates by 10,000 and packs each point into one 32-bit integer, with x in the high bits. Sorting those integers gives lexicographic order. Scan the order in both directions and reuse one stack for the two monotone chains. The perimeter still includes the offset term 2πL.

C++, Python and Rust bases qualify in the source-bound cache,
so they cover their families without identical copies. Java base
0.140 s / 3144 KB misses its target; Java optimized at 0.109 s /
556 KB covers the family by time (5/27 in the saved snapshot).
The meaningful base remains unstarred. Go base, packed Go and
the preceding Accepted parser revision all pass their applicable
exact-version reference comparison. Distinct optimized sources
remain alongside the preserved simple versions.

### Accepted source update

The entries below use the shared [rating criteria](../../RATING_CRITERIA.md) and exact-source Accepted evidence. Earlier performance discussions describe historical runs and snapshots, not a separate current admission rule. Meaningful simple versions and earlier distinct implementations remain available.

`1185_geometry_parsing_optimized.go`. Specialize token conversion and numeric output to the types actually used, removing unused generic branches while retaining the algorithm and comments.

Accepted #11328893 (Go 1.14 x64): **0.015 s / 1072 KB**. Archived comparison: `1185_geometry.go` (Go 1.14 x64) — 0.031 s / 1204 KB (#11283369).

The current Go parser revision only names the unchanged 64-bit
ParseFloat mode required by the structural linter. Accepted
#11328893 (0.015 s / 1072 KB), the table and cached comparison
describe preceding bytes; this revision awaits fresh exact-source
Accepted. Its input, convex hull and output behavior are unchanged.

### Accepted source update

The entries below use the shared [rating criteria](../../RATING_CRITERIA.md) and exact-source Accepted evidence. Earlier performance discussions describe historical runs and snapshots, not a separate current admission rule. Meaningful simple versions and earlier distinct implementations remain available.

`1185_geometry_implementation_parsing_optimized.rs`: bounded
native input, complete output writes, binary Windows descriptors
and C entry point. NativeNumbers parses signed integer tokens
directly from bytes, skipping ASCII whitespace and refilling its
4096-byte buffer across partial reads. It does not retain complete
lines or their boundaries. Point storage/hull are O(N), without
a full input string or per-token allocations. sort_unstable sorts
points in place; the monotone-chain geometry is unchanged.

Accepted #11329170 (Rust 1.75 x64): **0.015 s / 124 KB**. Archived comparison: `1185_geometry.rs` (Rust 1.75 x64) — 0.031 s / 264 KB (#11283379).

## Language notes

Apply the shared [rating criteria](../../RATING_CRITERIA.md):
ordinary top-10/top-15%, with exact-version 1–10 rivals instead
using the reference-result rule and the greater time allowance
of 15% or one tick. Below 1024 KB only time applies; Go base 1204 KB
and parser 1072 KB require both metrics. Their one-rival limits
are 0.031 s / 1292.60 KB. Packed Go 824 KB uses time only. Python
uses its two exact CPython 3.12 rivals, Rust one Rust 1.75 rival.
The saved numerical comparison is known, not an empty-sample
first-place assumption. No first-place or separate 30% improvement
requirement applies. Raw Accepted pairs are preserved; these are
cached observations, not newly fetched standings.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1185_geometry.cpp](1185_geometry.cpp) | G++ 13.2 x64 | geometry | O(N log N) | AC | 0.015 s | 236 KB | 11283368 |
| [1185_geometry.go](1185_geometry.go) | Go 1.14 x64 | geometry | O(N log N) | AC | 0.031 s | 1204 KB | 11283369 |
| [1185_geometry.java](1185_geometry.java) | Java 1.8 | geometry | O(N log N) | AC | 0.140 s | 3144 KB | 11283377 |
| [1185_geometry.py](1185_geometry.py) | Python 3.12 x64 | geometry | O(N log N) | AC | 0.078 s | 752 KB | 11283372 |
| [1185_geometry.rs](1185_geometry.rs) | Rust 1.75 x64 | geometry | O(N log N) | AC | 0.031 s | 264 KB | 11283379 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1185_geometry_optimized.go](1185_geometry_optimized.go) | Go 1.14 x64 | geometry | O(N log N) | AC | 0.031 s | 824 KB | 11310857 |
| [1185_geometry_optimized.java](1185_geometry_optimized.java) | Java 1.8 | geometry | O(N+S(N)) | AC | 0.109 s | 556 KB | 11325011 |
| [1185_geometry_parsing_optimized.go](1185_geometry_parsing_optimized.go) | Go 1.14 x64 | geometry, parsing | O(N log N) | AC | 0.031 s | 1072 KB | 11331020 |
| [1185_geometry_implementation_parsing_optimized.rs](1185_geometry_implementation_parsing_optimized.rs) | Rust 1.75 x64 | geometry, implementation, parsing | O(N log N) | AC | 0.015 s | 124 KB | 11329170 |
