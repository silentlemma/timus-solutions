# 1930. A Route with Fewest Gear Changes

[Timus 1930](https://acm.timus.ru/problem.aspx?space=1&num=1930) · difficulty 162 · shortest_paths

Original problem from Ural Regional Team Programming Contest 2012 | by Grigoriy Nazarov (prepared by Bulat Zaynullin).

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

A road can be traversed in either direction. Each road record lists its
uphill direction first-to-second; the reverse direction requires downhill
gear. Find a route from a given start city to a different target city that
minimizes changes between these two gears. The first gear may be selected
freely and costs nothing. A route exists. Limits: 1.5 seconds, 64 MB.

## Input

The first line contains integers n,m, with 2≤n≤10000 and 1≤m≤100000. Each of the next m lines contains distinct integer city indices a,b in 1..n and specifies the uphill direction a→b. There are no loops or multiple roads for an unordered pair. The final line contains distinct integer start and target indices; a route connects them. Other cities may be disconnected, and numerical city order does not encode the road direction.

## Output

One integer: the least possible number of gear changes.

## Checking

Compare the single integer token exactly.

## Examples

```
6 7
1 3
3 5
6 5
1 2
4 2
4 6
5 2
1 6
```

```
1
```

```
5 5
1 4
4 3
3 1
2 4
4 5
5 2
```

```
0
```

## Solution

Use two states per city: the city and the currently selected gear.
For a road traversal requiring gear d, move from (city,g) to (neighbor,d),
with cost 0 if g=d and cost 1 otherwise. Both states of the start have
distance 0, expressing the free initial choice. Either target state is valid.

Run 0–1 BFS. An improved state reached by a zero-cost edge goes to the
front of a deque; a unit-cost edge goes to the back. Mark a state settled
when first popped, and skip later copies. Return when a target state
is settled. The deque processes unsettled distances as Dijkstra would:
zero-cost improvements stay at the current distance, unit ones follow.
Thus each state's first settled distance is optimal.

Every actual route induces an expanded-state path with exactly its switch
count. Conversely, each expanded transition is a valid road traversal,
optionally preceded by one gear change. The two start states include
both possible free first gears. Therefore the minimum expanded distance
is exactly the required answer; the first settled target attains it.

The expanded graph has 2n states and 4m traversal arcs. Each state scans its city adjacency once when settled; duplicate entries are skipped and successful relaxations are charged to arcs. Graph work/storage is O(n+m). Including physical input bytes I gives O(I+n+m) complete time, and full-input readers additionally retain O(I) storage.

Counting roads instead of changes can select a worse route. A city must
have two states: equally cheap arrivals in different gears are not
interchangeable. Do not charge the initial gear or require an uphill start.
Treat each road's direction independently; the second sample contains a
directed cycle. Do not infer an altitude order from city numbers.
Only start and target need be connected, not the whole graph.

## Optimized solutions

C++ and Go retain the two-gear 0–1 BFS and graph representation, replacing generic formatted input with refillable four-KiB digit readers. Java uses primitive input through BufferedInputStream and an int ring instead of boxed ArrayDeque entries. With A=2m adjacency entries, the expanded graph has 2A directed relaxations; each settled state scans once, so at most 2+2A total insertions occur. Capacity 2A+3 leaves one spare cell even at that conservative bound.

Compact Python and Rust store packed destinations 2·city+gear in unsigned sixteen-bit arrays, since the maximum is 19999. Python's array("H") and Rust's Vec<u16> reduce representation costs; both refill bounded four-KiB input chunks instead of retaining the entire input. The Python reader still handles tokens crossing chunk boundaries. All retain settled flags to skip duplicate queue entries; first-settled target termination is preserved.

C++ and Go improve both paired metrics. Java improves time but uses more recorded memory; Python and Rust have equal displayed time and lower recorded memory. Each retained optimized row has its own benefit, without an additional percentage-improvement requirement. Readable sources and meaningful comments remain. Exact compiler/time/memory/submission pairs are only in the tables.

## Language notes

Adjacency has two packed entries per road, while expanding both arrival gears gives four directed transition arcs per road. Distances fit signed 32-bit integers: a simple path has fewer than 2n arcs of cost at most one, so 2n is a safe infinity. Readable Java uses StreamTokenizer and ArrayDeque; Go implements the deque as two stacks, transferring each deferred entry at most once. C++/Rust use standard deques; Python uses deque and bytearray settled flags.

Let I denote physical input bytes, including separators. The graph kernel is O(n+m), and complete processing is O(I+n+m). Readable Python/Rust retain full input and use O(I+n+m) peak storage; other retained programs have O(n+m) graph/queue storage plus bounded input/output buffers. No pregenerated sequence is used.

All five families have source-matched qualifying implementations under the shared [rating criteria](../../RATING_CRITERIA.md), omitting memory only strictly below 1024 KB. `tests/test_gears.py` independently verifies stored reference answers with explicit cost-one gear-switch edges, cost-zero same-gear road edges and heap Dijkstra, rather than the implementation's combined traversal transitions and 0–1 deque. Full compiler suites also execute every generated stress case.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1930_shortest_paths.cpp](1930_shortest_paths.cpp) | G++ 13.2 x64 | shortest_paths | O(I+n+m) time; O(n+m) space | AC | 0.046 s | 1936 KB | 11291679 |
| [1930_shortest_paths.go](1930_shortest_paths.go) | Go 1.14 x64 | shortest_paths | O(I+n+m) time; O(n+m) space | AC | 0.093 s | 6744 KB | 11291681 |
| [1930_shortest_paths.java](1930_shortest_paths.java) | Java 1.8 | shortest_paths | O(I+n+m) time; O(n+m) space | AC | 0.125 s | 2536 KB | 11307200 |
| [1930_shortest_paths.py](1930_shortest_paths.py) | Python 3.12 x64 | shortest_paths | O(I+n+m) time; O(I+n+m) space | AC | 0.187 s | 19520 KB | 11291686 |
| [1930_shortest_paths.rs](1930_shortest_paths.rs) | Rust 1.75 x64 | shortest_paths | O(I+n+m) time; O(I+n+m) space | AC | 0.015 s | 4468 KB | 11291694 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1930_shortest_paths_optimized.cpp](1930_shortest_paths_optimized.cpp) | G++ 13.2 x64 | shortest_paths | O(I+n+m) time; O(n+m) space | AC | 0.015 s | 1688 KB | 11307202 |
| [1930_shortest_paths_optimized.go](1930_shortest_paths_optimized.go) | Go 1.14 x64 | shortest_paths | O(I+n+m) time; O(n+m) space | AC | 0.031 s | 5388 KB | 11307203 |
| [1930_shortest_paths_optimized.java](1930_shortest_paths_optimized.java) | Java 1.8 | shortest_paths | O(I+n+m) time; O(n+m) space | AC | 0.078 s | 3464 KB | 11307206 |
| [1930_shortest_paths_optimized.py](1930_shortest_paths_optimized.py) | Python 3.12 x64 | shortest_paths | O(I+n+m) time; O(n+m) space | AC | 0.187 s | 2356 KB | 11307205 |
| [1930_shortest_paths_optimized.rs](1930_shortest_paths_optimized.rs) | Rust 1.75 x64 | shortest_paths | O(I+n+m) time; O(n+m) space | AC | 0.015 s | 1384 KB | 11307204 |
