# 2000. Optimal collection scores on a weighted line

[Timus 2000](https://acm.timus.ru/problem.aspx?space=1&num=2000) · difficulty 160 · games

Original problem by Ilya Kuchumov, prepared by Kirill Devyatkin; Ural Regional Team Programming Contest 2013.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

Two players start at specified cells of a line of nonnegative values.
Player one acts first, then turns alternate. A turn collects the current
cell's value, replaces it by zero, and moves one cell left or right
without leaving the array. Sharing a cell is allowed. Play ends when all
values are zero. Each player maximizes their own final score, breaking a
tie by minimizing the opponent's score. Find both optimal scores.

Bounds: `10≤n≤100000`, integer values from 0 to 10000, and one-based start
positions `p,q` in 1..n. Time 0.5 seconds; memory 64 MB.

## Input

The length `n`, then `n` values, then the first and second player's
start positions in that order. The length is on the first line, the
values on the second and the two positions on the third.

## Output

Two integers: player one's score and player two's score.

## Checking

Outputs are compared token by token.

## Examples

```
12
7 0 0 8 0 6 0 5 0 9 0 4
9 3
```

```
24 15
```

In this own example the first player starts at cell 9 and the second at cell 3; both starting values are zero. Cell 6 is equally distant from the starts and belongs to the first player. The first player guards cells 6–12, scoring 6+5+9+4=24, and the second guards cells 1–5, scoring 7+8=15. Their scores sum to the original total 39.

## Solution

At completion the total score is the sum of the original array, so
maximizing one's own score already minimizes the other's. Nonnegative
values make it possible to guarantee the weight of a whole region
without wanting to avoid any cell.

### Different starts

The earliest global turn on which a player could collect cell `i` is

`T1(i)=2·|i−p|+1`, `T2(i)=2·|i−q|+2`.

Equal distances favor player one. These comparisons divide the line into
two contiguous territories. If `p<q`, let `c=floor((p+q)/2)`: player
one's score is the sum of cells 1..c. If `p>q`, let `c=ceil((p+q)/2)`:
player one receives c..n. Player two receives the complement.

The arrival comparison alone is not a proof, since a player cannot
travel toward both endpoints at once. To guarantee a territory, first
walk toward the opponent as far as the territory's boundary cell.
Collect that boundary before the opponent could collect it, then
immediately reverse and walk toward the outer endpoint. To enter this
outer region the opponent must pass through that boundary. The opponent
may share cells and can follow, but now has later collection priority
and the same speed, so cannot overtake the outward walk. The strategy
therefore guarantees all positive weight in the territory, regardless
of the opponent's moves. Play may end before remaining zero-valued cells
are visited; this does not change either score.

Both players have such a strategy. Each guarantees the stated territory
sum, and the two sums add to the total. Consequently neither player can
force more against the other's guard strategy, proving both optimal
scores. This is a temporal collection argument, not a rule that occupied
cells block movement.

### The same start

Player one takes the starting value. Let `L` and `R` be the sums
strictly to its left and right. Player one can choose the heavier side
and walk straight to its endpoint, guaranteeing `a[p]+max(L,R)`: a
follower stays behind. Player two can observe the first move, choose the
opposite side and guard it. If player one reverses, the second player's
moving front still has priority on that side. Thus player one can get no
more than the starting value plus the side initially chosen, which is at
most `a[p]+max(L,R)`. At an endpoint the opposite side is empty and
player two follows, obtaining zero.

The answer is therefore `a[p]+max(L,R)` for player one and `min(L,R)`
for player two. If all values are initially zero, both answers are zero
immediately.

### Complexity and verification horizon

Summation takes `O(n)` time. The input array uses `O(n)` memory; only
`O(1)` additional arithmetic storage is needed. The maximum total is
`10^9`; the simple C++, Go and Java files use signed 64-bit scores, and simple Rust uses u64. Optimized Go widens uint16 values to int64 before addition. Optimized C++ and Java accumulate in signed int; Rust’s prefix implementation uses u32 and widens only for output. All fit because 10^9 is below both signed and unsigned 32-bit maxima. Python integers are exact.

The guard strategies collect their entire guaranteed regions within `2n`
personal turns, so `4n` alternating turns suffice to bound the optimal
score from both sides. In a truncated literal minimax, player one's
guard gives the same lower bound and player two's guard gives the
complementary upper bound; uncollected weight is nonnegative. Hence this
finite horizon already gives the full-game value, so a minimax over
`4n` turns checks small cases exactly.

Collect before moving. For different starts, the midpoint tie belongs to
the first player in either left/right order. Identical starts require
the heavier-side formula, not a midpoint split. A zero-valued cell still
takes a move to cross; sharing a cell does not stop either player. Keep
the original player labels when the first start is to the right.

## Optimized solutions

All retained versions use the same proven optimal territories and equal-start rule above. C++ reads through a refillable four-KiB buffer, stores bounded values in a static uint16_t array, and accumulates the at-most-one-billion total in signed int. Its fixed array reserves the maximum length even for a shorter input. Go stores uint16 values and widens them to int64 before summation; a bufio digit parser replaces fmt.Fscan. Java uses char cells, signed-int sums and primitive buffered input/output instead of generic parsing. Bounds on values and total justify each narrowing.

Python and Rust build only prefix sums while reading, then evaluate the midpoint/equal-start formulas with a constant number of prefix lookups. The starts follow all values, so O(n) retained information is intentional. Rust stores u32 prefixes, uses getchar/putchar through its C entry point and widens output arithmetic to i64; all prefixes fit. Python reads bounded chunks and retains exact integer prefixes, with no full token list or separate values list. It flushes output before os._exit(0). This is O(n) storage, not constant-space streaming; no sequence is pregenerated.

C++, Go, Java and prefix Python have lower recorded time and memory than their readable counterparts. Prefix Rust has equal displayed time but lower recorded memory. Each optimized row therefore has a concrete measured benefit; these coarse measurements do not prove an asymptotic speedup. Readable direct-sum versions remain, and exact paired receipts are confined to the tables.

## Language notes

All five families have source-matched qualifying implementations under the shared [rating criteria](../../RATING_CRITERIA.md). Memory is excluded only strictly below1024KB; at or above the boundary both metrics are required. No historical rank or old receipt overrides the current tables.

Both direct summation and prefix construction take O(n) time and O(n) retained data. Read-all implementations additionally retain the input text/tokens; compact parsers bound their input buffers. Fixed-width score types and their safe bounds are described above. All-zero arrays finish with two zeros, midpoint ties belong to the first player in either orientation, and shared starts must include the starting value exactly once.

`tests/test_minimax.py` independently simulates alternating collect-before-move actions with a finite horizon of4n. It checks every start pair for three minimum-length arrays, including zero corridors and tied side totals, against the readable scoring function. Full compiler-version suites separately exercise all stored and generated maximum-size fixtures.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [2000_games.cpp](2000_games.cpp) | G++ 13.2 x64 | games | O(n) | AC | 0.031 s | 1224 KB | 11292433 |
| [2000_games.go](2000_games.go) | Go 1.14 x64 | games | O(n) | AC | 0.062 s | 2484 KB | 11292434 |
| [2000_games.java](2000_games.java) | Java 1.8 | games | O(n) | AC | 0.140 s | 1300 KB | 11307192 |
| [2000_games.py](2000_games.py) | Python 3.12 x64 | games | O(n) | AC | 0.125 s | 11780 KB | 11292435 |
| [2000_games.rs](2000_games.rs) | Rust 1.75 x64 | games | O(n) | AC | 0.046 s | 2916 KB | 11292437 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [2000_games_optimized.cpp](2000_games_optimized.cpp) | G++ 13.2 x64 | games | O(n) | AC | 0.015 s | 276 KB | 11307194 |
| [2000_games_optimized.go](2000_games_optimized.go) | Go 1.14 x64 | games | O(n) | AC | 0.031 s | 1232 KB | 11307195 |
| [2000_games_optimized.java](2000_games_optimized.java) | Java 1.8 | games | O(N) time; O(N) auxiliary space | AC | 0.109 s | 748 KB | 11327442 |
| [2000_prefix_sums_optimized.py](2000_prefix_sums_optimized.py) | Python 3.12 x64 | prefix_sums | O(n) | AC | 0.109 s | 6364 KB | 11341215 |
| [2000_prefix_sums_optimized.rs](2000_prefix_sums_optimized.rs) | Rust 1.75 x64 | prefix_sums | O(n) time; O(n) space | AC | 0.046 s | 456 KB | 11325507 |
