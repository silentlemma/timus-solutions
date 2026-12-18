# 1022. Ordering a family so that ancestors come first

[Timus 1022](https://acm.timus.ru/problem.aspx?space=1&num=1022) · difficulty 142 · graphs, bfs, dfs

Original problem from the Second Team Programming Contest for Schoolchildren of the Sverdlovsk Region, October 7, 2000.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

`N` members (`1 ≤ N ≤ 100`), numbered `1..N`, are related by parent-child
links: a member may have any number of parents and children, and there are
no cycles. Print an order of all members in which every member comes before
all of its descendants. Any such order is accepted.

Time limit: 1 second. Memory limit: 64 MB.

## Input

`N`, then `N` lines: the `i`-th lists the children of member `i` in any
order and ends with `0` (a line with just `0` means no children).

## Output

The `N` numbers in the chosen order, separated by spaces.

## Checking

Any valid order is accepted. The checker verifies that the output is a
permutation of `1..N` and that every member comes before each of its
children (which gives "before all descendants" by induction).

Candidate output uses whitespace-separated ASCII decimal integers with an optional sign; embedded underscores are rejected.

## Examples

### Example 1

Input:

```
4
0
1 0
1 4 0
1 0
```

Output:

```
2 3 4 1
```

### Example 2

Input:

```
1
0
```

Output:

```
1
```

## Solution

The members and the links form a directed acyclic graph, and the required
order is a **topological order** of it.

**Kahn's algorithm (BFS).** Count the parents of every member. Members
without parents can speak first; put them in a queue. Take members from the
queue one by one; for each of its children decrease the parent count, and a
child whose count drops to zero joins the queue — all its parents have
already spoken. The queue in the order of insertion is the answer.

**Depth-first search.** Run a DFS from every unvisited member and append a
member to a list when its DFS finishes, i.e. after all of its descendants.
The reversed list puts every member before its descendants.

Both are `O(N + E)`, where `E` is the number of links — at most about
5 000 here.

The adjacency lists use `O(N + E)` storage; indegrees, queue/answer,
visited flags and either the recursive or explicit DFS stack add `O(N)`.
Thus the teaching algorithms use `O(N + E)` auxiliary words. Programs that
retain the complete input additionally need `O(I)` input bytes, where `I`
is the input length. This is separate from the optimized matrix/bitset
representations described below.

Pitfalls:

- the input lists children, not parents: count in-degrees from the lists;
- a line with just `0` is an empty list, not the end of the input.

## Optimized solutions

Java retains Kahn's algorithm but packs adjacency rows into `long` words. Repeated children are ignored before incrementing indegree. Set bits are visited with `numberOfTrailingZeros` and `bits ^= 1L << bitIndex`; an integer array is both queue and answer. Separate 4096-byte stream buffers parse and emit numbers without boxed vertex lists or a StringBuilder. Including input, time is O(I + N ceil(N/64) + E) and storage O(N ceil(N/64) + N), plus fixed buffers.

Python uses Kahn's algorithm and a growing list as queue and answer. The bounded input is split once; every vertex and edge is processed once, in O(I + N + E) time and storage. Output is flushed before direct exit. The readable DFS alternative remains.

C++ Kahn uses a fixed 101 × 101 boolean adjacency matrix and fixed queue. It scans one complete row per emitted vertex, so time is O(I + N²); the fixed matrix occupies about 10 KB even for small N. The basic adjacency-list Kahn and DFS implementations remain.

## Language notes

The paired table measurements show equal C++ time with lower memory, faster Java with lower memory, and faster Python with higher memory. Different runtime measurements describe whole programs rather than isolating an algorithmic speedup. The cached numerical audit qualifies these optimized rows; its Go and Rust basic versions also qualify, so no additional file is needed for either family. Apply the shared [rating criteria](../../RATING_CRITERIA.md), using time only for candidate memory strictly below 1024 KB.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1022_bfs_graphs.cpp](1022_bfs_graphs.cpp) | G++ 13.2 x64 | bfs, graphs | O(N + E) | AC | 0.015 s | 204 KB | 11278266 |
| [1022_dfs_graphs.cpp](1022_dfs_graphs.cpp) | G++ 13.2 x64 | dfs, graphs | O(N + E) | AC | 0.015 s | 196 KB | 11278269 |
| [1022_bfs_graphs.go](1022_bfs_graphs.go) | Go 1.14 x64 | bfs, graphs | O(N + E) | AC | 0.015 s | 1124 KB | 11278272 |
| [1022_bfs_graphs.java](1022_bfs_graphs.java) | Java 1.8 | bfs, graphs | O(N + E) | AC | 0.125 s | 1828 KB | 11278276 |
| [1022_dfs_graphs.py](1022_dfs_graphs.py) | Python 3.12 x64 | dfs, graphs | O(N + E) | AC | 0.078 s | 512 KB | 11278274 |
| [1022_dfs_graphs.rs](1022_dfs_graphs.rs) | Rust 1.75 x64 | dfs, graphs | O(N + E) | AC | 0.015 s | 236 KB | 11278277 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1022_bfs_graphs_optimized.cpp](1022_bfs_graphs_optimized.cpp) | G++ 13.2 x64 | bfs, graphs | O(N²) | AC | 0.015 s | 112 KB | 11304480 |
| [1022_bfs_graphs_optimized.java](1022_bfs_graphs_optimized.java) | Java 1.8 | bfs, graphs | O(N ceil(N/64) + E) time; O(N ceil(N/64) + N) space | AC | 0.078 s | 372 KB | 11341123 |
| [1022_bfs_graphs_optimized.py](1022_bfs_graphs_optimized.py) | Python 3.12 x64 | bfs, graphs | O(V+E) time; O(V+E) space | AC | 0.062 s | 724 KB | 11327003 |
