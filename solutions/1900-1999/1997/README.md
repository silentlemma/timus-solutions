# 1997. Pairing visits around a forbidden duration interval

[Timus 1997](https://acm.timus.ru/problem.aspx?space=1&num=1997) · difficulty 549 · matching

Original problem by Denis Dublennykh, prepared by Oleg Dolgorukov.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

A door log records every arrival and departure of visitors. The room is
empty before and after the log. Every visitor must have stayed for at
most `b` time units or for at least `a`; durations strictly between
these limits are forbidden. Determine whether the events can describe
only such visitors. If they can, give any complete assignment of
departures to arrivals.

Bounds: `2≤n≤1000` events, `1≤b,a≤10^9`, `b+1<a`. Event times are
distinct and increasing, between 1 and `10^9`. Direction 0 is arrival
and direction 1 is departure. Time limit 1 second, memory 64 MB.

## Input

The first line contains `a b`; the next contains `n`. Each of the
following `n` lines gives a time and direction.

## Output

Print `Liar` if no complete assignment exists. Otherwise print `No
reason` and one pair of arrival and departure times per visitor. Any
valid pairing and any order of pairs are accepted.

## Checking

A checker validates a positive explanation directly: every arrival and departure must be used exactly once and every duration must be positive and allowed. For `Liar`, it independently searches for a perfect matching using bitset adjacency and ordinary augmenting paths. The expected-output file is not a feasibility oracle, so an incorrect stored or generated `Liar` is rejected too. Any valid assignment and any order of pairs are accepted. Run `python tests/checker.py --self-test` for exhaustive small pairing cases, duration boundaries, malformed answers and deliberately incorrect expected files.

## Examples

```
6 3
4
1 0
2 0
5 1
10 1
```

```
No reason
1 10
2 5
```

```
6 3
4
1 0
2 0
6 1
10 1
```

```
Liar
```

In the first example the visits `(1,10)` and `(2,5)` last 9 and 3 units,
satisfying the long and short limits. In the second example the
departure at 6 cannot use either arrival: durations 5 and 4 are both
forbidden. The later departure cannot repair that event.

## Solution

Create a bipartite graph with one left vertex for each arrival and one
right vertex for each departure. Join arrival `e` to departure `x`
exactly when `x>e` and either `x−e≤b` or `x−e≥a`. Equality at either
threshold is allowed. Each edge describes one possible visit.

A valid explanation is exactly a perfect matching. An explanation uses
each arrival and departure once, hence supplies such a matching.
Conversely, the edges of a perfect matching give positive-duration
visits using all events once, with every duration allowed. Thus finding
a perfect matching solves both the decision and construction tasks.
Unequal arrival and departure counts immediately fail.

### Layered augmenting paths

Use Hopcroft–Karp. Store the partner of every vertex, initially
unmatched. A breadth-first search starts at all unmatched left vertices,
traverses possible unmatched edges to right vertices and then the
current matching back to left vertices. Record left-vertex distances and
the shortest distance to a free right endpoint.

Depth-first searches follow only consecutive BFS layers and finish only
at free right vertices at that shortest distance. On a successful
return, replace partners along the alternating path; one previously
unmatched arrival becomes matched. An edge cursor per left vertex
prevents rescanning failed choices within a phase. A failed vertex is
removed from the current layers. Repeat BFS phases until no augmenting
path exists.

Augmenting preserves the matching property and increases cardinality by
one. If a larger matching existed after termination, the symmetric
difference with the current matching would contain an alternating path
with free endpoints, contradicting the failed BFS. Therefore the result
is maximum. It gives an explanation exactly when its size equals the
number of arrivals. Output the matched event times; no special order is
needed.

Each phase costs `O(E+V)`: BFS scans the graph and DFS cursors scan each
edge at most once. A phase exhausts shortest augmenting paths, so their
length increases. After `O(sqrt V)` phases the remaining paths are long;
their vertex-disjointness bounds the remaining possible increases by
`O(sqrt V)`. This yields the standard `O((E+V) sqrt V)` matching bound, in
addition to building the graph.

### Why a local pairing rule is insufficient

For `a=10,b=2`, arrivals at 1 and 10 and departures at 11 and 14 have
the explanation `(10,11),(1,14)`. Pairing the earliest departure with
the oldest eligible arrival instead leaves duration 4 for the other
visitor. Matching keeps the ability to revise earlier choices.

### Complexity

There are at most 500 vertices per side and 250000 edges. Building all
edges takes `O(n²)` time. Matching takes `O((E+V) sqrt V)`, hence total
worst-case time `O(n² sqrt n)` and memory `O(n²)` for the five explicit-graph Hopcroft–Karp bases. A
recursive search advances one left layer per call, so depth is at most
500. All differences fit signed 32 bits; Rust uses 64-bit times as well.

The input gives `a` before `b`. Direction 0 is arrival. Accept duration
exactly `b` or exactly `a`; reject the entire open gap and departures
before arrivals. Finding an edge for every vertex is insufficient:
several arrivals may need the same departure. Reset DFS cursors every
BFS phase and update both sides when augmenting.

The teaching C++ version builds the same duration graph and searches for one augmenting path per arrival. For each allowed departure, DFS takes it if free or tries to move its current owner to another departure. Each search visits a departure at most once. If no path exists, the arrivals processed so far cannot all be matched, so the full log is impossible. The final owners reconstruct the visits. With V arrivals and E edges, time is O(V² + VE) and space is O(V + E).

## Language notes

The five simple Hopcroft–Karp implementations store explicit adjacency lists; the additional teaching C++ file uses one ordinary augmenting-path search per arrival. C++ and Go use integer event times, Java uses int, Python integers are exact, and Rust stores times in i64. Differences are within signed 32-bit bounds. The implicit Go version also forms e+a and e+b, at most 2×10^9. Its uint16 indices and int16 partners/distances safely cover at most 500 visitors and the −1 sentinel. Rust’s optimized adjacency targets are u16 while its matching indices remain usize. Every recursive matching search visits distinct left vertices, so depth is at most 500. Python and the ordinary Rust version retain the whole input; optimized Rust reads bounded chunks, but still stores records, graph and answer. These input/output changes do not change the matching algorithm.

## Optimized solutions

Go retains Hopcroft–Karp but never allocates its potentially dense adjacency lists. Arrivals and exits are already sorted. For arrival e, allowed exit indices form two intervals: e<x≤e+b and x≥e+a. Three monotone pointers find all interval boundaries in linear time. BFS and per-vertex DFS cursors enumerate the first interval, jump over the forbidden gap, then enumerate the second. These are exactly the same edges as the explicit graph, so the usual shortest augmenting path proof is unchanged. With at most500 visitors, uint16 indices and int16 partners/distances (−1 unmatched) suffice; the BFS queue is reused and no records/answer list or fmt conversions are retained. Threshold sums are≤2×10^9, safe in int32. E implicit edges and V visitors give O((E+V) sqrt V) matching work plus O(n) preprocessing, O(V+n) memory instead of O(E+V). Unequal counts still fail and every output pair uses a positive allowed duration. Meaningful simple explicit-graph programs remain; the other languages use the qualifying sources described below.

The retained C++ and Java bases cover their fast sets without duplicate files: in the saved audit, C++ #11292418 (0.015 s, 772 KB) passes time rank 1/36, with memory waived below 1024 KB; Java #11328331 (0.109 s, 1116 KB) passes both ordinary ranks, time 2/13 and memory 1/13. Python #11292420 (0.109 s, 4532 KB) passes the exact-compiler small-cohort comparison: five rivals select the third result #11139161 (0.234 s, 4756 KB), giving limits 0.26910 s and 5469.40 KB. Rust uses the distinct optimized #11328976 (0.031 s, 396 KB): only time is compared, and it meets the tick-aware 0.046 s limit against the single exact-compiler rival #10854323 (0.031 s). The retained simple Rust #11292422 (0.015 s, 1656 KB) is correct but fails that rival’s 377.20 KB memory limit, so it does not cover the fast set. Go has the separate implicit-graph version below. All Accepted IDs and measurements are retained.

### Accepted source update

The entries below use the shared [rating criteria](../../RATING_CRITERIA.md) and exact-source Accepted evidence. Earlier performance discussions describe historical runs and snapshots, not a separate current admission rule. Meaningful simple versions and earlier distinct implementations remain available.

`1997_matching_implementation_optimized.rs`. Store bounded adjacency targets in 16 bits, converting to an index only when visiting a vertex. The graph traversal and acceptance conditions are unchanged. Read tokens through a bounded native byte buffer; short tokens stay inline and only long tokens allocate spill storage. Decimal conversion retains the signed bounds without keeping the full command input. The C entry calls the solver directly and flushes Rust output before returning; the archived ordinary-entry implementation remains available.

Accepted #11328976 (Rust 1.75 x64): **0.031 s / 396 KB**. Archived comparison: `1997_matching.rs` (Rust 1.75 x64) — 0.015 s / 1656 KB (#11292422).

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1997_matching.cpp](1997_matching.cpp) | G++ 13.2 x64 | matching | O(n^2 sqrt n) | AC | 0.015 s | 772 KB | 11292418 |
| [1997_matching.go](1997_matching.go) | Go 1.14 x64 | matching | O(n^2 sqrt n) | AC | 0.015 s | 4116 KB | 11292419 |
| [1997_matching.java](1997_matching.java) | Java 1.8 | matching | O(n^2 sqrt n) | AC | 0.109 s | 1116 KB | 11328331 |
| [1997_matching.py](1997_matching.py) | Python 3.12 x64 | matching | O(n^2 sqrt n) | AC | 0.109 s | 4532 KB | 11292420 |
| [1997_matching.rs](1997_matching.rs) | Rust 1.75 x64 | matching | O(n^2 sqrt n) | AC | 0.015 s | 1656 KB | 11292422 |
| [1997_dfs_matching.cpp](1997_dfs_matching.cpp) | G++ 13.2 x64 | dfs, matching | O(V² + VE) | AC | 0.015 s | 764 KB | 11315933 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1997_matching_optimized.go](1997_matching_optimized.go) | Go 1.14 x64 | matching | O(n + (E+V) sqrt V) | AC | 0.015 s | 928 KB | 11315782 |
| [1997_matching_implementation_optimized.rs](1997_matching_implementation_optimized.rs) | Rust 1.75 x64 | matching, implementation | O(n^2 sqrt n) | AC | 0.031 s | 396 KB | 11328976 |
