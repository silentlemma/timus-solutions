# 1137. Joining cyclic bus routes into one route over every segment

[Timus 1137](https://acm.timus.ru/problem.aspx?space=1&num=1137) · difficulty 317 · graphs

Original problem from the Central Russia regional quarterfinal, Rybinsk, October 17–18, 2001.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

A city has `n ≤ 100` cyclic bus routes, each a closed sequence of up to
200 stops with ids from 1 to 1000; no two routes share a road segment, and
every stop can be reached from every other one. Build a single cyclic
route that drives along every old segment exactly once, in its old
direction, and uses no other segments. Print `0` if this is impossible.

Time limit: 1 second. Memory limit: 64 MB.

## Input

Integers 1<=n<=100 and, for each route, 2<=m<=200. Each of the n
route lines gives m followed by m+1 integer stop IDs in [1,1000],
with the last equal to the first. E=Σm<=20000.

## Output

The number of stops `k` of the new route and its `k + 1` stops in the
same format, or `0`.

## Checking

Any valid route is accepted. The checker verifies the count, that the
route ends where it starts, and that its segments are exactly the old
segments, counted with multiplicity.

## Examples

### Example 1

Input:

```
3
4 12 35 48 35 12
3 35 71 90 35
2 48 999 48
```

Output:

```
9 12 35 71 90 35 48 999 48 35 12
```

## Solution

The segments are the edges of a directed graph, and the new route is an
Euler circuit of it. Every old route is a cycle, so it leaves each stop
as often as it enters it; summed over all routes, every stop has equal
in-degree and out-degree. Together with the promise that all stops are
connected, that is exactly the condition for an Euler circuit, so the
answer is never `0`.

Hierholzer's algorithm finds the circuit. Keep a stack, starting from any
stop of the first route. Look at the top stop: if it still has an unused
outgoing segment, take the next one and push its end; otherwise pop the
stop and append it to the circuit. The circuit comes out reversed. A
pointer per stop to its next unused segment makes the whole walk
`O(E)` for `E ≤ 20000` segments.

Let S=1000 be the stop-ID capacity and E the segment count. Simple
adjacencies/pointers use O(S+E) words; active walk and reversed circuit
each need at most E+1 stops, so auxiliary graph space is O(S+E).
Full-input Python/Rust add I input bytes (Python also split tokens);
retained output text adds B bytes. Fixed-width IDs make B=O(E).
Optimized Go uses O(S+E) words with one shared walk/circuit array.
Optimized Python/Rust allocate for M=20000 segments even on small
inputs: O(S+M) 16-bit cells, not constant graph storage independent
of capacities. Python additionally retains tokens for one physical
input line and bounded output chunks. No version needs recursive
call depth proportional to E.

Pitfalls:

- a simple walk that follows segments until it gets stuck may close a
  loop too early; the stack splices the missed loops in;
- the count printed is the number of segments, and the list has one more
  stop because the first one is repeated at the end;
- the walk uses an explicit stack, as it can be 20000 steps deep;
- a route may visit the same stop several times and use a road in both
  directions.

The answers were checked by the checker on every test and on 150 random
sets of routes.

## Optimized solutions

Go, Python and Rust use 16-bit stop numbers and share one array between the active walk and the finished circuit. The stack grows from the front. Each pop frees a slot and puts the stop at the back, so the circuit ends up in forward order. The two portions cannot overlap because together they hold at most one stop per used segment plus the start. Python and Rust also store adjacency in flat arrays of 16-bit destination and next-edge indices.

The exact-source cache confirms reused C++ by time only at 468 KB,
and Java by both ordinary time/memory ranks at 2104 KB. Go base and
optimized, and Rust base, also pass both ordinary metrics. Simple
Python fails its target but remains a teaching source; optimized
Python/Rust pass by time only below 1 MiB. Shared
[rating criteria](../../../docs/RATING_CRITERIA.md) apply, without duplicate
optimized copies or target stars on teaching sources.

Compared with the basic versions in the tables, the recorded runs show these differences. A single timing tick does not establish a repeatable speedup.

- **Go** — less time, less memory.
- **Python** — less time, less memory.
- **Rust** — same time, less memory.

## Language notes

These notes describe the simple implementations.

- All languages run the same walk with the same order of segments, so
  their answers are identical.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1137_graphs.cpp](1137_graphs.cpp) | G++ 13.2 x64 | graphs | O(E) | AC | 0.015 s | 468 KB | 11279418 |
| [1137_graphs.go](1137_graphs.go) | Go 1.14 x64 | graphs | O(E) | AC | 0.062 s | 3648 KB | 11279419 |
| [1137_graphs.java](1137_graphs.java) | Java 1.8 | graphs | O(E) | AC | 0.093 s | 2104 KB | 11279422 |
| [1137_graphs.py](1137_graphs.py) | Python 3.12 x64 | graphs | O(E) | AC | 0.093 s | 3688 KB | 11279421 |
| [1137_graphs.rs](1137_graphs.rs) | Rust 1.75 x64 | graphs | O(E) | AC | 0.015 s | 1268 KB | 11279423 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1137_graphs_optimized.go](1137_graphs_optimized.go) | Go 1.14 x64 | graphs | O(E) | AC | 0.031 s | 1144 KB | 11310529 |
| [1137_graphs_optimized.py](1137_graphs_optimized.py) | Python 3.12 x64 | graphs | O(E) | AC | 0.078 s | 780 KB | 11310614 |
| [1137_graphs_optimized.rs](1137_graphs_optimized.rs) | Rust 1.75 x64 | graphs | O(E) | AC | 0.015 s | 320 KB | 11310571 |
