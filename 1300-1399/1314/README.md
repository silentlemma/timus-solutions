# 1314. Chase in Subway

[Timus 1314](https://acm.timus.ru/problem.aspx?space=1&num=1314) · difficulty 561 · bfs

Original problem: idea by Leonid Volkov, prepared by Alexander Somov, Leonid Volkov and Igor Goldberg, from the Eighth Ural Team Student Programming Championship, Yekaterinburg, March 11–16, 2004.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

A metro has 1 to 50 lines of 2 to 50 stations each; a station is a
number from 1 through 32 767, and a station that appears on several lines (or
several times on one line) is a single place where they meet. A
fugitive enters at the first of M ≥ 1 stations recorded by a beacon and
travels to a chosen target along a shortest route, counting only the
stops travelled. The beacon records every station on the way, in order.
Print, in increasing order, every station that can be the target.

Time limit: 0.5 seconds. Memory limit: 64 MB.

## Input

An integer N, 1 ≤ N ≤ 50; N lines, each with K, 2 ≤ K ≤ 50,
and K integer station IDs from 1 through 32767. Finally M ≥ 1 and
the M integer station IDs recorded in order.

## Output

The possible targets, one per line.

## Checking

Token comparison (`judging: tokens` in `tests/tests.json`): exactly
the possible station IDs in increasing order; surrounding whitespace
is insignificant. Print one station per line. The defensive tests
also accept empty output when an inconsistent record admits no target.

## Examples

### Example 1

Input:

```
2
4 4 9 15 22
3 9 30 40
2 4 9
```

Output:

```
9
15
22
30
40
```

## Solution

Join neighbouring stations of every line by an edge. Let s be the first
recorded station and e the last one, and let d be the distance in
stops. The fugitive follows a shortest route from s to the target t,
and the record is its beginning, so:

- the record must be a walk along edges and itself a shortest route,
  d(s, e) = M − 1;
- t can be the target exactly when a shortest route from s to t passes
  through e, which is d(s, t) = d(s, e) + d(e, t).

Let S=32768 be the station-ID domain, V the distinct stations,
E the input line-edge occurrences (parallel occurrences are retained),
M the record length and C the adjacency entries inspected while
validating consecutive recorded stations. V ≤ 2500 and E ≤ 2450.
Each BFS and continuation scan costs `O(V+E)`, but direct-index
versions also initialize/scan S slots and read/store the record.
Simple C++, Go, Java, Rust and native-entry Rust take
`O(S+V+E+M+C)` time; Python uses hash-set membership and sorts targets,
giving expected `O(V log V+E+M)` time. C is at most `O(M*Δ)` for maximum
stored degree Δ. For a genuine shortest prefix every station is
distinct, so the total inspected degrees are at most 2E; inconsistent
defensive inputs need the more general C term.

Sorted-compression C++ takes `O((V+E+M) log(V+E)+C)` including station
sorting and binary-search lookups. Compact Java/Rust and bitset Go
take `O(S+V+E+M+C)` as a conservative domain-aware bound. Reading I
bytes and writing Z bytes adds `O(I+Z)` to these arithmetic bounds.

Let B be bounded I/O storage. Simple C++/Go use `O(S+V+E+M+B)`
auxiliary space; Java additionally retains its StringBuilder answer Z.
Simple Rust adds full input I. Python retains read/split input, a
dictionary of neighbor sets, record and formatted output:
`O(I+V+E+M+Z+B)`. Compressed C++ uses `O(V+E+B)` and streams the record;
compact Rust uses `O(I+S+V+E+B)`, while Java reserves up to 50N vertex
and 98N directed-edge slots: `O(S+50N+Z+B)`. Optimized Go's fixed arrays
reserve 2500 station and 2450 edge slots plus an S/64-word bitset and
prefix counts: `O(S/64+2500+2450+B)`, independent of actual small V.
Native-entry Rust uses direct-ID head/distances, linked edge arrays,
the record and a 4096-byte input buffer: `O(S+E+M+B)` for ordinary
bounded-width tokens; longer tokens add their spill length.

The statement promises a consistent record. If it is not one (an
unknown station, two stations that are not neighbours, or a detour),
no target fits and nothing is printed.

Pitfalls:

- e itself is a target, since the trip may end right there (test 01);
- with a single recorded station every station reachable from it fits
  (tests 02 and 07);
- a record of two stations that are not neighbours fits nothing
  (test 04);
- a station further along the line does not fit when a shortcut reaches
  it sooner (test 05).

An independent shortest-path oracle includes the exact record as a
prefix constraint in its state graph, then checks which constrained
routes are globally shortest. Exhaustive simple-path enumeration on
400 seeded small networks cross-checks it, and the actual Python
main is executed on those networks. All stored/generated answers,
including maximum networks and the 2451-station record, are checked
independently; inconsistent-record tests are defensive extensions.

## Optimized solutions

Compress station numbers in sorted order and store the neighbor lists in one flat array. A
single BFS from the first recorded station gives the distance layers. Once the recorded
prefix is verified, mark the last station and propagate the marks along edges to the next
layer in BFS order. Exactly those marked stations admit a shortest continuation. Compression
takes O((V + E) log(V + E)) time and all arrays use O(V + E) space. Submission 11316949 took 0.015 s and used 224 KB. The simple version took 0.015 s and used 1256 KB.

Go assigns compact station indices with a bitset and stores the adjacency array and BFS queue in fixed arrays. A high bit in each distance marks stations that can continue the recorded shortest path. Go 1.14 x64, submission 11322926. Time 0.015 → 0.015 s, memory 1844 → 376 KB.

Rust maps station IDs to compact indices and stores adjacent stations in one contiguous array. Submission 11317248 took 0.062 s and used 320 KB, versus 0.046 s and 1532 KB for the base.

Java stores compact station indices and adjacency links in short arrays. Submission 11317252 took 0.109 s and used 636 KB, versus 0.093 s and 2864 KB for the base.

### Accepted source update

The entries below use the shared [rating criteria](../../RATING_CRITERIA.md) and exact-source Accepted evidence. Earlier performance discussions describe historical runs and snapshots, not a separate current admission rule. Meaningful simple versions and earlier distinct implementations remain available.

`1314_bfs_implementation_optimized.rs`. Represent adjacency with linked arrays, 16-bit vertex identifiers and signed next/head indices instead of thousands of separate vectors. The breadth-first distances are unchanged. Read tokens through a bounded native byte buffer; short tokens stay inline and only long tokens allocate spill storage. Decimal conversion retains the signed bounds without keeping the full command input. The C entry calls the solver directly and flushes Rust output before returning; the archived ordinary-entry implementation remains available.

Accepted #11328977 (Rust 1.75 x64): **0.015 s / 556 KB**. Archived comparison: `1314_bfs.rs` (Rust 1.75 x64) — 0.046 s / 1532 KB (#11322322).

## Language notes

- Simple C++/Go/Java/Rust and native-entry Rust index arrays by raw
  station IDs. Python uses a dictionary. Sorted-compression C++ uses
  binary-search indices; compact Java/Rust use an S-entry ID map, and
  optimized Go uses a bitset with rank/popcount indices.

**Timus submissions for the simple versions**

G++ 13.2 x64 №11322317 · Go 1.14 x64 №11322318 · Python 3.12 x64 №11321737 · Java 1.8 №11322321 · Rust 1.75 x64 №11322322.

Only the native-entry Rust token-buffer size was extracted into
`INLINE_TOKEN_BYTES`; its value and algorithm are unchanged. Accepted
#11328977 describes the previous exact bytes. The constant-only
revision awaits its own Accepted in the next large batch.

## Solutions

The earlier qualitative approval of `1314_bfs_optimized.go` has been individually revalidated against `1314_bfs_optimized.cpp` under the current documented constraints and checking rule. Both Accepted source hashes are unchanged, and the current repository suites passed for the candidate and reference. The renewed statement binding is recorded in the private review ledger. This is qualitative evidence for that source, not a numerical rank or approval of every distinct implementation.

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|---|
| [1314_bfs.cpp](1314_bfs.cpp) | G++ 13.2 x64 | bfs | O(S + V + E + M + C) | AC | 0.015 s | 1256 KB | 11322317 |
| [1314_bfs.go](1314_bfs.go) | Go 1.14 x64 | bfs | O(S + V + E + M + C) | AC | 0.015 s | 1844 KB | 11322318 |
| [1314_bfs.java](1314_bfs.java) | Java 1.8 | bfs | O(S + V + E + M + C) | AC | 0.093 s | 2864 KB | 11322321 |
| [1314_bfs.py](1314_bfs.py) | Python 3.12 x64 | bfs | O(V log V + E + M) | AC | 0.078 s | 1884 KB | 11321737 |
| [1314_bfs.rs](1314_bfs.rs) | Rust 1.75 x64 | bfs | O(S + V + E + M + C) | AC | 0.046 s | 1532 KB | 11322322 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|---|
| [1314_bfs_optimized.cpp](1314_bfs_optimized.cpp) | G++ 13.2 x64 | bfs | O((V + E + M) log(V + E) + C) | AC | 0.015 s | 224 KB | 11316949 |
| [1314_bfs_optimized.go](1314_bfs_optimized.go) \* | Go 1.14 x64 | bfs | O(S + V + E + M + C) | AC | 0.015 s | 376 KB | 11322926 |
| [1314_bfs_optimized.rs](1314_bfs_optimized.rs) | Rust 1.75 x64 | bfs | O(S + V + E + M + C) | AC | 0.062 s | 320 KB | 11317248 |
| [1314_bfs_optimized.java](1314_bfs_optimized.java) | Java 1.8 | bfs | O(S + V + E + M + C) | AC | 0.109 s | 636 KB | 11317252 |
| [1314_bfs_implementation_optimized.rs](1314_bfs_implementation_optimized.rs) | Rust 1.75 x64 | bfs, implementation | O(S + V + E + M + C) | AC | 0.015 s | 568 KB | 11331133 |

\* The complete cached Go table has no eligible rivals: its numerical ranking is unknown, not a measured failure. The earlier model-assisted review is bound to the previous statement and requires renewal after these constraint/checking clarifications; it is not automatically reused.
