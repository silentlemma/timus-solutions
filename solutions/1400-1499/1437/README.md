# 1437. Gasoline Station

[Timus 1437](https://acm.timus.ru/problem.aspx?space=1&num=1437) · difficulty 493 · bfs

Original problem by Alexey Lakhtin, from the Seventh Ural State University Open Personal Contest, February 25, 2006.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

Three cans hold from 0 to 255 litres each. The pump can only fill a can
to the brim, petrol may be poured from one can into another until the
first is empty or the second is full, and nothing may be spilled. Only
after all pouring, some of the cans are emptied into the tank. How many
different positive volumes can the tank receive?

Time limit: 1 second. Memory limit: 64 MB.

## Input

Three integer capacities a, b, c, each from 0 through 255 inclusive, one per line.

## Output

The number of volumes.

## Checking

Repository tests compare the complete output text, ignoring only trailing whitespace. Preserve meaningful spaces, line breaks, case and punctuation.

## Examples

### Example 1

Input:

```
0
3
4
```

Output:

```
6
```

## Solution

Search all states (x, y, z) of the cans from all empty, with three
moves to fill a can and six moves to pour one can into another. After
any move some can is empty or full, so at most about 3·2·256² of
the 256³ states can be reached. Every reached state gives the sums of
its non-empty subsets of cans as volumes for the tank; count the
distinct positive ones. For capacities a, b, c, let P=(a+1)(b+1)(c+1),
V=a+b+c+1 and S be the number of reached states. Including flag
initialization, time is `O(P)` on average, or `O(P + S log V)` in C++
with its ordered set.

Auxiliary space of the simple search is O(P+S+V): visited flags, queued states and distinct volumes. Implementations reading the complete input also retain its I bytes. This is algorithmic storage, not the judge memory measurement.

Pitfalls:

- zero litres does not count (tests 01, 03);
- a can that is already full cannot take more, so in the example 5
  litres cannot be made (test 01);
- three equal cans are always empty or full (test 05).

## Optimized solutions

`1437_bfs_optimized.java`. Keep the same fill/pour BFS but encode each triple as one integer, mark visited states in long-bitsets, and store queue entries in a primitive int array. Let S=(a+1)(b+1)(c+1) and B=S-product(max(0,capacity-1)). Every move leaves a can empty or full, so at most B boundary states can ever be queued; the zero state is included even for zero capacities. Use a boolean array for achievable subset volumes up to C=a+b+c rather than a HashSet. This avoids cloned triples, boxed volumes and object queues. Time including initialization is O(S), auxiliary storage O(S/64+B+C) cells, with the word packing explicit; at capacities<=255 all state indices fit int. Zero volume is omitted from the answer. The compact buffered input is 256 bytes.

Compared with `1437_bfs.java`: time 0.156 s → 0.109 s; memory 20420 KB → 4 004 KB.

C++ and Go keep every original fill/pour transition but store visited states only on the boundary of the capacity box. Each move fills a can, empties its donor, or fills its receiver. Choose the first empty/full can as a canonical face and encode the two other amounts; edges and corners therefore get only one visited bit. With U=256, six U² faces need 49152 bytes of bitmap. A 24-bit amount triple fits uint32; the fixed queue has at most six U² entries (1572864 bytes). A 766-byte flag array replaces the volume set. All seven subset sums are checked, zero excluded; no petrol is discarded during search. For S reached states, time O(U²+S), space O(U²), including fixed-array initialization. All simple implementations remain available.

The five distinct optimized sources in the table below cover the fast set. The simple Java, Python and Rust versions remain teaching implementations; their historical Accepted runs do not meet the current required metrics. Simple Go also qualifies in its recorded older-compiler fallback, but is not duplicated.

### Accepted source update

The entries below use the shared [rating criteria](../../RATING_CRITERIA.md) and exact-source Accepted evidence. Earlier performance discussions describe historical runs and snapshots, not a separate current admission rule. Meaningful simple versions and earlier distinct implementations remain available.

`1437_bfs_optimized.py`. Preserve the fill/pour BFS and encode only the six boundary planes in a byte visited array. Let Q=(a+1)(b+1)+(a+1)(c+1)+(b+1)(c+1). The array has 2Q entries; canonical face selection avoids duplicate visits, so S<=2Q. Including initialization, the queue of S encoded states and V volume flags, time and auxiliary space are O(Q+S+V). The +1 terms cover zero capacities, including the all-zero input. The program flushes both output streams before os._exit(0); this changes shutdown, not the search. The simple source is retained.

Accepted #11328684 (Python 3.12 x64): **0.281 s / 2860 KB**. Archived comparison: `1437_bfs.py` (Python 3.12 x64) — 0.406 s / 17212 KB (#11286238).

`1437_bfs_optimized.rs`. Retain the archived algorithm and its integer types. Convert decimal integer tokens directly instead of calling the general string parser; negative values are accumulated with their sign so the minimum signed value remains representable. Existing input storage and algorithmic bounds are unchanged.

Accepted #11328552 (Rust 1.75 x64): **0.015 s / 3092 KB**. Archived comparison: `1437_bfs.rs` (Rust 1.75 x64) — 0.062 s / 3104 KB (#11286240).

## Language notes

The shared [criteria](../../RATING_CRITERIA.md) apply. Exclude rival times below 0.015 s, floor only our time, and ignore memory only strictly below 1024 KB. Ordinary cohorts use top ten or top 15%; exact-compiler cohorts of 1–10 rivals instead use the selected reference, 15% margin and timer-tick allowance. There is no separate first-place or 30%-improvement admission rule.

Saved comparisons select all five optimized sources. C++ passes time 1/44, ignoring memory at 332 KB. Go uses the recorded Go 1.3 fallback because no current-compiler rival exists; optimized time/memory are 1/2 and 1/2. Java optimized passes both at 2/17, whereas simple Java fails memory 14/17. CPython optimized 0.281 s / 2860 KB meets limits 0.2875 s / 11044.60 KB; simple 0.406 s / 17212 KB fails both. Rust optimized 0.015 s / 3092 KB meets limits 0.046 s / 3942.20 KB; simple 0.062 s fails time. These limits use paired measurements from each selected rival, and all table metrics retain their exact-source Accepted evidence.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1437_bfs.cpp](1437_bfs.cpp) | G++ 13.2 x64 | bfs | O(P + S log V) | AC | 0.031 s | 16164 KB | 11286236 |
| [1437_bfs.go](1437_bfs.go) | Go 1.14 x64 | bfs | O(P) | AC | 0.046 s | 10572 KB | 11286237 |
| [1437_bfs.java](1437_bfs.java) | Java 1.8 | bfs | O(P) | AC | 0.156 s | 20420 KB | 11286239 |
| [1437_bfs.py](1437_bfs.py) | Python 3.12 x64 | bfs | O(P) | AC | 0.406 s | 17212 KB | 11286238 |
| [1437_bfs.rs](1437_bfs.rs) | Rust 1.75 x64 | bfs | O(P) | AC | 0.062 s | 3104 KB | 11286240 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1437_bfs_optimized.cpp](1437_bfs_optimized.cpp) | G++ 13.2 x64 | bfs | O(U² + S) | AC | 0.015 s | 332 KB | 11315367 |
| [1437_bfs_optimized.go](1437_bfs_optimized.go) | Go 1.14 x64 | bfs | O(U² + S) | AC | 0.015 s | 1140 KB | 11315371 |
| [1437_bfs_optimized.java](1437_bfs_optimized.java) | Java 1.8 | bfs | O(S) time; O(S/64+B+C) space | AC | 0.109 s | 4004 KB | 11325435 |
| [1437_bfs_optimized.py](1437_bfs_optimized.py) | Python 3.12 x64 | bfs | O(Q+S+V) time and space | AC | 0.281 s | 2860 KB | 11328684 |
| [1437_bfs_optimized.rs](1437_bfs_optimized.rs) | Rust 1.75 x64 | bfs | O(P) | AC | 0.015 s | 3092 KB | 11328552 |
