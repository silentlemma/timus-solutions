# 1501. Sense of Beauty

[Timus 1501](https://acm.timus.ru/problem.aspx?space=1&num=1501) · difficulty 268 · dp

Original problem by Leonid Volkov and Stanislav Vasiliev, from the Yekaterinburg quarterfinal of the 31st ACM ICPC, 2006.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

Two source piles of N cards each (4 ≤ N ≤ 1000) contain N red and N black
cards in total. Two destination piles, one per colour, start empty. At each
step move the top card of either nonempty source pile to the destination
pile of its colour. The destination pile sizes must differ by at most one
after every move. Give a sequence of 2N source pile numbers (digits 1 and 2)
that moves all cards, or print "Impossible".

Time limit: 0.5 seconds. Memory limit: 64 MB.

## Input

N, then the two piles from top to bottom, 1 for red and 0 for black.

## Output

The 2N digits, or "Impossible". Any fitting order is accepted.

## Checking

The checker accepts the sole token `Impossible` exactly when the reference says no feasible order exists; it rejects that token when a solution exists. Otherwise it requires one token of exactly 2N digits 1/2, never takes a card from an exhausted source, consumes each source in order and keeps the red/black count difference at most one after every move. Any such witness is accepted; the reference move sequence need not match.

## Examples

### Example 1

Input:

```
5
10100
11010
```

Output:

```
1111122222
```

### Example 2

Input:

```
5
11100
11000
```

Output:

```
Impossible
```

## Solution

A moment is described by the numbers i and j of cards taken from the
two piles. With d = 2 · (red cards) − (cards) counted over each pile's
taken part, the red and black piles differ by d1[i] + d2[j], so the
state is allowed when that is −1, 0 or 1. A state is reachable when it
is allowed and the state above or to the left of it is reachable;
(0, 0) starts. If (N, N) is reachable, walk back from it, taking any
reachable predecessor, and read the moves backwards. `O(N²)`.

Auxiliary space differs by implementation. The native simple versions retain O(N²) reachability cells, O(N) balance prefixes and the O(N) output path. Python stores N+1 rows as arbitrary-precision bitsets; together with its balance masks their payload is O(N²) bits, plus O(N) objects/prefix entries and output, not O(N) total bytes. Big-integer operations are not constant-time for unbounded N; O(N²) remains a conservative bound. The divide-and-conquer native variants reuse two frontier arrays, balance arrays and an output path, linear in supported capacity, with O(log N) recursion frames. C++ and Go reserve space for up to 1000 cards per pile. Recursion retains only a split column before reusing the buffers, so there is no full matrix at every level. Total reconstruction work stays O(N²); full-input readers add I input bytes.

Pitfalls:

- the condition applies after every single move, not only at the end
  (test 02, gen4);
- many orders can be right, so the tests use a checker (all tests);
- with the 0.5-second limit the table of N² states must be cheap; the
  Python solution keeps each row as one integer mask and spreads
  reachability along runs of allowed states with one addition.

## Optimized solutions

Intersect the forward and backward frontiers on the middle row. A common column splits a valid path into two smaller rectangles. Recurse on both. With one row transition left, find a vertical edge joining the reachable intervals and fill the horizontal steps on either side.

Compared with the basic versions in the tables, the recorded runs show these differences. A single timing tick does not establish a repeatable speedup.

- **C++** — same time, less memory.
- **Go** — less time, less memory.

## Language notes

C++ and Go offer both reconstructions. Java and Rust retain the full grid. Python uses bitsets and propagates reachability with carries.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1501_dp.cpp](1501_dp.cpp) | G++ 13.2 x64 | dp | O(N^2) | AC | 0.015 s | 856 KB | 11287253 |
| [1501_dp.go](1501_dp.go) | Go 1.14 x64 | dp | O(N^2) | AC | 0.031 s | 2216 KB | 11287254 |
| [1501_dp.java](1501_dp.java) | Java 1.8 | dp | O(N^2) | AC | 0.109 s | 2704 KB | 11287256 |
| [1501_dp.py](1501_dp.py) | Python 3.12 x64 | dp | O(N^2) | AC | 0.093 s | 836 KB | 11287255 |
| [1501_dp.rs](1501_dp.rs) | Rust 1.75 x64 | dp | O(N^2) | AC | 0.031 s | 1164 KB | 11287257 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1501_dp_optimized.cpp](1501_dp_optimized.cpp) | G++ 13.2 x64 | dp | O(N^2) | AC | 0.015 s | 116 KB | 11309287 |
| [1501_dp_optimized.go](1501_dp_optimized.go) | Go 1.14 x64 | dp | O(N^2) | AC | 0.015 s | 916 KB | 11309289 |
