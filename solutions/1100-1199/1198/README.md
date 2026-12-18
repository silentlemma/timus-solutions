# 1198. Which senators can pass a law on their own

[Timus 1198](https://acm.timus.ru/problem.aspx?space=1&num=1198) · difficulty 489 · graphs

Original problem by Nikita Rybak.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

Each of `N ≤ 2000` senators keeps compromising files on some of the
others. A senator who wants a law calls everyone they hold files on and
asks them to support it and to make the same calls in turn. A law passes
when every senator supports it. Find all senators who can get a law
passed this way on their own.

Time limit: 1.5 seconds. Memory limit: 96 MB.

## Input

The first line contains N, 1 ≤ N ≤ 2000. Senators are numbered 1 through N. Line i among the next N lines lists the senators on whom senator i holds files and ends with 0.

## Output

The numbers of those senators in increasing order on one line, followed
by `0`; just `0` when there are none.

## Checking

The repository tests compare the output tokens exactly, ignoring whitespace and line separators. They check increasing senator numbers and the final 0 through the expected token sequence; the token checker alone does not require a single physical line.

## Examples

### Example 1

Input:

```
6
4 0
5 0
0
6 2 0
3 0
1 0
```

Output:

```
1 4 6 0
```

## Solution

Draw an edge from each senator to everyone they hold files on; the
answer is the set of vertices from which every vertex is reachable.

Search the graph from every vertex not reached yet, each search marking
only unmarked vertices. Nothing marked earlier can reach the root of a
later search, since a search would have marked it, so the root of the
last search lies in a strongly connected component that no other
component reaches. If that root does not reach everyone, nobody does,
because anyone who reaches everyone reaches the root and therefore lies
in its component. If it does, the answer is exactly the vertices that
reach the root, found by one more search along reversed edges.

For M input file records, the C++/Go/Rust CSR traversals take O(N + M) time. Java takes O(N² + M) in the worst case because every new search allocates and zeroes an N-element queue, even if that search visits only one isolated vertex. Python takes O(N² + M) with its byte-wide integer sets. Reading I input bytes additionally costs O(I). There are at most N² distinct ordered pairs, but repeated records do not imply a bound M ≤ N².

CSR bases store forward/reverse edges, offsets, counts, visited flags and a queue in O(N + M) words; simple Rust also retains O(I) input bytes. The Java queue initialization is quadratic in total allocation/time, not the peak live queue size. Python retains input lines plus byte rows and forward/reverse arbitrary-length integers, requiring O(I + N²) bytes up to object overhead. The separate `1198_bfs.cpp` Boolean matrix needs O(N²) space. Packed traversal state needs O(N⌈N/64⌉ + N) words; Rust allocates for actual N, whereas C++/Go reserve both 2000×32-word matrices even on smaller inputs. Those two matrices alone total 1024000 bytes, plus fixed I/O buffers and linear queue/visited state.

Pitfalls:

- the input can be close to 20 MB, so slow reading costs more than the
  graph work;
- adjacency lists of `4·10⁶` entries must be stored compactly, as 32-bit
  numbers in flat arrays, to stay well under the memory limit;
- a senator may appear in their own list or twice in one list;
- when nobody qualifies, the output is a single `0`.

The answers were compared with a separately written solution, based on
the transitive closure with bit sets, on 300 small random graphs and on
every test.

`1198_bfs.cpp`: The teaching C++ version stores one Boolean adjacency matrix. In a forward search it reads a row, and in a reverse search it reads a column of the same matrix. A repeated edge simply sets the same entry again. The last search root is checked in the forward graph, then a reverse search finds all vertices that reach it. In each pass every vertex is queued at most once and its search scans N entries. Time O(N² + M), space O(N²).

## Optimized solutions

C++, Go and Rust pack each forward/reverse adjacency row into 64-bit words. Repeated edges and self-loops are handled by setting the same bit. A search intersects a row with the unvisited mask and clears new bits before queueing, so every vertex is queued once. Keep the standard last-search-root candidate, verify it reaches all vertices, then search the reverse graph from it. If a universal source exists the last root must reach everyone; after verification another vertex is universal exactly when it reaches that root. Thus the final reverse search gives precisely the answer. The three traversals inspect O(N⌈N/64⌉) words in total besides input O(M). At N=2000, both matrices occupy 1024000 bytes rather than millions of separate edges; 16-bit queue IDs suffice. All ordinary CSR files remain; Java/Python reuse admitted bases.

The saved source-bound audit qualifies the reused Java/Python bases for both time and memory. They cover the fast set without duplicate source files, so their obsolete stars are removed. Apply the shared [rating criteria](../../RATING_CRITERIA.md), not a separate first-place or 30%-gain rule. Every listed run uses at least 1024 KB, so both metrics count. Matrix C++ and all packed versions also pass; CSR C++/Rust miss the numerical target and remain unstarred teaching sources. Go has no exact-version rivals and uses same-language fallback; Rust uses its one exact-version rival and the reference tolerance, including one displayed time tick.

## Language notes

These notes refer to the CSR base files `1198_graphs.*`; the separate matrix C++ source is `1198_bfs.cpp`.

- C++, Go, Java and Rust store both graphs as flat arrays with offsets,
  building the reverse one by counting.
- Python stores each senator's list as a big integer with one byte per
  senator, filled through a `bytearray`, so all per-file work stays in
  built-in functions; the searches then cost a few whole-set operations
  per senator, and the reverse graph comes from `zip` over the rows. It
  reads the whole input at once, which is much faster here than reading
  line by line.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1198_graphs.cpp](1198_graphs.cpp) | G++ 13.2 x64 | graphs | O(N + M) | AC | 0.140 s | 32064 KB | 11283511 |
| [1198_graphs.go](1198_graphs.go) | Go 1.14 x64 | graphs | O(N + M) | AC | 0.296 s | 50472 KB | 11283512 |
| [1198_graphs.java](1198_graphs.java) | Java 1.8 | graphs | O(N² + M) | AC | 0.250 s | 37092 KB | 11283514 |
| [1198_graphs.py](1198_graphs.py) | Python 3.12 x64 | graphs | O(N² + M) | AC | 1.281 s | 36148 KB | 11283513 |
| [1198_graphs.rs](1198_graphs.rs) | Rust 1.75 x64 | graphs | O(N + M) | AC | 0.281 s | 64220 KB | 11283517 |
| [1198_bfs.cpp](1198_bfs.cpp) | G++ 13.2 x64 | bfs | O(N² + M) | AC | 0.609 s | 4228 KB | 11315851 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1198_graphs_bitmask.cpp](1198_graphs_bitmask.cpp) | G++ 13.2 x64 | graphs, bitmask | O(M + N⌈N/64⌉) | AC | 0.078 s | 1092 KB | 11315333 |
| [1198_graphs_bitmask.go](1198_graphs_bitmask.go) | Go 1.14 x64 | graphs, bitmask | O(M + N⌈N/64⌉) | AC | 0.062 s | 1320 KB | 11315339 |
| [1198_graphs_bitmask.rs](1198_graphs_bitmask.rs) | Rust 1.75 x64 | graphs, bitmask | O(M + N⌈N/64⌉) | AC | 0.062 s | 1092 KB | 11315334 |
