# 1742. Team building

[Timus 1742](https://acm.timus.ru/problem.aspx?space=1&num=1742) · difficulty 312 · graphs

Original problem by Artyom Ripatti, from the Ufa SATU Contest at the Petrozavodsk summer training camp, August 2009.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

Each of n programmers names the colleague they consider the strongest,
possibly themselves. Groups are formed one at a time: pick any
programmer not yet in a group, then keep adding the named colleague of
the last one added while that colleague is still free. Find the fewest
and the most groups this can give.

Time limit: 1.0 second. Memory limit: 64 MB.

## Input

n (1 ≤ n ≤ 10⁵), then the number named by each programmer.

## Output

The fewest and the most groups.

## Checking

Compare exactly two integer tokens, minimum first and maximum second. Whitespace is ignored; numeric spelling and token count must match. No tolerance or witness checker is used.

## Examples

### Example 1

Input:

```
6
3
3
3
5
4
6
```

Output:

```
4 5
```

## Solution

The names form a graph where every programmer has one arrow out: trees
that lead into cycles. A group is a walk along the arrows.

- Fewest: a programmer that nobody names can only be in a group that
  starts with them, and so can a cycle that nobody outside points into;
  starting from those, every walk runs on until it meets a group, so
  each of them gives exactly one group and nothing else is needed.
- Most: once a walk enters a cycle, it goes all the way round, so each
  cycle is one group at best. Taking the cycles first and then everyone
  else from the cycles outwards, each other programmer can form a group
  alone.

So the answers are (programmers nobody names) + (cycles nobody points
into) and (programmers off the cycles) + (cycles). Following the arrows
from each new programmer while marking the walk finds every cycle once.
`O(n)`.

In our example, 1 and 2 point to the self-loop at 3; 4 and 5 form a separate cycle, and 6 names themselves. The two indegree-zero vertices and two bare cycles give a minimum of 4. There are two off-cycle vertices and three cycles, giving a maximum of 5.

Pitfalls:

- a programmer who names themselves is a cycle of one;
- a cycle with a tree hanging on it needs no group of its own for the
  minimum;
- the walks must be followed with a loop, not recursion, since a chain
  can be 10⁵ long.

The current stored and generated fixtures are checked against an independent indegree-peeling oracle; small graphs are also checked by enumerating all valid choices of group starts. Every retained source passes the full fixture suite.

## Optimized solutions

Formatting-only accepted revisions: `1742_graphs.cpp` #11327489, `1742_graphs.py` #11327491, `1742_graphs.rs` #11327493. Each table row uses that exact file revision and its own paired time/memory; no performance improvement is attributed to formatting.

`1742_graphs_optimized.cpp`. Keep the linear functional-graph traversal and saturated indegree counts 0/1/2. A byte state marks fresh, walking and finished vertices; follow a completed walk again to clear it without a path array. The C++ revision reads integers from a fixed 4096-byte fread buffer instead of formatted per-number input. O(n) time and O(n) graph storage; no new graph algorithm or duplicate source is introduced.

Exact-source G++ 13.2 x64 Accepted #11326976: 0.015 s / 532 KB. Saved 2026-11-20 compiler comparison: time 1/53, memory 1/53; top-ten targets pass in both metrics, so no asterisk. Below 1024 KB, strict admission uses time only. Previous optimized run #11310429: 0.062 s / 576 KB. These are independent paired runs; the new recorded memory is lower. The retained teaching C++ source's own current Accepted #11327489 is 0.093 s / 2324 KB; its algorithm is unchanged.

The compact versions store incoming counts only up to two. Zero identifies a start, and a cycle is isolated exactly when every member has count one. A byte per vertex records whether it is unseen, on the current walk, or finished. After counting any cycle found, follow the same arrows again to mark the walk as finished. Each vertex is visited only a constant number of times, and no separate array of vertices on the walk is needed.

Rust optimized / retained teaching base: Accepted #11310368 0.031 s / 2088 KB; Accepted #11327493 0.031 s / 5168 KB.

All simple versions use O(n) auxiliary space for successors, indegrees, visit states and the current walk. Python's path.index and cycle slice scan disjoint completed walks/cycles, so the total remains O(n), not O(n²). Whole-input Python and simple Rust also retain I physical input bytes and parsed values, giving O(I+n) peak storage. Compact C++/Go/Rust remove the path array: a 32-bit successor and two one-byte arrays use about 6(n+1) payload bytes, besides buffers and allocator/runtime overhead. IDs up to 100000 fit uint32; saturating indegree at two preserves exactly the distinctions zero, one and multiple. An isolated cycle has indegree one at every member because each member already has its predecessor on that cycle. Compact Rust drops its input string before traversal, but parsing still contributes to the peak. No version uses recursion.

## Language notes

The simple Go source uses fmt.Fscan and native-int arrays plus a path. Its compact source uses bufio.Scanner with ScanWords, an explicit 4096-byte buffer/maximum, strconv.Atoi, uint32 successors, byte indegrees/states and a second walk instead of a path. Legal decimal tokens need at most six digits. It builds both answers in a fixed 24-byte output array with strconv.AppendInt and writes once; two answers at most 100000 need at most 14 bytes including separator/newline. This changes parsing and storage, not the graph formula or O(n) time. Simple Java uses DataInputStream over BufferedInputStream and int arrays; Python uses whole-input split and lists, while C++ uses scanf in the base and fread in the compact version.

Apply the shared [criteria](../../RATING_CRITERIA.md): top 10 OR top 15% in required metrics, time alone below 1024 KB, and the sparse reference instead of ranks for 1–10 exact-compiler rivals. Foreign times below 0.015 s are excluded; use the greater relative or one-tick allowance. In the cached cohorts C++ has 52 rivals: base time 35/53 and memory 17/53 fail, compact 532 KB passes time alone at 1/53. Java has 26 rivals: its base passes time 7/27 and memory 2/27. Python has 12 current-family rivals, including 11 exact CPython rivals: its base passes time 3/13 and memory 4/13. Those Java/Python bases cover their languages without duplicate files or asterisks. Go and Rust have no current-compiler rivals, but each has one older same-family rival after fallback: every retained version passes the applicable metrics at 1/2. These are numerical comparisons, not peerless qualitative approvals. All eight source files and their own Accepted ID/time/memory pairs remain unchanged.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1742_graphs.cpp](1742_graphs.cpp) | G++ 13.2 x64 | graphs | O(n) | AC | 0.093 s | 2324 KB | 11327489 |
| [1742_graphs.go](1742_graphs.go) | Go 1.14 x64 | graphs | O(n) | AC | 0.078 s | 8728 KB | 11289503 |
| [1742_graphs.java](1742_graphs.java) | Java 1.8 | graphs | O(n) | AC | 0.140 s | 2020 KB | 11289505 |
| [1742_graphs.py](1742_graphs.py) | Python 3.12 x64 | graphs | O(n) | AC | 0.156 s | 13532 KB | 11327491 |
| [1742_graphs.rs](1742_graphs.rs) | Rust 1.75 x64 | graphs | O(n) | AC | 0.031 s | 5168 KB | 11327493 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1742_graphs_optimized.cpp](1742_graphs_optimized.cpp) | G++ 13.2 x64 | graphs | O(n) | AC | 0.015 s | 532 KB | 11326976 |
| [1742_graphs_optimized.go](1742_graphs_optimized.go) | Go 1.14 x64 | graphs | O(n) | AC | 0.046 s | 2084 KB | 11310371 |
| [1742_graphs_optimized.rs](1742_graphs_optimized.rs) | Rust 1.75 x64 | graphs | O(n) | AC | 0.031 s | 2088 KB | 11310368 |
