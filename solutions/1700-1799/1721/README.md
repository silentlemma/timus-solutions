# 1721. Two Sides of the Same Coin

[Timus 1721](https://acm.timus.ru/problem.aspx?space=1&num=1721) · difficulty 581 · matching

Original problem by Pavel Atnashev, from the NEERC 2009 Eastern Subregional Contest.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

Time limit: 1.0 second. Memory limit: 64 MB.

Every problem is prepared by two people: one writes the statement, the
other prepares the tests, and their ranks differ by exactly 2. Each
person writes statements, prepares tests or can do both, and takes part
in at most one problem. Find the largest number of problems and who
prepares each.

## Input

n (2 ≤ n ≤ 1000), then n lines: a name of up to 20 Latin letters, the
specialization `statements`, `testdata` or `anything`, and the rank, an
integer from 3 to 1000. All names differ.

## Output

The largest number of problems, then for each problem the name of the
statement writer and the name of the test preparer. Any best plan is
accepted.

## Checking

The manifest uses a custom checker. It compares the first integer with the expected optimum, then requires exactly that many ordered writer/tester pairs. Names must exist, each person may appear only once, roles must be compatible, and ranks must differ by exactly 2. Pair order and the chosen optimum plan may vary; whitespace is tokenized. Extra tokens fail. The checker trusts the expected count: it does not independently solve the matching problem or validate the reference plan. Independent brute-force and residual-flow oracles check the optimum separately.

## Examples

### Example 1

Input:

```
7
Alba anything 4
Brin statements 6
Cato testdata 6
Dara statements 8
Elio testdata 10
Fara anything 3
Galo anything 5
```

Output:

```
3
Alba Cato
Dara Elio
Fara Galo
```

## Solution

Connect compatible people of ranks exactly 2 apart. A feasible plan is precisely a matching. The parity of floor(rank/2) flips on every edge, giving a bipartition. Alternating paths increase the matching by one; if no free right vertex is reachable from any free left vertex, the matching is maximum. For each matched edge choose an allowed writer/tester orientation.

The stored matching implementations use BFS levels and augmenting paths, but BFS explores beyond the first free-right layer and DFS may finish at any free right vertex. We therefore give the conservative bound O(n²+nE), not the textbook Hopcroft–Karp O(E√n) bound. There are at most n/2 augmentations and at most that many successful BFS phases. A failed DFS vertex is disabled for the rest of a phase; successful DFS calls lie on a successful augmentation. Across the run, each vertex is thus scanned O(n) times, yielding O(nE+n²). Python instead retains a next-edge cursor per phase and an explicit path stack; total cursor scans are O(nE), and path rewrites are O(n²). Graph construction is at most O(n²); E≤250000. These are upper bounds, not claims of tight running time or measured speed.

Adjacency lists require O(n+E) auxiliary storage, plus names, input and output. Recursive C++/Go/Java/Rust search may use O(n) stack; Python matching uses explicit stacks. Compact name payload is at most 20n letters; Python and Rust retain their full input. The Python rank index avoids scanning unrelated ranks but compatible groups can still produce all 250000 edges.

Our example attains floor(7/2)=3 pairs: Alba/Cato, Dara/Elio and Fara/Galo; Brin is unused. Reject equal ranks, gaps other than 2 and equal single-purpose specializations. Universal people can serve either role but only once.

## Optimized solutions

People with the same rank and specialization have the same eligible partners. The flow network replaces each such group with one vertex and limits its total flow to the group size. Here V and E are the numbers of vertices and edges in the grouped network. Dinic's algorithm finds the maximum flow. A unit of flow between two groups becomes one problem: take one unused name from each group and assign their roles. This replaces all edges between individual people in two compatible groups with a single flow edge.

Go submission 11317338 used 1512 KB compared with 4440 KB for the simple version.

Python submission 11317340 used 1668 KB compared with 2840 KB for the simple version.

Rust submission 11317341 used 584 KB compared with 1780 KB for the simple version.

**Timus submissions for the simple versions**

G++ 13.2 x64 №11321920 · Go 1.14 x64 №11322071 · Java 1.8 №11321740 · Python 3.12 x64 №11321913 · Rust 1.75 x64 №11322072.

Let g≤n be occupied (rank, specialization) groups, V=g+2 and E_g the grouped network edges including terminal edges (reverse residual edges only double storage). Each left group has at most six compatible neighboring groups, so E_g=O(g). Use generic Dinic O(V²E_g), with grouping costs shown in the tables: where table E means E_g, not individual-person edges. Integer capacities and total flow F≤floor(n/2) also bound flow and reconstruction by O(F(V+E_g)+n), before grouping costs: every successful send increases total flow by at least one, current-edge cursors skip failed edges once per phase, and there are at most F successful phases. This bounds actual work even when g is large. Reconstruction outputs exactly F pairs; terminal capacities guarantee enough unused names and every grouped edge represents a complete compatible bipartite block. No name is reused.

Grouping costs O(n+R) in Go with its fixed (R+1)×3 index, R=1000; Python dictionaries give expected O(n), while Rust BTreeMap costs O(n log(g+1)). The Rust table explicitly includes its ordered-map preprocessing; Python hashing has expected preprocessing cost. Space is O(n+g+E_g), plus physical input and output; Go also has the fixed rank index, Python/Rust retain input, and Python raises its recursion limit to the network size plus a margin. Grouping reduces dense individual edges, but distinct rank/role combinations can leave g close to n; it is not a promise of universally constant network size.

Paired Accepted times are Go 0.046→0.031 s, Python 0.171→0.109 s and Rust 0.015→0.015 s. Memory savings are respectively 2928, 1172 and 1196 KB using the paired submissions above. One displayed tick alone does not establish a timing improvement; Rust ties in time. The different algorithms preserve all teaching files.

## Language notes

C++/Go/Java/Rust matching explicitly scan cross-side pairs and use recursive augmentation. Python matching indexes right vertices by rank and uses iterative augmentation with per-phase cursors. Python flow uses recursive Dinic with an adjusted recursion limit; its parser targets CPython 3.12. Go uses a fixed rank/role index; Rust uses ordered maps and borrowed names. Java uses Java 8 library features only. Existing C++ and Java teaching files already qualify, so identical optimized copies are unnecessary.

Under the shared [rating criteria](../../RATING_CRITERIA.md), C++ 916 KB compares time alone, rank 1/33. Java compares both metrics, rank 3/12 each. CPython has five exact-version rivals and uses the third, #11174637 (0.265 s /34440 KB): limits 0.30475 s and 39606 KB, both Python versions pass both metrics. Rust has no current rival and falls back to one Rust 1.45 rival: ordinary ranks apply after fallback, matching ranks 1/2 time and 2/2 memory; flow 584 KB compares time alone, rank 1/2. Both pass. Go has no eligible rival even after compiler fallback: its numerical rating is unknown. Its exact Accepted grouped-flow source has an individually revalidated qualitative approval against the exact Accepted C++ reference in the private ledger. Preserve the existing Go star for unknown ranking; it is not a measured failure. Rust has no star and is not an open target in this snapshot.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|---|
| [1721_matching.cpp](1721_matching.cpp) | G++ 13.2 x64 | matching | O(n² + nE) | AC | 0.015 s | 916 KB | 11321920 |
| [1721_matching.go](1721_matching.go) | Go 1.14 x64 | matching | O(n² + nE) | AC | 0.046 s | 4440 KB | 11322071 |
| [1721_matching.java](1721_matching.java) | Java 1.8 | matching | O(n² + nE) | AC | 0.156 s | 6104 KB | 11321740 |
| [1721_matching.py](1721_matching.py) | Python 3.12 x64 | matching | O(n² + nE) | AC | 0.171 s | 2840 KB | 11321913 |
| [1721_matching.rs](1721_matching.rs) | Rust 1.75 x64 | matching | O(n² + nE) | AC | 0.015 s | 1780 KB | 11322072 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|---|
| [1721_flow.go](1721_flow.go) \* | Go 1.14 x64 | flow | O(V^2 E + n) | AC | 0.031 s | 1512 KB | 11317338 |
| [1721_flow.py](1721_flow.py) | Python 3.12 x64 | flow | O(V^2 E + n) | AC | 0.109 s | 1668 KB | 11317340 |
| [1721_flow.rs](1721_flow.rs) | Rust 1.75 x64 | flow | O(V^2 E + n log(g+1)) | AC | 0.015 s | 584 KB | 11317341 |

\* Accepted; Go has no eligible ranking rival, so its numerical target is unknown. Its individual qualitative approval is recorded separately; retain the existing Go marker.
