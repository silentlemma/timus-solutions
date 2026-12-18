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

`n` and `m`, then `k₁ … kₘ`.

## Output

1 or 2.

## Checking

Output is compared token by token. The actual Python candidate
matched an independent recursive minimax on 3711 games: pile sizes
1 through 35 with move 1 and subsets of moves 2 through 8, including
duplicate and shuffled move entries. The oracle tracks the actual player
and awards a final-stone move to the opponent. It does not use the DP's
artificial empty-pile convention. Each of the three actual candidates
also passed 12 repository inputs in Docker and obtained its own
exact-source Accepted. The 3711 oracle checks were Python executions,
not 3711 executions of C++ and Java.

## Examples

### Example 1

Input:

```
17 3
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

`1087_games_optimized.java`. Keep the scalar misère DP and sorted moves. Taking the last stone loses: stop when take>=left, so the empty state is never used as a winning continuation. Stop at the first move to a losing nonempty position. A 4096-byte primitive input buffer replaces character decoding and tokenization. Time O(SK+K log K), storage O(S+K) plus fixed input; the teaching version remains.

Exact-source Java 1.8 Accepted #11326947: 0.093 s / 400 KB. Saved current-Java comparison, 2026-11-20: time rank 6/60, memory rank 2/60. With memory below 1024 KB, strict admission uses time only.

- `1087_games_optimized.java`: 0.093 s / 400 KB; retained teaching base `1087_games.java`: 0.109 s / 1652 KB; time change -14.7%; memory change -75.8%.

`1087_games_optimized.go`. Keep the same misère dynamic program, including winning state zero and stopping at the first winning move. Pack one bit per position into uint64 words instead of one bool per position; retain K moves. For N stones, O(NK) time and O(N/64+K) words. Use bounded 256-byte input and 64-byte output buffers with Go 1.14 syscall.Read/Write, retrying EINTR and partial writes and handling zero-byte EOF. This removes fmt/bufio/os.File initialization overhead. Linux tests and Windows cross-builds establish functional/build checks; the paired memory figures below come from our own exact Windows judge Accepted. Preserve the readable teaching source.

Compared with `1087_games.go`: time 0.031 s → 0.015 s; memory 1092 KB → 324 KB.

C++ and Java optimized sources still test moves individually in scalar
DP; neither uses the Python shifted-big-integer algorithm. Sorting costs
O(m log m), then at most O(nm) transitions and O(n+m) state. C++ removes
duplicate moves; Java may inspect them again. Their fixed/primitive I/O
and C++ maximum-capacity arrays affect constants, not that time bound.
The normalized N', M, L and limb-width bound below belongs only to Python.

Instead of scanning every move separately at every state, the Python bitset method visits losing positions in increasing order. One compiled big-integer shift marks all positions reachable by a legal move from a losing position as winning. Smaller positions are already classified, which is the same backward-induction invariant as the scalar game DP. Exclude the empty position from winning transitions: taking the last stone must lose. Normalize by the smallest move as justified in the simple analysis.

Here N' is the normalized number of stones, M the number of moves, L the number of losing positions and w the big-integer limb width.

- `1087_games_optimized.cpp`: 0.015 s / 132 KB; base `1087_games.cpp`: 0.015 s / 204 KB; relative change: time -0.0%, memory -35.3%.

- `1087_games_bitmask.py`: 0.062 s / 456 KB; base `1087_games.py`: 0.093 s / 568 KB; relative change: time -33.3%, memory -19.7%.

`1087_games_optimized.rs`. Keep the scalar game DP and its terminal convention win[0]=true: taking the last stone loses. Store only the m move sizes and n+1 boolean states, rather than an additional vector of all parsed input values. Time O(n·m), working space O(n+m); this is a smaller implementation of the same recurrence, not the bitset algorithm used by some other languages. The Rust variant reads and writes through the C runtime, without retaining a decoded input String or building a formatted output String. The simple Accepted source is preserved.

Compared with `1087_games.rs`: time 0.015 s → 0.031 s; memory 228 KB → 88 KB.

## Language notes

The 18 November 2026 notes describe a historical snapshot. Current
comparisons discard rival times below 0.015 s before cohort selection,
while our own smaller times are floored only for comparison. Paired
Accepted measurements remain raw. Use the shared current policy.

`1087_games_optimized.rs`: the current cached audit has eligible rivals
and confirms ordinary time-rank admission below 1 MiB. Its measured
memory improvement is not an independent admission gate.

Current admission uses the shared [rating criteria](../../RATING_CRITERIA.md):
ordinary top-ten/top-15% comparisons or the exact-compiler small-cohort
reference when applicable, with time only below 1 MiB. A 30% gain and a
separate first-place language target are not admission criteria. Keep
meaningful teaching versions without optimization-target stars.

## Solutions

The simple table includes the preferred teaching sources and preserved Accepted alternatives. The language notes identify the preferred base for each family.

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
| [1087_games_bitmask.py](1087_games_bitmask.py) | Python 3.12 x64 | games, bitmask | O((M+L) ceil(N'/w)) | AC | 0.062 s | 456 KB | 11309361 |
| [1087_games_optimized.rs](1087_games_optimized.rs) | Rust 1.75 x64 | games | O(n·m) | AC | 0.031 s | 88 KB | 11325083 |
| [1087_games_optimized.go](1087_games_optimized.go) | Go 1.14 x64 | games | O(NK) time; O(N/64+K) space | AC | 0.015 s | 324 KB | 11328263 |
