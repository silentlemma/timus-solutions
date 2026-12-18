# 1124. Sorting coloured pieces back into their boxes with the fewest hand moves

[Timus 1124](https://acm.timus.ru/problem.aspx?space=1&num=1124) · difficulty 297 · dsu

Original problem by Stanislav Vasiliev, from the Sixth Ural State University Collegiate Programming Contest, October 21, 2001.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

There are `M` colours (`2 ≤ M ≤ 500`), `N` pieces of each (`2 ≤ N ≤ 50`)
and `M` boxes, box `i` meant for colour `i`; each box now holds `N`
pieces of arbitrary colours. One hand move either carries one piece from
the box where the hand is to another box (the hand ends there) or moves
the empty hand to another box. The hand may start at any box for free.
Find the fewest moves that put every piece in its own box.

Time limit: 0.25 seconds. Memory limit: 64 MB.

## Input

`M N`, then `M` lines of `N` colours: the pieces in each box.

## Output

The fewest hand moves.

## Checking

The output is compared token by token; extra whitespace does not matter.

## Examples

### Example 1

Input:

```
5 2
2 1
1 2
4 4
5 5
3 3
```

Output:

```
9
```

## Solution

Draw a directed edge from box `b` to box `c` for every piece of colour
`c` lying in box `b ≠ c`. Each misplaced piece needs at least one carrying
move, and each carrying move fixes at most one piece. Every box holds `N`
pieces and must end with `N`, so every box has as many edges in as out,
and every connected group of boxes has an Euler circuit: the hand can
follow it, carrying one piece along each edge and ending each carry where
the next one starts. Between two groups the hand needs one empty move.
So with `E` misplaced pieces in `G` groups the answer is `E + G − 1`, and
0 if nothing is misplaced. A disjoint-set union over the boxes finds the
groups. `O(M·N·log M) amortized`.

All five bases use path halving with arbitrary root links. Across
F=O(MN+M) operations its logarithmic bound is amortized, not a per-find
height guarantee; see [Tarjan–van Leeuwen](https://doi.org/10.1145/62.2160).
Thus O(MN log M) is justified without a size/rank heuristic. Root
deduplication adds O(M log M) for the C++ tree set or expected O(M)
for hash containers. DSU parents, touched flags and roots use O(M)
words; Python/Rust additionally retain I input bytes, and Python
keeps split tokens. No M-by-N piece matrix is retained.

Pitfalls:

- boxes that are already correct are not a group and need no visit;
- the first placement of the hand is free, hence the `− 1`;
- with no misplaced piece the answer is 0, not `−1`.

The formula was checked against a breadth-first search over the full
state (the contents of every box and the position of the hand) on 150
tiny mosaics; the large tests were checked against the formula computed
separately.

## Optimized solutions

`1124_dsu_optimized.java`. Preserve misplaced counts and arbitrary-link
path halving. Replace boxed HashSet roots with counted[] flags and
StreamTokenizer with a 1024-byte input reader. The same amortized
O(MN log M) DSU analysis applies; O(M²N) was a valid but looser
per-find upper bound. Storage is O(M) plus bounded token/input buffers.
Do not infer inverse-Ackermann time without a linking heuristic.

Optimized Go also replaces fmt.Fscan with bufio.Scanner/ScanWords and
strconv.Atoi; it formats the answer into a small byte array. Optimized
Rust parses from stdin.lock().bytes() instead of a retained input
String and prints one integer. These accompany their packed, active
union-by-size arrays; measurements do not isolate any single change.

Compared with `1124_dsu.java`: time 0.125 s → 0.093 s; memory 480 KB → 472 KB.

Go and Rust combine component membership, size and activation in one 16-bit array. Zero means untouched, a negative value marks a root and its component size, and a positive value points to a parent. Union by size with path halving maintains the number of active components as misplaced balls are read.

The accepted Rust 1.75 x64 run takes 0.046 s versus 0.015 s for the base and uses 196 KB versus 652 KB.

The source-bound cache confirms simple C++/Python/Rust and all three
optimized sources. Simple Java fails time; optimized Java covers it
by time only below 1 MiB. Simple Go passes both small-cohort metrics;
optimized Go passes its time-only comparison at 972 KB. Python simple
uses both ordinary metrics at 1860 KB. Keep teaching rows unstarred;
no duplicate optimized copies or blanket two-metric base claim is needed.

## Language notes

The 18 November 2026 notes describe a historical snapshot. Current
comparisons discard rival times below 0.015 s before cohort selection,
while our own smaller times are floored only for comparison. Paired
Accepted measurements remain raw. Use the shared current policy.

`1124_dsu_optimized.java`: time place 2/24, memory place 1/24 in this comparable sample.

Current admission uses the shared [rating criteria](../../RATING_CRITERIA.md):
ordinary top-ten/top-15% comparisons or the exact-compiler small-cohort
reference when applicable, with time only below 1 MiB. A 30% gain and a
separate first-place language target are not admission criteria. Keep
meaningful teaching versions without optimization-target stars.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1124_dsu.cpp](1124_dsu.cpp) | G++ 13.2 x64 | dsu | O(M·N·log M) amortized | AC | 0.015 s | 208 KB | 11279302 |
| [1124_dsu.go](1124_dsu.go) | Go 1.14 x64 | dsu | O(M·N·log M) amortized | AC | 0.046 s | 1520 KB | 11279303 |
| [1124_dsu.java](1124_dsu.java) | Java 1.8 | dsu | O(M·N·log M) amortized | AC | 0.125 s | 480 KB | 11279306 |
| [1124_dsu.py](1124_dsu.py) | Python 3.12 x64 | dsu | O(M·N·log M) amortized | AC | 0.078 s | 1860 KB | 11279305 |
| [1124_dsu.rs](1124_dsu.rs) | Rust 1.75 x64 | dsu | O(M·N·log M) amortized | AC | 0.015 s | 652 KB | 11279308 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1124_dsu_optimized.go](1124_dsu_optimized.go) | Go 1.14 x64 | dsu | O(M·N·α(M)) | AC | 0.031 s | 972 KB | 11311105 |
| [1124_dsu_optimized.rs](1124_dsu_optimized.rs) | Rust 1.75 x64 | dsu | O(M·N·α(M)) | AC | 0.046 s | 196 KB | 11310569 |
| [1124_dsu_optimized.java](1124_dsu_optimized.java) | Java 1.8 | dsu | O(M·N·log M) amortized | AC | 0.093 s | 472 KB | 11325122 |
