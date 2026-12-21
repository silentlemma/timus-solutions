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

The first line contains n (1 ≤ n ≤ 10⁵). Line i of the next n lines gives the index from 1 to n named by programmer i.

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

Only indegrees zero, one and at least two matter. Zero forces a group start. A cycle has no incoming edge from outside exactly when all its indegrees equal one. During a walk, revisiting a vertex marked active finds a new cycle. Following the same arrows again marks the walk finished without saving a path. Each vertex becomes active and finishes once, and each cycle is counted once. Many walks can stop at the same vertex, but each walk adds only a constant number of terminal checks. The total is O(n).

Compared with the basic versions in the tables, the recorded runs show these differences. A single timing tick does not establish a repeatable speedup.

- **C++** — less time, less memory.
- **Go** — less time, less memory.
- **Rust** — same time, less memory.

## Language notes

All basic implementations keep the current path and full indegrees. Optimized C++, Go and Rust follow the successors again instead of storing the path and use one byte per state and per indegree capped at two. Basic Go uses `fmt.Fscan` and `int` successors. Optimized Go uses a buffered word scanner and 32-bit successors. Java and Python retain the basic approach. All versions take O(n) time and space.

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
| [1742_graphs_optimized.cpp](1742_graphs_optimized.cpp) | G++ 13.2 x64 | graphs | O(n) | AC | 0.015 s | 532 KB | 11344004 |
| [1742_graphs_optimized.go](1742_graphs_optimized.go) | Go 1.14 x64 | graphs | O(n) | AC | 0.031 s | 2088 KB | 11344005 |
| [1742_graphs_optimized.rs](1742_graphs_optimized.rs) | Rust 1.75 x64 | graphs | O(n) | AC | 0.031 s | 2088 KB | 11310368 |
