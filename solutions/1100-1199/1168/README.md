# 1168. Counting the places where a receiver hears every radio station

[Timus 1168](https://acm.timus.ru/problem.aspx?space=1&num=1168) · difficulty 721 · geometry

Original problem by Mugurel Ionut Andreica, from the Romanian Open Contest, December 2001.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

A map has M rows and N columns, 1<=M,N<=50, with unit-square
cells and integer altitudes in 0..32000 metres. There are
1<=K<=min(MN-1,1000) stations at distinct cell centres, at terrain
height, with real radii 0<=R<=100000 metres. A receiver may occupy
a free cell centre at any integer altitude at least its terrain
height. Count cell/altitude pairs whose 3D distance from every
station is at most that station's radius, including equality.

Time limit: 1 second. Memory limit: 64 MB.

## Input

Integers M, N, K, then M rows of N integer altitudes. Each of K
station lines is i j R: one-based row 1<=i<=M, column 1<=j<=N,
and radius R. Cells are distinct, square side is one metre and
station altitude is the stored terrain value. Bounds are in Task;
K<=MN-1 guarantees at least one unoccupied cell.

## Output

The number of placements.

## Checking

Compare the unique integer answer by whitespace-separated tokens
as in tests.json; the reference is 1168_geometry.cpp. Exact decimal
radius boundaries are retained. The repository example is our own
2-by-3 map: independent enumeration gives eight placements. The
corrected 2-by-1 maximum-radius case gives 100000 placements.

## Examples

### Example 1

Input:

```
2 3 2
0 1 0
2 0 1
1 1 2.5
2 3 2.5
```

Output:

```
8
```

## Acceptance update

Refreshed files: [1168_geometry.cpp](1168_geometry.cpp), [1168_geometry.go](1168_geometry.go), [1168_geometry.java](1168_geometry.java), [1168_geometry.py](1168_geometry.py), [1168_geometry.rs](1168_geometry.rs), [1168_geometry_optimized.go](1168_geometry_optimized.go), [1168_geometry_optimized.java](1168_geometry_optimized.java), [1168_geometry_optimized.py](1168_geometry_optimized.py). Their new exact-source Accepted results are listed in the solution tables. Earlier comparison measurements and rankings for these files refer to preceding source snapshots and are retained as historical evidence. The later source-bound cache is described below, separately from these historical update notes.

## Solution

Every coordinate apart from the radii is an integer, so the squared
distance from a placement to a station is an integer, and the condition
`distance² ≤ R²` only depends on `⌊R²⌋`. Parse each decimal radius
exactly and floor its exact square; adding an epsilon would admit
points outside the sphere. Only square-root estimates use floating
point outside Python, followed by integer corrections. For a radius
with D decimal digits, conversion takes O(D²) time and O(D) temporary
space; the geometric counting below is unchanged.

For a square at horizontal squared distance `d` from a station of height
`z`, the receiver at altitude `a` hears it exactly when
`(a − z)² ≤ ⌊R²⌋ − d`, that is, when `a` lies in
`[z − s, z + s]` with `s = ⌊√(⌊R²⌋ − d)⌋`, or never if `⌊R²⌋ < d`.
Intersect these intervals over all stations, starting from the square's
own altitude at the bottom, and add the number of whole altitudes left.
`O(M·N·K)`, at most 2.5 million interval steps.

For full costs, let I be input bytes, D_i the expanded decimal
precision used to represent radius i exactly (including an exponent
if present), and D=max D_i. A conservative total bound is
O(I+sum(D_i²)+MNK): decimal conversion precedes geometric scans.
Python sorts K constraints before pruning, adding O(K log K),
already dominated by MNK on valid maps; Java/Go select the smallest
constraint in O(K). Terrain, occupancy, stations and row bands
need O(MN+K) words, not O(MNK). Exact parsing adds O(D) temporary
digits, and whole-input readers retain up to I bytes: a common
upper bound is O(MN+K+D+I). Optimized Go instead reserves terrain,
station and band arrays of 2500 entries each, plus a 4096-byte
reader and current radius token. These fixed capacities do not
shrink on small maps. No altitude-by-altitude storage is used.

Pitfalls:

- the receiver cannot go below its square, so the lower end starts at the
  square's altitude, not at 0;
- a distance exactly equal to the radius counts; exact decimal squaring
  includes equality without expanding the radius;
- squares with stations are not allowed even when every station reaches
  them.

The answers were compared on 150 small random maps with a direct count
over all altitudes using exact fractions for the radii, and on one of the
generated tests.

## Language notes

- C++, Go, Java and Rust compute the integer square root from a floating-point one
  and correct it by a step if needed; Python uses `math.isqrt`.

Shared [rating criteria](../../RATING_CRITERIA.md) distinguish
numerical admission from qualitative review. The source-bound cache
confirms simple C++/Rust, simple CPython and optimized Java; simple
Go/Java miss their metrics but remain teaching versions. Optimized
Python passes time but its 1616 KB exceeds the 1522.60 KB sparse-
reference limit, so it is marked separately; the 1296 KB CPython
base qualifies. For optimized Java at 992 KB only time matters.

Go has no eligible rivals even after compiler fallback: its
numerical status is unknown, not a measured failure. A dedicated
saved model-assisted review, with executed validation and manual
adjudication, approved the unchanged optimized Go algorithm against
the Accepted C++ reference. It is separate from numerical rank.
That record binds English statement/checking hashes; these write-up
changes require renewed binding during the final audit. The
existing Go marker is retained under the policy for unknown results.

## Optimized solutions

Skip stations whose coverage contains the smallest sphere. Reuse each station's row contribution across columns and skip the square root if both ends of the current altitude interval are already covered. Station cells are still excluded from the count.

Python submission 11318011 took 0.437 s and used 1452 KB. The simple version took 0.781 s and used 1076 KB.

Java submission 11318028 took 0.093 s and used 732 KB. The simple version took 0.125 s and used 1208 KB.

**Timus submissions for the simple versions**

G++ 13.2 x64 №11321897 · Rust 1.75 x64 №11321898 · Go 1.14 x64 №11322196 · Java 1.8 №11322197 · Python 3.12 x64 №11322198.

Go stores the terrain and station data in fixed arrays and reuses the row coverage masks. Go 1.14 x64, submission 11321943. Time 0.046 → 0.015 s, memory 1172 → 392 KB.

## Solutions

The earlier qualitative approval of `1168_geometry_optimized.go` has been individually revalidated against `1168_geometry.cpp` under the current documented constraints and checking rule. Both Accepted source hashes are unchanged, and the current repository suites passed for the candidate and reference. The renewed statement binding is recorded in the private review ledger. This is qualitative evidence for that source, not a numerical rank or approval of every distinct implementation.

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|---|
| [1168_geometry.cpp](1168_geometry.cpp) | G++ 13.2 x64 | geometry | O(I+sum(D_i²)+MNK) | AC | 0.015 s | 428 KB | 11330214 |
| [1168_geometry.go](1168_geometry.go) | Go 1.14 x64 | geometry | O(I+sum(D_i²)+MNK) | AC | 0.078 s | 1552 KB | 11330215 |
| [1168_geometry.java](1168_geometry.java) | Java 1.8 | geometry | O(I+sum(D_i²)+MNK) | AC | 0.171 s | 1472 KB | 11330216 |
| [1168_geometry.py](1168_geometry.py) | Python 3.12 x64 | geometry | O(I+sum(D_i²)+MNK) | AC | 0.765 s | 1296 KB | 11330217 |
| [1168_geometry.rs](1168_geometry.rs) | Rust 1.75 x64 | geometry | O(I+sum(D_i²)+MNK) | AC | 0.015 s | 260 KB | 11330218 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|---|
| [1168_geometry_optimized.py](1168_geometry_optimized.py) \* | Python 3.12 x64 | geometry | O(I+sum(D_i²)+MNK) | AC | 0.515 s | 1616 KB | 11330221 |
| [1168_geometry_optimized.java](1168_geometry_optimized.java) | Java 1.8 | geometry | O(I+sum(D_i²)+MNK) | AC | 0.109 s | 992 KB | 11330220 |
| [1168_geometry_optimized.go](1168_geometry_optimized.go) \* | Go 1.14 x64 | geometry | O(I+sum(D_i²)+MNK) | AC | 0.031 s | 1376 KB | 11330219 |

\* Optimized Python has a known memory miss in the cached sparse
comparison; its paired Accepted is unchanged. Optimized Go has an
unknown numerical target with a separately recorded qualitative
review, not a proven ranking failure. Its 1376 KB would require
both time and memory if a numerical reference became available.
