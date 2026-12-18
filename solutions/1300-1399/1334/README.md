# 1334. Checkers

[Timus 1334](https://acm.timus.ru/problem.aspx?space=1&num=1334) · difficulty 541 · simulation

Original problem by Den Raskovalov, from the Tenth Team Programming Championship for Schoolchildren of the Sverdlovsk Region, October 16, 2004.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

Two players take turns putting checkers of their colors on the dark
squares of a chessboard, white first; there are 32 moves. A player
loses with the move after which some checker can be captured: a checker
A can be captured by a checker B of the other color that stands next to
it on a diagonal, if the square right behind A on that diagonal is free.
Print the number of the losing move, or `Draw`.

Time limit: 1 second. Memory limit: 64 MB.

## Input

32 lines with squares in chess notation, like `a1`: white's moves on
the odd lines and black's on the even ones.

## Output

The number of the losing move, or `Draw`.

## Checking

Token comparison (`judging: tokens`): the first losing move number,
or the exact case-sensitive token `Draw` if no capture ever becomes
possible. Whitespace is ignored. A capture by either color counts,
including a backward capture or one available to the mover.

## Examples

### Example 1

Input:

```
a1
a3
a5
a7
b2
b4
b6
b8
c1
c3
c5
c7
d2
d4
d6
d8
e1
e3
e5
e7
f2
f4
f6
f8
g1
g3
g5
g7
h2
h4
h6
h8
```

Output:

```
5
```

## Solution

Put the checkers on the board one by one. After each move, look at every
checker and each of the four diagonals: if the neighbor there has the
other color and the square behind it is on the board and free, a
capture is possible and the move just made loses. A capture by either
player counts, including one by the player who just moved, and so does
a capture backwards. O(1): at most 32 · 32 · 4 checks.

Pitfalls:

- a jump that would land off the board is not a capture, as with a
  checker in a corner (test 03);
- the player who moves can lose by giving the capture to themselves
  (test 05);
- move 32 can never lose: by then every dark square is taken and there
  is nowhere to land, so move 31 is the last one that can (test 07).

## Optimized solutions

Go and Rust check only triples affected by the new checker. Before a nonterminal move there is no capture anywhere. An unchanged triple cannot become a capture, and the newly occupied square cannot be an empty landing square. Thus the new checker is either the attacker or the captured middle checker. For each of four diagonal offsets d, require an opponent at cell+d; a capture exists if cell+2d is empty (new attacker) or cell−d is empty (new middle). This detects either player’s opportunity, including backward captures. A two-cell wall frame turns the8×8 board into a144-byte array; wall255 matches neither checker color nor empty, and every two-step access stays inside. Alternate colors, accept ASCII upper/lowercase files and report the first losing move or Draw. For M placements time O(M) instead of rescanning the board each time; extra space is fixed. Go reads through standard handles into a 64-byte buffer and formats the move into a three-byte array. Rust uses bounded C-runtime I/O. All full-scan simple programs remain; C++/Python reuse admitted bases; Java uses its separate buffered-input variant.

The accepted Rust 1.75 x64 run takes 0.062 s versus 0.046 s for the base and uses 60 KB versus 208 KB.

The accepted Go 1.14 x64 run takes 0.031 s versus 0.015 s for the base and uses 276 KB versus 1036 KB.

Under the saved [criteria](../../RATING_CRITERIA.md), C++ reuses its
base at time rank 1/26; Python reuses its base with five exact-version
rivals and a third-reference time limit of 0.109 s. Both use less than
1024 KB, so only time counts. Java is covered by
[1334_simulation_optimized.java](1334_simulation_optimized.java),
Accepted #11328640 `0.093 s / 420 KB`: ten exact-version rivals,
third-reference time limit 0.12535 s. The teaching Java base
`0.140 s / 1596 KB` does not pass its two required limits
`0.12535 s / 526.70 KB`; it remains as a simple implementation.
Reuse qualifying bases without identical copies.

### Accepted source update

The entries below use the shared [rating criteria](../../RATING_CRITERIA.md) and exact-source Accepted evidence. Earlier performance discussions describe historical runs and snapshots, not a separate current admission rule. Meaningful simple versions and earlier distinct implementations remain available.

`1334_simulation_optimized.java`. Retain the archived algorithm, replacing Scanner with buffered byte input. Output avoids Formatter where ordinary numeric conversion suffices. EOF is stable even without a final newline; the simple source remains unchanged.

Accepted #11328640 (Java 1.8): **0.093 s / 420 KB**. Archived comparison: `1334_simulation.java` (Java 1.8) — 0.14 s / 1596 KB (#11285025).

## Language notes

The original files scan the whole board after each placement. The optimized Go and Rust files inspect four diagonal directions from the new checker.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1334_simulation.cpp](1334_simulation.cpp) | G++ 13.2 x64 | simulation | O(1) | AC | 0.015 s | 132 KB | 11285022 |
| [1334_simulation.go](1334_simulation.go) | Go 1.14 x64 | simulation | O(1) | AC | 0.015 s | 1036 KB | 11285023 |
| [1334_simulation.java](1334_simulation.java) | Java 1.8 | simulation | O(1) | AC | 0.140 s | 1596 KB | 11285025 |
| [1334_simulation.py](1334_simulation.py) | Python 3.12 x64 | simulation | O(1) | AC | 0.078 s | 536 KB | 11285024 |
| [1334_simulation.rs](1334_simulation.rs) | Rust 1.75 x64 | simulation | O(1) | AC | 0.046 s | 208 KB | 11285026 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1334_simulation_optimized.rs](1334_simulation_optimized.rs) | Rust 1.75 x64 | simulation | O(M) | AC | 0.062 s | 60 KB | 11315739 |
| [1334_simulation_optimized.go](1334_simulation_optimized.go) | Go 1.14 x64 | simulation | O(M) | AC | 0.031 s | 276 KB | 11315915 |
| [1334_simulation_optimized.java](1334_simulation_optimized.java) | Java 1.8 | simulation | O(1) | AC | 0.093 s | 420 KB | 11328640 |
