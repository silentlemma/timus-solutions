# 1320. Graph Decomposition

[Timus 1320](https://acm.timus.ru/problem.aspx?space=1&num=1320) · difficulty 283 · dsu

Original problem: idea by Alexander Petrov, prepared by Alexander Petrov and Leonid Volkov, from the Eighth Ural Team Student Programming Championship, Yekaterinburg, March 11–16, 2004.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

A simple graph has an even number of edges, from 2 to 1050, on vertices
numbered from 1 to 1000. Decide whether its edges can be split into
pairs of adjacent edges, that is, edges with a common vertex.

Time limit: 0.5 seconds. Memory limit: 64 MB.

## Input

The edges, each as a pair of vertex numbers, until the end of input.
There are no loops and no repeated edges.

## Output

1 if such a split exists, otherwise 0.

## Checking

Exact answer tokens. Each new source has its own full target-runtime checks, independent mathematical comparisons and source-bound Accepted; retained simple versions keep their own metrics.

## Examples

### Example 1

Input:

```
10 12
12 14
14 16
16 18
18 20
20 10
```

Output:

```
1
```

### Example 2

Input:

```
10 12
12 14
14 10
16 18
18 20
20 16
```

Output:

```
0
```

## Solution

Two adjacent edges always lie in the same connected component, so every
component needs an even number of edges. That is also enough: a
connected graph with an even number of edges can always be split. Take
a depth-first search tree and handle the vertices from the deepest up.
At a vertex v, pair the still free edges at v other than the one to its
parent; if one is left over, pair it with the edge to the parent,
otherwise the parent edge stays free for the parent. Every vertex but
the root leaves no free edges below it, and at the root the free edges
are paired among themselves, which works because the total is even.

So the answer only needs the number of edges in each component. A
disjoint set union over the vertices keeps it at each root: joining two
components adds their counts, and every edge adds one.
Finally, check that every root has an even count. Here V is the vertex
range and M is the number of edges. Roots are linked without rank or
size balancing, so path halving gives a safe total bound of
`O(V + M log V)`, including initialization and the final root scan.

Pitfalls:

- An even total need not mean even components: two separate triangles give 0 (tests 02 and 06), as does a triangle and a separate edge (test 10);
- the number of edges is not given, the input simply ends;
- two triangles sharing a vertex form one component of six edges and
  can be split (test 07).

Independent spanning-forest construction produces actual adjacent-edge
pairs for every even component, or a closed odd-component obstruction.
It agrees with exhaustive pairing search on 31 nonempty even subgraphs
of K4 and 456 seeded small simple graphs (487 total). The actual Python
base main and optimized decomposable function are checked on all 487;
the optimized raw entry/write/exit path is tested in pinned runtimes.

## Optimized solutions

`1320_dsu_optimized.py`. Keep the disjoint-set parity algorithm: every connected component must have an even edge count. A negative root packs -(2*size+parity); path halving and union by size retain amortized O((V+E)*alpha(V)) work. Track the number of odd components as edges merge roots or toggle a component parity. The current source reads/splits the bounded complete input and passes its integer iterator to decomposable: storage is O(V+I), not streaming O(V). It needs no pypyjit configuration and is measured on CPython. The top-level raw write and os._exit(0) follow the function return; do not assume the parent array remains live until exit.

Exact-source CPython #11327483 records `0.078 s / 808 KB`; the saved
2026-11-20 snapshot gives time 6/42, memory 13/42. Only time is required
below 1024 KB, so it meets top ten and the top-15% cutoff 7. No separate
first-place target or Python star applies. Earlier PyPy #11309751
`0.156 s / 436 KB` is a distinct historical pair, not this exact source's
current measurement. Teaching sources remain unchanged.

- `1320_dsu_optimized.py`: 0.078 s / 808 KB; retained teaching base `1320_dsu.py`: 0.093 s / 656 KB.

`1320_dsu_optimized.go`. Stream edges into DSU with path halving. Fixed arrays of 1001 uint16 parents and component-edge parity replace retained endpoints and integer edge counts. XOR parities on merge and toggle for every edge, including loops and repeated edges. V=1000 fits uint16. No union-by-rank is added: O(EV+V) is a conservative bound, with O(V) storage. Use bounded 256-byte input and 64-byte output buffers with Go 1.14 syscall.Read/Write, retrying EINTR and partial writes and handling zero-byte EOF. This removes fmt/bufio/os.File initialization overhead. Linux tests and Windows cross-builds establish functional/build checks; the paired memory figures below come from our own exact Windows judge Accepted. Preserve the readable teaching source.

Compared with `1320_dsu.go`: time 0.015 s → 0.015 s; memory 1112 KB → 336 KB.

`1320_dsu_optimized.rs`. Keep path-halving DSU and the parity of edge counts per connected component. Stream edges, use uint16 parents and one parity byte per vertex, XOR on merge and toggle every edge including loops. No rank balancing is introduced; O(EV+V) is a conservative time bound with O(V) storage, V=1000. The readable endpoint-list version is retained.

Compared with `1320_dsu.rs`: time 0.015 s → 0.015 s; memory 264 KB → 68 KB.

Keep the original clear DSU sources. Pairing edges is possible exactly when each connected component has even edge count. Java stores positive parent links and root parity 0/-1 in one zero-initialized short array. An internal edge toggles parity; a merge takes both parities XOR one. Path shortening preserves components; labels 1..1000 fit short. A 512 byte buffer on standard input safely refills even inside a four-digit label, accepts arbitrary valid whitespace and EOF, and writes bytes directly. Python independently packs size and edge parity into a negative root value -(2*size+parity), uses size-based merging and maintains the number of odd components. Compare each exact source with its current same-language base. Java: O((V+M)log V)amortized/O(V)storage; Python: O((V+M)alpha(V))amortized, O(V+M)including input tokens.

Historical measurements of previous revisions: PyPy also suppresses JIT compilation to reduce its code-cache memory; this can increase runtime.

- `1320_dsu_optimized.java`: 0.093 s / 408 KB; base `1320_dsu.java`: 0.109 s / 420 KB; relative change: time -14.7%, memory -2.9%.

## Language notes

Current [shared criteria](../../RATING_CRITERIA.md) apply to every
language: top ten or top 15% in all required metrics, replaced for
1–10 exact-version rivals by the selected-reference comparison with
15% or one timer tick. Below 1024 KB compare time only. There is no
separate first-place target, submission-ID cutoff or 1000-row memory
cap. Missing rivals do not establish a numerical rank.

The 1/4 November 2026 profile below is historical: C++ top-ten/top-15%,
other-family first place, ID≥10770000 outside C++ and a 1000-row C++
memory cap. Those rules are superseded. Historical measurements
remain provenance, not current admission evidence.

Historical 1/4 November profile: Use the saved current-compiler profile, exclude our own author and sub-0.015 s legacy rows; non-C++ also requires submission ID ≥10770000. C++ memory comparisons use the first 1000 qualifying rows. Treat measured times below 0.015 s as 0.015 s. The ID cutoff is a fixed comparison rule, not a precise calendar filter.

Historical 1/4 November profile: - C++: preferred teaching base `1320_dsu.cpp`; covering source `1320_dsu.cpp`; time/memory places 1/2, other-author entries 100/100.

- Go: the complete saved table has zero eligible rivals across compiler
  versions, so neither time nor memory has a numerical first place.
  `1320_dsu_optimized.go` has exact Accepted #11325655 `0.015 s / 336 KB`.
  The separate model-assisted algorithm approval used manual adjudication
  of batch exceptions, not an independent individual proof. Source,
  C++ reference and bound Task/Input/Output/Checking hash are unchanged
  here, so that qualitative approval remains applicable. Numerical
  status stays unknown; the readable base is retained.

Historical 1/4 November profile: - Java: preferred teaching base `1320_dsu.java`; covering source `1320_dsu_optimized.java`; time/memory places 1/1, other-author entries 5/5.

Historical measurements of previous revisions: - Python/PyPy: preferred teaching base `1320_dsu.py`; covering source `1320_dsu_optimized.py`; time/memory places 34/1, other-author entries 34/34.

- Historical Rust profile: base `1320_dsu.rs`, no rivals (0/0).
  The old 1/1 display was a placeholder, not a verified ranking. The
  current saved audit has three rivals through same-language compiler
  fallback and reports a numerical pass without a first-place requirement.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1320_dsu.cpp](1320_dsu.cpp) | G++ 13.2 x64 | dsu | O(V + M log V) | AC | 0.015 s | 184 KB | 11284943 |
| [1320_dsu.go](1320_dsu.go) | Go 1.14 x64 | dsu | O(V + M log V) | AC | 0.015 s | 1112 KB | 11284944 |
| [1320_dsu.java](1320_dsu.java) | Java 1.8 | dsu | O(V + M log V) | AC | 0.109 s | 420 KB | 11284946 |
| [1320_dsu.py](1320_dsu.py) | Python 3.12 x64 | dsu | O(V + M log V) | AC | 0.093 s | 656 KB | 11284945 |
| [1320_dsu.rs](1320_dsu.rs) | Rust 1.75 x64 | dsu | O(V + M log V) | AC | 0.015 s | 264 KB | 11284947 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1320_dsu_optimized.java](1320_dsu_optimized.java) | Java 1.8 | dsu | O((V+M) log V) amortized; O(V) storage | AC | 0.093 s | 408 KB | 11310097 |
| [1320_dsu_optimized.py](1320_dsu_optimized.py) | Python 3.12 x64 | dsu | O((V+E) alpha(V)) amortized; O(V+I) storage | AC | 0.078 s | 808 KB | 11327483 |
| [1320_dsu_optimized.go](1320_dsu_optimized.go) \* | Go 1.14 x64 | dsu | O(EV+V) time; O(V) space | AC | 0.015 s | 336 KB | 11325655 |
| [1320_dsu_optimized.rs](1320_dsu_optimized.rs) | Rust 1.75 x64 | dsu | O(EV+V) time; O(V) space | AC | 0.015 s | 68 KB | 11325501 |

\* Go is numerically unknown because there are no eligible rivals, not a measured failure. The separate still-bound qualitative approval is described above, without inventing a rank.
