# 1282. Game tree

[Timus 1282](https://acm.timus.ru/problem.aspx?space=1&num=1282) · difficulty 338 · games

Original problem by Sergey Volchenkov, Vladimir Pinaev and Michael Kopachev, from the Central Russia regional quarterfinal of the ACM ICPC 2003–2004, Rybinsk, October 15–16, 2003.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

A game for two players is given by its tree of 1 < N ≤ 1000 nodes rooted at
node 1. The players move in turn, the first one at the root, by going
down to a child. Every leaf holds the result: +1 if the first player
wins, −1 if the second does, 0 for a draw. Which result do both players
reach with best play?

Time limit: 1 second. Memory limit: 64 MB.

## Input

N, then for nodes 2 to N either `N parent` for an inner node or
`L parent result` for a leaf.

## Output

`+1`, `-1` or `0`.

## Checking

Repository tests compare the output tokens exactly; whitespace between tokens is insignificant.

## Examples

### Example 1

Input:

```
9
N 1
N 1
L 1 0
L 2 -1
L 2 +1
L 3 +1
L 3 +1
L 3 +1
```

Output:

```
+1
```

### Example 2

Input:

```
8
N 1
N 1
L 2 +1
L 2 0
L 3 -1
L 3 +1
L 3 0
```

Output:

```
0
```

### Example 3

Input:

```
10
L 8 +1
N 1
L 3 +1
N 1
L 5 -1
L 8 0
N 3
N 5
L 9 +1
```

Output:

```
+1
```

## Solution

This is minimax. The first player moves at nodes of even depth and picks
the largest value among the children, the second player at odd depths
and picks the smallest. A node may be listed before its parent, so the
values are not computed in input order: a breadth-first pass from the
root gives every depth, and walking that order backwards visits all
children before their parent. Let `I` be the input bytes and `B` the
fixed I/O buffers. The simple versions take `O(I + N)` time. C++ and Go
use `O(N + B)` auxiliary space for the adjacency lists, outcomes, depths
and traversal order. Java, Python and Rust retain the complete input too,
so their space is `O(I + N + B)`.

Pitfalls:

- a parent may be listed after its child (test 05);
- a chain of 1000 nodes would make a naive recursion deep (test 06);
- results are written `+1`, with a plus sign, in the input and in the
  output.

All seven sources pass 13 cases. A separate threshold-strategy oracle
checks every answer; small trees are also checked by enumerating complete
strategies for both players.

## Optimized solutions

`1282_games_optimized.java`. Keep the same bottom-up minimax, maximizing at even depth and minimizing at odd depth. Flatten children into first/next arrays and build one primitive traversal order from the root. Store only depth parity, rather than full depths, and store outcomes -1,0,+1 as bytes. Reverse traversal order evaluates every child before its parent; no recursive call stack is needed even for a chain. The numeric reader accepts a signed +1 token directly. Time and storage O(N), without nested boxed child lists, boxed order entries or the complete decoded input.

Compared with `1282_games.java`: time 0.140 s → 0.109 s; memory 1656 KB → 680 KB.

Go evaluates the tree from its leaves up, keeping a result for each possible player to move. A child's second-player result contributes to the parent's maximum, and its first-player result to the parent's minimum. A node becomes ready after its last child. Its child counter then stores the next ready-stack link, avoiding a separate stack or adjacency list.

Optimized Java uses `O(I + N)` time and `O(N+B)` auxiliary space for
primitive child/order arrays, parity and outcomes, plus a 1024-byte input
buffer and transient bounded tokens. The generic output helper is not
instantiated by this solver. Go uses `O(I+N)` time and a fixed array of
`W+1` records, `W = 1000`, plus a 256-byte input buffer: `O(W+B)` space
even on smaller trees. Each record holds a parent, child-count/ready
link and both player outcomes; no adjacency or recursion stack is needed.

The base [1282_games.cpp](1282_games.cpp), [1282_games.py](1282_games.py)
and [1282_games.rs](1282_games.rs) already cover their fast positions
without duplicate source files. In the saved audit, C++ qualifies by
ordinary ranking; Python and Rust use the sparse exact-compiler reference.
All three use time only, since their receipts are below 1024 KB. Simple
Java (`0.140 s / 1656 KB`) misses the required comparison; optimized Java
(`0.109 s / 680 KB`) qualifies by ordinary time ranking. Both meaningful
simple Java and Go are retained without optimization-target stars.

Go has no numerical ranking reference. Its optimized source has a separate
previously recorded model-assisted qualitative approval with manual
adjudication. That approval is distinct from a numerical pass or an
independent individual proof; its source and statement bindings remain
unchanged by this documentation repair. The existing Go marker is retained,
and must not be interpreted as a measured failure.

## Language notes

The shared [rating criteria](../../RATING_CRITERIA.md) apply to every
language: ordinary top ten or top 15% for the required metrics, replaced
by the reference comparison for 1–10 eligible rivals on the exact compiler.
Below 1024 KB only time is compared. Rival runs below `0.015 s` are
excluded; only our own time is floored to that value. There is no separate
first-place or 30%-improvement admission rule and no date or ID cutoff.

Historical comparison from 18 November 2026: `1282_games_optimized.java`
had time place 8/25 and memory place 2/25. These are archived snapshot
positions, not a new rule requiring both metrics. The paired Accepted
IDs, times and memory measurements below are preserved.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1282_games.cpp](1282_games.cpp) | G++ 13.2 x64 | games | O(I+N) | AC | 0.015 s | 240 KB | 11284458 |
| [1282_games.go](1282_games.go) | Go 1.14 x64 | games | O(I+N) | AC | 0.031 s | 1208 KB | 11284463 |
| [1282_games.java](1282_games.java) | Java 1.8 | games | O(I+N) | AC | 0.140 s | 1656 KB | 11284474 |
| [1282_games.py](1282_games.py) | Python 3.12 x64 | games | O(I+N) | AC | 0.093 s | 780 KB | 11284470 |
| [1282_games.rs](1282_games.rs) | Rust 1.75 x64 | games | O(I+N) | AC | 0.015 s | 284 KB | 11284475 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1282_games_dp.go](1282_games_dp.go) \* | Go 1.14 x64 | games, dp | O(I+N) | AC | 0.031 s | 792 KB | 11310821 |
| [1282_games_optimized.java](1282_games_optimized.java) | Java 1.8 | games | O(I+N) | AC | 0.109 s | 680 KB | 11325014 |

\* Go is Accepted; a numerical reference is unavailable. Its separately bound qualitative review is described above; the retained marker does not assert a numerical failure.
