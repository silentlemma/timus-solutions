# 1405. Goat in the Garden 5

[Timus 1405](https://acm.timus.ru/problem.aspx?space=1&num=1405) · difficulty 709 · geometry

Original problem by Vladimir Yakovlev, from the Twelfth Team Programming Championship for Schoolchildren of the Sverdlovsk Region, October 15, 2005.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

**Current source verification.** The current solution tables below now use source-verified Accepted receipts for the revised files. Earlier review notes mentioning pending submissions or historical table pairs describe the checkpoint before resubmission; those pending-Accepted statements are superseded by this verification. Time and memory in each current row come from its single listed submission. Separate simple versions are retained for clarity and are not optimization targets.

## Task

A garden has 2 ≤ N ≤ 1000 trees, given to the centimetre. Two goats are
tied to two different trees. A goat must not reach any other tree, the
two goats must not reach each other, and a rope is at least 1 and at
most 50 metres long. Print the largest total area the goats can reach,
to 1 cm². A valid tying is promised to exist.

Time limit: 1 second. Memory limit: 64 MB.

## Input

N (2≤N≤1000), then N pairs of coordinates in metres, given to centimetre precision, with |x|≤100 and |y|≤100. A feasible tying is guaranteed. Garden boundaries impose no additional constraint on a permitted tying.

## Output

The largest area in m² with four digits after the point.

## Checking

The repository uses float:0.0001: one finite numeric token is compared with the reference using |actual−expected|≤0.0001·max(1,|expected|). This mixed absolute/relative test tolerance is not the statement’s absolute accuracy of 1 cm² = 0.0001 m². Solutions print four decimal places; regression evidence separately checks selected closed-form cases to absolute rounding accuracy.

## Examples

### Example 1

Input:

```
8
1 1
-2 0
5 3
-2 3
8 3.10
-2 -1
-2 2
8 4.10
```

Output:

```
36.8060
```

## Solution

At tree i the rope may not reach the nearest other tree, so with the
50-metre cap it is at most topᵢ = min(50, distance to the nearest other
tree). For goats at trees i and j at distance d the ropes a and b need

1 ≤ a ≤ topᵢ, 1 ≤ b ≤ topⱼ, a + b ≤ d,

and the area is π(a² + b²). That is a convex function on a polygon, so
it is largest at a corner: a box corner, or a point where the line
a + b = d meets a side of the box. Try those seven points, keep the ones
inside the region, and take the best over all pairs of trees. `O(N²)`.
The Python solution goes through the trees by their top and stops a row
as soon as top² of both trees together cannot beat the best.

Pitfalls:

- the limits of 1 and 50 metres are easy to miss: two trees 141 m apart
  give 5000π, not the square of the distance (test 02);
- a tree with a neighbour closer than 1 m cannot take a goat (tests 03
  and 06);
- the touching cases are allowed: a rope of exactly 1 m, or two ropes
  that add up to exactly the distance (test 05 and generated test 4);
- C++ has no M_PI on the judge, so π is acos(-1).

The corner search was compared with a fine grid over the region on 3 000
random cases, and the forum's examples give the expected answers.

## Optimized solutions

Compute each tree's rope limit from squared distances, then sort the limits in descending order. Skip pairs whose two limits cannot beat the best area. If both full ropes fit, use them. Otherwise check the two endpoints on the line where the ropes touch.

**Timus submissions for the optimized versions**

Go sorts the trees by horizontal coordinate and uses that distance to stop each nearest-neighbor scan early.

`1405_geometry_optimized.cpp` (G++ 13.2 x64) №11317478 · `1405_geometry_optimized.go` (Go 1.14 x64) №11322346 · `1405_geometry_optimized.java` (Java 1.8) №11317519 · `1405_geometry_optimized.py` (Python 3.12 x64) №11317508 · `1405_geometry_optimized.rs` (Rust 1.75 x64) №11323258.

Rust sorts trees by x to stop nearest-neighbor scans early and checks the largest radius bounds first. Rust 1.75 x64, submission 11323258. Time 0.031 → 0.015 s, memory 308 → 76 KB.

**Timus submissions for the simple versions**

G++ 13.2 x64 №11322120 · Go 1.14 x64 №11322121 · Java 1.8 №11322122 · Python 3.12 x64 №11322132 · Rust 1.75 x64 №11322133.

## Language notes

All implementations keep O(N) coordinates and radius limits, not an O(N²) distance matrix; read-all parsers additionally retain input bytes. Worst-case time remains O(N²), even with sorting and pruning. The objective a²+b² itself is convex on the feasible polygon, so a maximum is attained at a vertex; this is not a general claim that the square of any convex function is convex.

Optimized Python also sorts points by x and scans in both directions, stopping when the squared horizontal gap cannot improve the current squared nearest-distance bound. It then visits descending radius limits, prunes by their squared-sum upper bounds and tests the two endpoints when a+b=d binds. Optimized Go and Rust likewise prune nearest-neighbor scans by horizontal separation; optimized C++/Java compute all pairwise squared distances before radius-order pruning. All remain worst-case quadratic. Rust uses integer centimetres and bounded arrays; floating variants use squared distances and only needed square roots.

The shared [criteria](../../RATING_CRITERIA.md) ignore memory only strictly below 1024 KB; historical measurements remain paired observations. Cached optimized C++ passes time 1/33, Java passes both ranks 6/13 and 9/13, and both Python versions pass their two exact-rival limits 0.87975 s / 1536.40 KB. Simple versions remain for teaching even when a separate fast source is used.

Only the incorrect general convexity comment in `1405_geometry.py` is corrected to the specific convex quadratic used here; executable code and the simple algorithm are unchanged. Accepted #11322132 (0.625 s / 1236 KB) describes the preceding exact bytes. The comment-only revision awaits its own Accepted in the next large batch.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|---|
| [1405_geometry.cpp](1405_geometry.cpp) | G++ 13.2 x64 | geometry | O(N^2) | AC | 0.046 s | 224 KB | 11322120 |
| [1405_geometry.go](1405_geometry.go) | Go 1.14 x64 | geometry | O(N^2) | AC | 0.062 s | 1136 KB | 11322121 |
| [1405_geometry.java](1405_geometry.java) | Java 1.8 | geometry | O(N^2) | AC | 0.14 s | 5548 KB | 11322122 |
| [1405_geometry.py](1405_geometry.py) | Python 3.12 x64 | geometry | O(N^2) | AC | 0.625 s | 1328 KB | 11331091 |
| [1405_geometry.rs](1405_geometry.rs) | Rust 1.75 x64 | geometry | O(N^2) | AC | 0.031 s | 308 KB | 11322133 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|---|
| [1405_geometry_optimized.cpp](1405_geometry_optimized.cpp) | G++ 13.2 x64 | geometry | O(N^2) | AC | 0.015 s | 232 KB | 11317478 |
| [1405_geometry_optimized.go](1405_geometry_optimized.go) | Go 1.14 x64 | geometry | O(N^2) | AC | 0.031 s | 1016 KB | 11322346 |
| [1405_geometry_optimized.rs](1405_geometry_optimized.rs) | Rust 1.75 x64 | geometry | O(N^2) | AC | 0.015 s | 76 KB | 11323258 |
| [1405_geometry_optimized.py](1405_geometry_optimized.py) | Python 3.12 x64 | geometry | O(N^2) | AC | 0.125 s | 1064 KB | 11317508 |
| [1405_geometry_optimized.java](1405_geometry_optimized.java) | Java 1.8 | geometry | O(N^2) | AC | 0.171 s | 3204 KB | 11317519 |
