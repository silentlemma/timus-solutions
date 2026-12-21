# 1087. A take-away game where taking the last stone loses

[Timus 1087](https://acm.timus.ru/problem.aspx?space=1&num=1087) · difficulty 278 · games

Original problem by Anton Botov, from the Third Team Programming Contest for Schoolchildren of the Sverdlovsk Region, March 4, 2001.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

A pile has `n` stones (`1 ≤ n ≤ 10000`). Two players take turns removing
`k₁`, `k₂`, …, or `kₘ` stones (`1 ≤ m ≤ 50`, `1 ≤ kᵢ ≤ n`); a move is
always possible. The player who takes the last stone loses. Print 1 if
the first player wins with best play, otherwise 2.

Time limit: 1 second. Memory limit: 64 MB.

## Input

The first line gives n and m. The second contains m space-separated move sizes, each between 1 and n.

## Output

1 or 2.

## Checking

The token checker compares the winner with the expected answer. Generated cases use the iterative C++ reference. Cases 10 and 11 exercise the normalization with a minimum move greater than one.

## Examples

### Example 1

Input:

```
24 3
1 3 4
```

Output:

```
2
```

## Solution

Let `win[x]` mean that the player to move with `x` stones can force
a win. A winning move must remove `k < x` stones and leave a losing
position: `win[x]` is true exactly when some such `k` has
`win[x − k] = false`. Taking exactly `x` stones immediately loses and
is not a winning move. Fill the table in increasing `x`; every dependency
is smaller, so induction proves the recurrence and the answer.

The simple sources use the equivalent terminal convention `win[0] = true`:
if the pile is empty, the previous player has just lost. They may test
`k ≤ x`, since the final-stone move then contributes `not win[0] = false`.
The legal-move promise applies before the game ends; it does not require
the literal move 1 to appear in the input. Repeated move sizes do not
change the outcome. Time is `O(n m)`, logical storage `O(n + m)`.
All five original Accepted bases remain unchanged.

For the Python normalization let d be the smallest legal removal.
Repeatedly removing d from n would reach a positive remainder below d
if d did not divide n, contradicting the promise of a move in every
reachable nonterminal state. After any initially legal move k, repeatedly
removing d gives the same contradiction unless d divides k as well.
Thus n and every k are multiples of d. Dividing all by d is a bijection
of reachable states and moves, preserving both the last-stone loser and
the winner. This justifies normalization without requiring literal move 1
in the original input.

## Optimized solutions

In Python the smallest unclassified positive pile is losing. Any move to a smaller losing pile would already have marked it as winning. Shifting the move mask by this pile size marks all its winning predecessors at once. For normalized size S and word width w, at most S iterations each touch O(⌈S/w⌉) words. Building the mask costs O(m⌈S/w⌉), with O(m+⌈S/w⌉) words in total.

Compared with the basic versions in the tables, the recorded runs show these differences. A single timing tick does not establish a repeatable speedup.

- **C++** — same time, less memory.
- **Java** — less time, less memory.
- **Python** — less time, less memory.
- **Go** — less time, less memory.

## Language notes

Optimized C++ and Java scan sorted moves smaller than the pile. Optimized Go packs one state per bit with the empty pile marked as winning. Rust keeps the straightforward table. Sorting adds O(m log m) time before the O(nm) scan.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1087_games.cpp](1087_games.cpp) | G++ 13.2 x64 | games | O(n·m) | AC | 0.015 s | 204 KB | 11279057 |
| [1087_games.go](1087_games.go) | Go 1.14 x64 | games | O(n·m) | AC | 0.031 s | 1092 KB | 11279058 |
| [1087_games.java](1087_games.java) | Java 1.8 | games | O(n·m) | AC | 0.109 s | 1652 KB | 11279060 |
| [1087_games.py](1087_games.py) | Python 3.12 x64 | games | O(n·m) | AC | 0.093 s | 568 KB | 11279059 |
| [1087_games.rs](1087_games.rs) | Rust 1.75 x64 | games | O(n·m) | AC | 0.015 s | 228 KB | 11279063 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1087_games_optimized.cpp](1087_games_optimized.cpp) | G++ 13.2 x64 | games | O(nm + m log m) time; O(n+m) state | AC | 0.015 s | 132 KB | 11308397 |
| [1087_games_optimized.java](1087_games_optimized.java) | Java 1.8 | games | O(nm + m log m) time; O(n+m) state | AC | 0.093 s | 400 KB | 11326947 |
| [1087_games_bitmask_optimized.py](1087_games_bitmask_optimized.py) | Python 3.12 x64 | games, bitmask | O((m+S) ceil(S/w)) | AC | 0.078 s | 388 KB | 11343981 |
| [1087_games_optimized.go](1087_games_optimized.go) | Go 1.14 x64 | games | O(nm) time; O(n/64+m) space | AC | 0.015 s | 324 KB | 11328263 |
