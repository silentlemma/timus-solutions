# 1156. Splitting 2N problems into two rounds with similar problems apart

[Timus 1156](https://acm.timus.ru/problem.aspx?space=1&num=1156) · difficulty 320 · graphs

Original problem by Evgeny Bryzgalov, from the Ural Team Programming Championship, Perm, April 2001, English round.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

`2N` problems, `1 ≤ N ≤ 50`, must be split into two rounds of `N` problems
each. `0 ≤ M ≤ 100` pairs of problems are similar and must not be in the same
round. Print the two rounds, or `IMPOSSIBLE`.

Time limit: 2 seconds. Memory limit: 64 MB.

## Input

The first line contains N and M (1 ≤ N ≤ 50, 0 ≤ M ≤ 100). Each of the next M lines gives the two problem numbers of a similar pair. Problems are numbered from 1 to 2N.

## Output

Two lines with the `N` problems of each round, or `IMPOSSIBLE`.

## Checking

Any valid split is accepted. The checker verifies that the two lines hold
`N` problems each and together all problems from 1 to `2N`, that no
similar pair shares a round, and that `IMPOSSIBLE` is printed only when no
split exists.

## Examples

### Example 1

Input:

```
3 4
1 2
2 3
3 4
5 6
```

Output:

```
1 3 5
2 4 6
```

## Solution

Join similar problems by edges. Within a connected component, the round
of one problem decides the rounds of all the others: neighbours alternate.
So every component must be two-coloured, and an odd cycle makes the
split impossible. A component with colour classes of sizes `a` and `b`
then gives either `a` or `b` problems to the first round, and problems
without any similar partner are components of size `(1, 0)`.

It remains to pick, for every component, which class goes to the first
round so that the first round has exactly `N` problems. This is a
subset-sum over the components: `reach[k]` holds the sizes the first `k`
components can give, and a walk back from `N` recovers the choice. There
are at most `2N = 100` components and sizes up to `N`, so the table is
tiny.

Let C<=2N be the component count. Adjacency, colours, members and
search stacks use O(N+M) words. Simple native reachability tables
keep (C+1)(N+1) cells for reconstruction; simple Python keeps up to
N+1 set entries for each of C+1 rows. Auxiliary storage is
O(N+M+CN), at most O(N²+M), not just the current row. Input retained
by Python/Rust adds I bytes. Only optimized C++ uses C+1 fixed-width reachability words and reserves space for 100 vertices and 200 directed edges. Rust uses dynamic adjacency lists and the full Boolean table. Bitmask Python keeps C+1
integers with at most 2N+1 bits each because it does not truncate
sums above N: O(CN) DP bits plus O(N+M) graph words. No recursive
search stack is used.

Pitfalls:

- colouring alone is not enough: the class sizes must also add up to `N`;
- a problem similar to itself makes the split impossible;
- a pair can be given twice;
- the rounds may be printed in any order of problems; here they are
  increasing.

The answers were checked by the checker on every test, and the
feasibility was compared with trying every choice of `N` problems on 200
random inputs with up to 14 problems.

## Optimized solutions

Store reachable sizes as bits. For a component with sides of sizes a and b, shift the previous row left by a and b and take the bitwise OR. Keep the rows so a reverse pass can choose a side whose predecessor bit is set.

Compared with the basic versions in the tables, the recorded runs show these differences. A single timing tick does not establish a repeatable speedup.

- **C++** — the recorded times tie only after applying the historical 0.015 s comparison floor. The optimized run uses less memory. The tables retain the original measurements.
- **Python** — same time, less memory.

## Language notes

Basic C++ uses a vector of neighbors per vertex and a table of reachable sizes. Optimized C++ stores adjacency lists in flat arrays and represents each row by a 64-bit word because the target is at most 50. Basic Python stores reachable sizes in sets. Optimized Python uses arbitrary-width integers as bit sets and sorts the chosen vertices before printing.
## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1156_graphs.cpp](1156_graphs.cpp) | G++ 13.2 x64 | graphs | O(N·(N + M)) | AC | 0.001 s | 224 KB | 11281228 |
| [1156_graphs.go](1156_graphs.go) | Go 1.14 x64 | graphs | O(N·(N + M)) | AC | 0.015 s | 1136 KB | 11281244 |
| [1156_graphs.java](1156_graphs.java) | Java 1.8 | graphs | O(N·(N + M)) | AC | 0.093 s | 616 KB | 11281275 |
| [1156_graphs.py](1156_graphs.py) | Python 3.12 x64 | graphs | O(N·(N + M)) | AC | 0.078 s | 892 KB | 11281259 |
| [1156_graphs.rs](1156_graphs.rs) | Rust 1.75 x64 | graphs | O(N·(N + M)) | AC | 0.015 s | 244 KB | 11281295 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1156_graphs_optimized.cpp](1156_graphs_optimized.cpp) | G++ 13.2 x64 | graphs | O(N + M), N ≤ 50 | AC | 0.015 s | 112 KB | 11310650 |
| [1156_graphs_bitmask_optimized.py](1156_graphs_bitmask_optimized.py) | Python 3.12 x64 | graphs, bitmask | O(N + M + N²) | AC | 0.078 s | 776 KB | 11344106 |
