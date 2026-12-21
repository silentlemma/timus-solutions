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

The first line contains M and N. Each of the next M lines gives the N colours in one box as integers from 1 to M.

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

For each misplaced piece draw an edge from its box to the box of its colour. Let E count edges and G count weakly connected components with edges. Each box starts and ends with N pieces, so its indegree equals its outdegree. Each component therefore admits an Euler circuit. Follow these circuits, carrying one piece along every edge, with one empty move between consecutive circuits.

For a lower bound, count the final carry of each of the E misplaced pieces. The hand starts for free in at most one active component. On its first entry into each other original component, it must either move empty or bring a piece whose destination is outside that component. Indeed, every piece destined there started there and none has left before this first visit. That entry cannot be a final delivery. Hence G−1 additional moves are necessary, though they need not be empty. Test 04 allows five carries along 1→3→4→3→2→1, temporarily leaving a piece of colour 2 in box 3. The answer is E+G−1 if E>0 and zero otherwise. Use disjoint sets to count the components.

All five bases use path halving with arbitrary root links. Across
F=O(MN+M) operations its logarithmic bound is amortized, not a per-find
height guarantee; see [Tarjan–van Leeuwen](https://doi.org/10.1145/62.2160).
Thus O(MN log M) is justified without a size/rank heuristic. Root
deduplication adds O(M log M) for the C++ tree set or expected O(M)
for hash containers. DSU parents, touched flags and roots use O(M)
words; Python/Rust additionally retain I input bytes, and Python
keeps split tokens. No M-by-N piece matrix is retained.

For basic Go, Java, Python and Rust the overall O(MN log M) time is expected amortized. The DSU bound above holds independently of hashing. Deduplicating at most M roots takes expected O(M) time but can cost O(M²) with linear probes. Basic Python also inserts up to two box indices per misplaced piece into a set. That adds expected O(MN) time or conservatively O(M²N) with linear probes. For the other three hash-based versions the conservative total is O(MN log M + M²).

Pitfalls:

- boxes that are already correct are not a group and need no visit;
- the first placement of the hand is free, hence the `− 1`;
- with no misplaced piece the answer is 0, not `−1`.

The formula was checked against a breadth-first search over the full
state (the contents of every box and the position of the hand) on 150
tiny mosaics; the large tests were checked against the formula computed
separately.

## Optimized solutions

In Go a single signed 16-bit array tracks active components. Zero marks an untouched box, a negative entry stores the negated root size and a positive entry points to a parent. Activating a box increases the group count and merging two roots decreases it. Union by size and path halving give O(MN α(M)) amortized time with O(M) DSU storage.

Compared with the basic versions in the tables, the recorded runs show these differences. A single timing tick does not establish a repeatable speedup.

- **Go** — less time, less memory.
- **Java** — less time, less memory.

## Language notes

Go scans words and parses integers directly. Java uses a byte reader and flags for counted roots to avoid boxed keys. It retains arbitrary linking and path halving, so its amortized bound is O(MN log M). Both use bounded input buffers.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1124_dsu.cpp](1124_dsu.cpp) | G++ 13.2 x64 | dsu | O(M·N·log M) amortized | AC | 0.015 s | 208 KB | 11279302 |
| [1124_dsu.go](1124_dsu.go) | Go 1.14 x64 | dsu | O(M·N·log M) expected amortized | AC | 0.046 s | 1520 KB | 11279303 |
| [1124_dsu.java](1124_dsu.java) | Java 1.8 | dsu | O(M·N·log M) expected amortized | AC | 0.125 s | 480 KB | 11279306 |
| [1124_dsu.py](1124_dsu.py) | Python 3.12 x64 | dsu | O(M·N·log M) expected amortized | AC | 0.078 s | 1860 KB | 11279305 |
| [1124_dsu.rs](1124_dsu.rs) | Rust 1.75 x64 | dsu | O(M·N·log M) expected amortized | AC | 0.015 s | 652 KB | 11279308 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1124_dsu_optimized.go](1124_dsu_optimized.go) | Go 1.14 x64 | dsu | O(M·N·α(M)) | AC | 0.031 s | 972 KB | 11311105 |
| [1124_dsu_optimized.java](1124_dsu_optimized.java) | Java 1.8 | dsu | O(M·N·log M) amortized | AC | 0.093 s | 472 KB | 11325122 |
