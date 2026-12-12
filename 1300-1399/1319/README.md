# 1319. Numbering Diagonal Cells

[Timus 1319](https://acm.timus.ru/problem.aspx?space=1&num=1319) · difficulty 39 · implementation, math

Original problem by Stanislav Vasiliev, from the Eighth Ural Team Student Programming Championship, Yekaterinburg, March 11–16, 2004.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

A hotel's mail rack is an N × N block of cells (1 ≤ N ≤ 100), numbered
along diagonals: number 1 is in the top right corner, each diagonal goes
from top to bottom, and the diagonals follow one another towards the
bottom left corner, where N² stands. Print the numbered table.

Time limit: 1 second. Memory limit: 64 MB.

## Input

One integer N, 1 ≤ N ≤ 100.

## Output

N lines of N numbers separated by spaces.

## Checking

Token comparison (`judging: tokens` in `tests/tests.json`): exactly N²
numbers in row-major order; whitespace around/between tokens does not
affect comparison. The requested layout is N rows of N entries.

## Examples

### Example 1

Input:

```
4
```

Output:

```
7 4 2 1
11 8 5 3
14 12 9 6
16 15 13 10
```

## Solution

The cells of one diagonal have the same difference column − row. Going
through that difference from N − 1 down to −(N − 1), and through the
rows of each diagonal from the top, gives the cells in numbering order.
`O(N²)`.

The five matrix-traversal implementations retain an `O(N²)` integer matrix. Let I be input
bytes, H the input line, Z the full formatted output, L the longest
formatted row and B bounded I/O storage. C++ and Go stream output:
`O(N²+B)` space. Java retains its full StringBuilder, with input
machinery conservatively bounded by I: `O(N²+Z+I+B)`. Matrix-traversal Python
joins the full output and reads one line: `O(N²+Z+H+B)`; simple Rust
retains full input/output and temporary row strings: `O(N²+I+Z+B)`.
Formula C++ uses `O(B)` space, and formula Rust also uses `O(B)`
including its 1024-byte writer. Formula Java keeps one reusable row
builder: `O(L+B)`. Formula Python reads the whole integer input while
converting N, then builds N strings and a joined row at a time:
peak `O(I+N+L+B)`. Thus under ordinary bounded-width input/output,
matrix-traversal space is `O(N²)`, formula C++/Rust `O(1)`, Java/Python `O(N)`.
Arithmetic takes `O(N²)` time; actual byte processing adds `O(I+Z)`.

Pitfalls:

- the first diagonal is the single top right cell, not the main
  diagonal (test 01);
- N = 1 is a single cell with 1 (test 02).

## Optimized solutions

**Formula** (C++, Java, Rust). Compute each cell directly from zero-based row r and column c, without storing the matrix. Its diagonal has `len=N-|c-r|` cells. For `c>=r`, preceding diagonals contain `len*(len-1)/2` cells and the cell is at offset r, so its value is `len*(len-1)/2+r+1`. For `c<r`, counting backwards from the last cell gives `N*N-len*(len+1)/2+c+1`. These formulas enumerate the same diagonals as the teaching traversal. Java and Rust also parse N byte by byte.

The Python formula version also computes each cell directly and prints one completed row at a time. It builds the strings for the current row and their joined output, rather than storing the full matrix. The detailed space bounds above include this row storage and input conversion.

Using zero-based indices, an independent traversal starts down-right rays at top-edge columns N−1 through 0, then left-edge rows 1 through N−1. The left-edge pass excludes (0,0), already visited by the top-edge pass. For every N from 1 through 100 it visits every cell exactly once, assigning all values 1..N². Both actual Python entry points were run for every such N and their complete matrices compared with this ray oracle. The twelve stored expected matrices were also checked against it. All implementations additionally pass the manifest tests, including the two seeded generated cases checked against the C++ reference.

Recorded comparisons: C++: equal time with less memory; Java: lower time and memory; Rust: equal time with less memory. These are paired judge observations, not a portable speed guarantee.

## Language notes

- The five matrix-traversal implementations fill the matrix before printing it. The basic Python formula alternative computes and prints one row at a time, retaining `Θ(N)` auxiliary space under the stated bounds.

Current table roles follow the [implementation policy](../../IMPLEMENTATION_POLICY.md). The basic table preserves readable solutions and useful different algorithms; a qualifying basic already closes its language. Separate optimized rows are selected by recorded time first and lower memory at equal time. Historical tuning names do not override the table roles.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1319_implementation.cpp](1319_implementation.cpp) | G++ 13.2 x64 | implementation | O(N^2) | AC | 0.015 s | 244 KB | 11284938 |
| [1319_implementation.go](1319_implementation.go) | Go 1.14 x64 | implementation | O(N^2) | AC | 0.001 s | 1188 KB | 11284939 |
| [1319_implementation.java](1319_implementation.java) | Java 1.8 | implementation | O(N^2) | AC | 0.093 s | 2008 KB | 11284941 |
| [1319_implementation.py](1319_implementation.py) | Python 3.12 x64 | implementation | O(N^2) | AC | 0.046 s | 888 KB | 11284940 |
| [1319_implementation.rs](1319_implementation.rs) | Rust 1.75 x64 | implementation | O(N^2) | AC | 0.001 s | 364 KB | 11284942 |
| [1319_math.py](1319_math.py) | Python 3.12 x64 | math | O(N^2) | AC | 0.078 s | 296 KB | 11303740 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1319_math_optimized.cpp](1319_math_optimized.cpp) | G++ 13.2 x64 | math | O(N^2) | AC | 0.001 s | 124 KB | 11303594 |
| [1319_math_optimized.java](1319_math_optimized.java) | Java 1.8 | math | O(N^2) | AC | 0.062 s | 508 KB | 11303596 |
| [1319_math_optimized.rs](1319_math_optimized.rs) | Rust 1.75 x64 | math | O(N^2) | AC | 0.001 s | 200 KB | 11303597 |
