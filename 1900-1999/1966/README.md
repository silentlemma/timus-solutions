# 1966. Connectivity Along Intersecting Segments

[Timus 1966](https://acm.timus.ru/problem.aspx?space=1&num=1966) · difficulty 682 · dsu, geometry

Original problem from the Open Ural FU Personal Contest 2013.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

**Current source verification.** The current solution tables below now use source-verified Accepted receipts for the revised files. Earlier review notes mentioning pending submissions or historical table pairs describe the checkpoint before resubmission; those pending-Accepted statements are superseded by this verification. Time and memory in each current row come from its single listed submission. Separate simple versions are retained for clarity and are not optimization targets.

## Task

There are n marked points and m closed straight segments joining pairs
of them. Movement is allowed in both directions along every segment.
Segments can be switched at any common point, even one without a mark.
A marked point lying inside a segment can also be visited. Determine
whether all marked points are reachable from the marked starting point.
The starting index is unnecessary: this holds exactly when all marks
belong to one connected geometric network. Limits: 1 second, 64 MB.

## Input

n,m with 1≤m<n≤200. Then n distinct integer coordinate pairs x,y, each
coordinate of absolute value at most 30,000. The next m lines give two
distinct indices between 1 and n, the endpoints of a segment. Repeated
segments and reversed endpoint pairs are allowed.

## Output

`YES` if all marked points are connected by allowed movement; otherwise `NO`.

## Checking

Outputs are compared token by token.

## Examples

```
4 2
0 0
1 0
1 1
0 1
1 3
4 2
```

```
YES
```

```
4 3
0 0
1 0
1 1
0 1
1 2
2 1
3 4
```

```
NO
```

```
3 2
0 0
1 0
1 1
1 3
3 2
```

```
YES
```

## Solution

In the first example the two diagonals intersect at the center of the
square. Switching there connects all four endpoints, giving YES, although
the endpoint-only graph has two components. In the second, the first
segment is listed again in reverse; it does not connect the lower side
to the separate upper side, so the answer is NO. In the third, the two
segments form a chain through a shared endpoint and reach all three marks.

Maintain a disjoint-set union structure on the n marked points. First
unite the two endpoints of every segment. For every pair of intersecting
closed segments, unite one endpoint of the first with one endpoint of
the second. Finally, for every marked point and every segment containing
it, unite that point with one endpoint of the segment. Return YES exactly
when every marked point has the same representative.

Each union is sound: its points can be joined along one segment, through
a common point of two segments, or from an interior mark to an endpoint.
Conversely, any allowed route follows a sequence of segments, changing
only at intersections. All endpoints of each segment are already united,
every possible change between segments is united, and every mark lying
on a segment is attached. Thus every physical connection is represented.
A mark outside all segments remains isolated, as required. This proves
the equivalence between the DSU test and geometric reachability.

Use exact integer predicates. For points a,b,c define the oriented area
cross(a,b,c)=(b_x−a_x)(c_y−a_y)−(b_y−a_y)(c_x−a_x).
A point is on a closed segment exactly when this value is zero and
both coordinates lie in the inclusive endpoint ranges.

Two closed segments intersect exactly when their x and y bounding
intervals overlap and the endpoints of each segment lie on opposite
sides of the other's supporting line, allowing zero. The bounding-box
test handles disjoint collinear segments; the non-strict sign tests also
handle shared endpoints, T-junctions and collinear overlap.

`O((nm+m²)·α(n))` time and `O(n+m)` space, using path compression and
union by size. There are nm point/segment tests and m(m−1)/2 segment
pairs. α is the inverse Ackermann function from disjoint-set operations.

An endpoint-only graph misses crossings and interior marks. The condition
m=n−1 does not guarantee connectivity, especially with duplicate segments.
All geometric contacts are inclusive. Collinearity alone does not imply
that segments overlap. Use signed 64-bit coordinates before multiplying:
a cross product may exceed signed 32-bit range. Do not multiply two raw
cross products even in 64 bits: magnitudes 3.6·10⁹ can produce 1.296·10¹⁹,
above signed 64-bit range. Compare their signs directly. No epsilon is needed.

## Language notes

The five simple DSU implementations use union by component size and iterative path halving. C++, Go, Java and Rust evaluate orientation in signed 64-bit integers and compare signs without multiplying cross products. Python uses exact integers; its simple version also compares signs, while optimized Python safely multiplies orientation values using unbounded integers. The 64-bit product warning above does not forbid this exact Python calculation.

The two optimized DSU files use union by size without path compression. A root traversal only reads parent links; it is not an inverse-Ackermann operation. The Go and Rust BFS files use no DSU: they check that every non-endpoint mark lies on a segment, then traverse the implicit segment-intersection graph with a reached prefix as the queue. Their geometric work is O(nm + m²), with O(n + m) state represented by arrays bounded by 200.

The listed bounds count geometric and data-structure work. Add O(L) to read L input bytes. Whole-input Python and Rust DSU programs additionally retain O(L) input storage; for ordinary bounded-width numbers and spacing, L = O(n + m). All simple versions and substantive comments remain.

## Optimized solutions

The optimized Python and Rust DSU variants join endpoints first, attach each remaining singleton mark to one containing segment, sort tracks by left x, and then scan candidate pairs. They stop a pair scan once the next left edge exceeds the current right edge; y bounds and existing components also prune work. Python removes repeated unoriented endpoint pairs, while Rust retains them. Both use union by size with read-only root walks: every increase in depth at least doubles the component size, giving O(log n) root time. There are O(nm) point tests, O(m log m) sorting work, and at most O(m² + n + m) root calls. A conservative worst-case bound is O(nm + m log m + (m² + n + m) log n), with O(n + m) geometric state; this is distinct from the simple compressed-DSU bound. Bounding-box pruning improves some inputs without promising a better worst case.

Python sorts the segments by their left x-coordinate and skips pairs with disjoint bounding boxes before testing intersections. Submission 11317361 used 836 KB compared with 816 KB for the simple version.

Rust sorts the segments by their left x-coordinate and skips pairs with disjoint bounding boxes before testing intersections. Submission 11317367 took 0.015 s and used 224 KB, versus 0.015 s and 220 KB for the simple version. The equal displayed times and the 224 KB versus 220 KB pair describe a historical tradeoff, not a numerical policy failure. Rust has no rival submissions even after the compiler fallback, so its numeric rating is unknown.

**Timus submissions for the simple versions**

G++ 13.2 x64 №11321790 · Java 1.8 №11321976 · Python 3.12 x64 №11321971 · Go 1.14 x64 №11322323 · Rust 1.75 x64 №11322324.

Go explores connected segments with breadth-first search and checks segment crossings using integer cross products. Go 1.14 x64, submission 11323106. Time 0.015 → 0.031 s, memory 1096 → 292 KB.

Rust explores connected segments with breadth-first search and checks intersections with integer cross products. Rust 1.75 x64, submission 11323254. Time 0.015 → 0.015 s, memory 220 → 52 KB.

Historical BFS measurements #11323106 (Go: 0.031 s / 292 KB) and #11323254 (Rust: 0.015 s / 52 KB) describe the source bytes before the explicit-plus parser fix. Both current BFS files now accept an optional + as well as - and need fresh exact-source Accepted evidence. Regression case_064 covers signed counts, coordinates and endpoints. The previous qualitative Rust approval was bound to the old BFS source and is held until the changed candidate obtains its own Accepted; the C++ reference and task statement are unchanged.

The retained simple Go file also now converts ordinary text tokens with strconv.Atoi so a count such as 0009 is decimal, instead of using fmt.Fscan's inferred integer base. Only its input conversion changes; the readable DSU remains. Its former #11322323 pair (0.015 s / 1096 KB) is historical until the revised file obtains its own Accepted. Regression case_065 covers nine collinear marks joined by one segment.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|---|
| [1966_dsu_geometry.cpp](1966_dsu_geometry.cpp) | G++ 13.2 x64 | dsu, geometry | O((n*m+m*m)*alpha(n)) | AC | 0.015 s | 396 KB | 11321790 |
| [1966_dsu_geometry.go](1966_dsu_geometry.go) | Go 1.14 x64 | dsu, geometry | O((n*m+m*m)*alpha(n)) | AC | 0.015 s | 1092 KB | 11333464 |
| [1966_dsu_geometry.java](1966_dsu_geometry.java) | Java 1.8 | dsu, geometry | O((n*m+m*m)*alpha(n)) | AC | 0.125 s | 2180 KB | 11321976 |
| [1966_dsu_geometry.py](1966_dsu_geometry.py) | Python 3.12 x64 | dsu, geometry | O((n*m+m*m)*alpha(n)) | AC | 0.14 s | 816 KB | 11321971 |
| [1966_dsu_geometry.rs](1966_dsu_geometry.rs) | Rust 1.75 x64 | dsu, geometry | O((n*m+m*m)*alpha(n)) | AC | 0.015 s | 220 KB | 11322324 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|---|
| [1966_dsu_geometry_optimized.py](1966_dsu_geometry_optimized.py) | Python 3.12 x64 | dsu, geometry | O(n*m + m*log(m) + (m*m+n+m)*log(n)) | AC | 0.078 s | 836 KB | 11317361 |
| [1966_dsu_geometry_optimized.rs](1966_dsu_geometry_optimized.rs) \* | Rust 1.75 x64 | dsu, geometry | O(n*m + m*log(m) + (m*m+n+m)*log(n)) | AC | 0.015 s | 224 KB | 11317367 |
| [1966_bfs_geometry.go](1966_bfs_geometry.go) | Go 1.14 x64 | bfs, geometry | O(M(N + M)) | AC | 0.031 s | 280 KB | 11333467 |
| [1966_bfs_geometry.rs](1966_bfs_geometry.rs) \* | Rust 1.75 x64 | bfs, geometry | O(M(N + M)) | AC | 0.015 s | 60 KB | 11333968 |

\* Rust has an unknown numeric rating, not a measured failure. The two existing stars are retained. The previous source-bound qualitative approval of Rust BFS cannot apply to its changed parser until a fresh exact-source Accepted and binding review; it did not separately approve the optimized DSU file.
