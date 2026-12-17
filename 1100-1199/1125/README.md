# 1125. Undoing colour flips at integer distances on a grid

[Timus 1125](https://acm.timus.ru/problem.aspx?space=1&num=1125) · difficulty 236 · bitmask

Original problem by Dmitry Filimonenkov, from the Sixth Ural State University Collegiate Programming Contest, October 21, 2001.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

A field of `M × N` unit cells (`0 ≤ M, N ≤ 50`) is coloured black (`B`)
and white (`W`). Every time a cell is visited, every cell whose centre is
an integer distance from its centre changes colour, the visited cell
itself included (distance 0). Given the final colours and how many times
each cell was visited (up to `2·10^9`), print the initial colours.

Time limit: 0.25 seconds. Memory limit: 64 MB.

## Input

`M N`, then `M` lines of the final colours, then `M` lines of `N` visit
counts.

## Output

`M` lines of the initial colours.

## Checking

The local checker compares the M rows after trimming each row. For M > 0 and N = 0 it requires exactly M empty lines after newline normalization. For M = 0 it accepts empty or whitespace-only output.

## Examples

### Example 1

Input:

```
4 5
BWWBW
WBBWB
BBWWW
WBWBW
1999999999 2 0 8 2000000000
0 4 6 0 2
2 0 0 4 0
0 0 2 8 0
```

Output:

```
WBBWB
BBBWB
WBWWW
BBWBB
```

## Solution

The preferred teaching algorithm directly simulates the changes.
A flip is XOR with one: two flips cancel and visit order is irrelevant,
so use only the parity of each visit count. Generate every signed offset
`(dr,dc)` within the field's possible displacement range whose squared
length is a perfect square, including `(0,0)`. For each odd-visited source
cell, toggle every in-bounds target at one of these offsets.

Every qualifying source-target pair has exactly one such displacement,
so its parity contribution is counted once. Changing the final colours
by these same flips recovers the initial colours, because a flip is its
own inverse. There are `K≤405` offsets for sides at most 50. Generation
takes `O((M+N)²)` elementary tests and simulation `O(MNK)` time;
storage is `O(1+M+MN+K)`. These five implementations use ordinary cells and
coordinate loops, with no row-bitmask shifts, and each has its own Accepted.

## Optimized solutions

A colour flip is XOR with one, so the order of visits does not matter:
two flips cancel. Keep only each visit count modulo two. If `R[r]` is the
bit mask of odd visits in row `r`, the parity affecting an entire target
row is the XOR of shifted source rows for every offset `(dr,dc)` with
`dr²+dc²` a perfect square. Clip to the lowest `N` bits. Each source-target
pair appears exactly once, and reversing a flip is the same operation,
so XORing this parity into the final colours restores the initial field.

For K signed offsets, applying a shifted row at a time takes O(1+M+N+MN+MK) mask operations. C++ and Python group the axes. XOR the column parities with a full row if the row parity is odd, then XOR the original row to count the origin once. Each positive pair contributes both shifts of the XOR of the two source rows, with missing rows zero. For P positive pairs this costs O(1+M+N+MN+MP) mask operations and O(MN+M+N+P) storage plus fixed tables. Python shifts may span several limbs.

The bounds include setup and row separators. If N = 0, even an empty board still requires M newline characters. With M = 0 there are no rows to print.

## Language notes

Each language has a simulation and a basic mask solution with O(MN+M+K) storage for the latter. Optimized Rust scans pairs of rows and tests horizontal shifts in a square table. With fixed side capacity S = 50 it uses O(M²N+S²) time and O(S²) storage. More distance checks avoid the offset list. Each row fits in a u64. The recorded Rust run uses less memory than both bases. Grouping signs also reduces memory against the basic masks in C++ and Python. The two Python mask runs tie on time.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1125_simulation.cpp](1125_simulation.cpp) | G++ 13.2 x64 | simulation | O(MNK+(M+N)²), K ≤ 405 | AC | 0.001 s | 136 KB | 11308651 |
| [1125_simulation.go](1125_simulation.go) | Go 1.14 x64 | simulation | O(MNK+(M+N)²), K ≤ 405 | AC | 0.015 s | 1144 KB | 11308665 |
| [1125_simulation.java](1125_simulation.java) | Java 1.8 | simulation | O(MNK+(M+N)²), K ≤ 405 | AC | 0.093 s | 536 KB | 11308659 |
| [1125_simulation.py](1125_simulation.py) | Python 3.12 x64 | simulation | O(MNK+(M+N)²), K ≤ 405 | AC | 0.093 s | 564 KB | 11308679 |
| [1125_simulation.rs](1125_simulation.rs) | Rust 1.75 x64 | simulation | O(MNK+(M+N)²), K ≤ 405 | AC | 0.015 s | 200 KB | 11308669 |
| [1125_bitmask.cpp](1125_bitmask.cpp) | G++ 13.2 x64 | bitmask | O(1+M+N+MN+MK), K ≤ 405 | AC | 0.001 s | 456 KB | 11279311 |
| [1125_bitmask.go](1125_bitmask.go) | Go 1.14 x64 | bitmask | O(1+M+N+MN+MK), K ≤ 405 | AC | 0.031 s | 1092 KB | 11279315 |
| [1125_bitmask.java](1125_bitmask.java) | Java 1.8 | bitmask | O(1+M+N+MN+MK), K ≤ 405 | AC | 0.078 s | 968 KB | 11279320 |
| [1125_bitmask.rs](1125_bitmask.rs) | Rust 1.75 x64 | bitmask | O(1+M+N+MN+MK), K ≤ 405 | AC | 0.015 s | 240 KB | 11279322 |
| [1125_bitmask.py](1125_bitmask.py) | Python 3.12 x64 | bitmask | O(1+M+N+MN+MK), K ≤ 405 | AC | 0.046 s | 900 KB | 11279316 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1125_bitmask_optimized.py](1125_bitmask_optimized.py) | Python 3.12 x64 | bitmask | O(1+M+N+MN+MP), P ≤ 52 | AC | 0.046 s | 580 KB | 11308647 |
| [1125_bitmask_optimized.cpp](1125_bitmask_optimized.cpp) | G++ 13.2 x64 | bitmask | O(1+M+N+MN+MP), P ≤ 52 | AC | 0.001 s | 132 KB | 11308644 |
| [1125_bitmask_optimized.rs](1125_bitmask_optimized.rs) | Rust 1.75 x64 | bitmask | O(M²N+S²) time; O(S²) space | AC | 0.001 s | 52 KB | 11325540 |
