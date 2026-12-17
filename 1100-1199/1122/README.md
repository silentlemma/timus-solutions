# 1122. The fewest moves that turn a 4 × 4 board to one colour

[Timus 1122](https://acm.timus.ru/problem.aspx?space=1&num=1122) · difficulty 251 · bitmask

Original problem by Leonid Volkov, Oleg Kats and Alexander Somov, from the USU Open Collegiate Programming Contest, October 2001, Junior Session.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

A `4 × 4` board holds two-sided counters, white (`W`) or black (`B`) side
up. A move picks a cell and flips the counters marked by a fixed `3 × 3`
pattern centred on it; the pattern may be anything, need not be symmetric,
and the parts that fall outside the board are ignored. Find the fewest
moves that make all 16 counters show the same colour, or print
`Impossible`.

Time limit: 1 second. Memory limit: 64 MB.

## Input

Four lines of the board, then three lines of the pattern (`1` flips,
`0` does not).

## Output

The fewest moves, or `Impossible`.

## Checking

The output is compared token by token; extra whitespace does not matter.

## Examples

### Example 1

Input:

```
BBWW
BWWW
WWBW
WWWB
100
011
010
```

Output:

```
2
```

## Solution

As bit masks, a move XORs the board with a fixed mask for its cell. XOR is
commutative and a move repeated in the same cell cancels itself, so any
sequence of moves is equivalent to a set of cells, each used once. There
are only `2^16` sets: compute the combined flip of every set from the set
without its lowest cell, `flips[s] = flips[s − lowest] ^ move[lowest]`,
and keep the smallest set whose flip equals the board (all white) or the
board with every bit inverted (all black). `O(2^16)`.

The exhaustive bases retain one flip effect for each of 2^16 subsets
and 16 move masks: O(2^16) auxiliary words. This table is required even
though subsets are scanned in order. Input is only seven fixed short
lines and output is one bounded token. Meet-in-the-middle retains at
most 2^8 cheapest left effects, scanning right effects in Gray order
with scalar state: O(2^8) entries plus the 16 move masks, including hash
container overhead. The fixed 4x4 board is the reason these bounds
are numerically constant.

Pitfalls:

- either colour is a valid goal, so both targets must be tried;
- the pattern is centred on the chosen cell. Only marked positions outside the board are lost. A centre-only pattern flips one counter even at a corner (test 05).
- a pattern with only its top left corner marked can never reach the last row or column. If those cells have different colours the board cannot become uniform.

## Optimized solutions

Split the 16 moves into two groups of eight. Enumerate each half in Gray
order, so one changed move updates its XOR effect. For every effect in the
left half, retain the fewest moves that produce it. For a right-half effect
`r` and target `t`, look up `t XOR r` on the left, trying both final colours.
Every subset has exactly one such split; keeping only the cheapest left
representation cannot discard an optimal answer, even when a pattern has
dependent moves. There are two lists of `2^8` subsets instead of `2^16`.
With hash tables, expected time and space are `O(2^8)`; hash-table worst-case
time can be quadratic in the number of entries.

## Language notes

All five bases enumerate the 2^16 subsets; Python uses bit_length
and bin(...).count("1"). All five fast variants retain a left-effect
hash map and probe it while scanning the right half, rather than
retaining two complete tables. Java also replaces the base Scanner
with its own 4096-byte reader; its difference includes I/O as well
as the changed search algorithm.

Small timing differences may vary by one judge tick.

In the recorded runs the optimized versions compared with their basic counterparts as follows.

- C++, Java — lower memory at the same time.
- Go, Python, Rust — lower time and memory.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1122_bitmask.cpp](1122_bitmask.cpp) | G++ 13.2 x64 | bitmask | O(2^16) | AC | 0.015 s | 428 KB | 11279286 |
| [1122_bitmask.go](1122_bitmask.go) | Go 1.14 x64 | bitmask | O(2^16) | AC | 0.031 s | 1608 KB | 11279289 |
| [1122_bitmask.java](1122_bitmask.java) | Java 1.8 | bitmask | O(2^16) | AC | 0.109 s | 1852 KB | 11279292 |
| [1122_bitmask.py](1122_bitmask.py) | Python 3.12 x64 | bitmask | O(2^16) | AC | 0.109 s | 3192 KB | 11279291 |
| [1122_bitmask.rs](1122_bitmask.rs) | Rust 1.75 x64 | bitmask | O(2^16) | AC | 0.031 s | 736 KB | 11279293 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1122_bitmask_meet_in_middle_optimized.cpp](1122_bitmask_meet_in_middle_optimized.cpp) | G++ 13.2 x64 | bitmask, meet_in_middle | O(2^8) expected | AC | 0.015 s | 184 KB | 11342582 |
| [1122_bitmask_meet_in_middle_optimized.go](1122_bitmask_meet_in_middle_optimized.go) | Go 1.14 x64 | bitmask, meet_in_middle | O(2^8) expected | AC | 0.015 s | 1220 KB | 11342584 |
| [1122_bitmask_meet_in_middle_optimized.java](1122_bitmask_meet_in_middle_optimized.java) | Java 1.8 | bitmask, meet_in_middle | O(2^8) expected | AC | 0.109 s | 500 KB | 11342586 |
| [1122_bitmask_meet_in_middle_optimized.py](1122_bitmask_meet_in_middle_optimized.py) | Python 3.12 x64 | bitmask, meet_in_middle | O(2^8) expected | AC | 0.093 s | 664 KB | 11342588 |
| [1122_bitmask_meet_in_middle_optimized.rs](1122_bitmask_meet_in_middle_optimized.rs) | Rust 1.75 x64 | bitmask, meet_in_middle | O(2^8) expected | AC | 0.015 s | 424 KB | 11342608 |
