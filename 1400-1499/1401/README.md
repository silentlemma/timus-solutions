# 1401. Tiling a power-of-two board around one missing cell

[Timus 1401](https://acm.timus.ru/problem.aspx?space=1&num=1401) · difficulty 159 · constructive

Original problem by Alex Samsonov, from the Twelfth Team Programming Championship for Schoolchildren of the Sverdlovsk Region, October 15, 2005.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

Tile a 2ⁿ × 2ⁿ board, 1 ≤ n ≤ 9, with one cell removed by L-shaped
pieces of three cells. Print the board with 0 on the removed cell and
the number of the piece on every other cell, pieces numbered from 1 to
(4ⁿ − 1) / 3, or -1 if there is no tiling.

Time limit: 2 seconds. Memory limit: 64 MB.

## Input

n, then the row x and the column y of the removed cell,
1 ≤ x, y ≤ 2ⁿ; the top-left cell is (1, 1).

## Output

2ⁿ lines of 2ⁿ numbers. Any tiling is accepted.

## Checking

The semantic checker reads exactly 4ⁿ integer tokens in row-major order, ignoring whitespace. Only the removed cell is 0; each label 1..(4ⁿ−1)/3 occurs exactly three times and its cells form an L in a 2×2 square. Label permutations and other valid tilings are accepted. A tiling always exists, so −1 is rejected.

## Examples

### Example 1

Input:

```
2
2 3
```

Output:

```
2 2 3 3
2 1 0 3
4 1 1 5
4 4 5 5
```

## Solution

Split the board into four equal quadrants. Exactly one contains the original or inherited hole. Place one L-tromino at the centre, covering one central cell in each of the other three quadrants. Each quadrant now has exactly one unavailable cell. Repeating this construction reaches single cells in the stack versions, or two-by-two squares in recursive versions. This proves that every permitted board is tileable and the removed cell alone remains zero.

Each placed piece receives a fresh label. At most (4^9−1)/3=87381 labels are needed, so sixteen bits alone are insufficient. The explicit depth-first stack contains O(n) pending quadrants, not a breadth-first layer. Board work and storage are O(4^n); at n≤9 each printed integer has at most five digits, so text formatting has the same bound on this fixed domain. Unbounded label-width analysis would additionally count decimal digits.

## Optimized solutions

C++ keeps each board label as a low sixteen-bit part and a high eight-bit part. Its statically allocated maximum board occupies 768 KiB even for small n; recursive calls have depth O(n). A fixed sixteen-KiB output buffer emits decimal chunks instead of retaining the entire formatted board. Java also recurses, uses StreamTokenizer instead of Scanner, and reuses a StringBuilder for one row through BufferedWriter. Reverse quadrant order preserves the readable stack traversal's labels, although the checker accepts any valid numbering.

Go retains the explicit stack but replaces native int cells with int32 and reuses a byte slice with strconv.AppendInt. Rust uses a flat u32 board and recursion with a direct two-by-two base case. It formats decimal digits into a fixed sixteen-KiB byte buffer and writes chunks through locked stdout, avoiding generic per-cell formatting and a full output String. Python uses four-byte array("I") cells on the judge platform and a direct two-by-two recursion base case, formats one row at a time, flushes stdout and then exits through os._exit(0). It computes every label at runtime; no pregenerated answer data are used.

The recorded C++ and Go pairs have equal displayed time and lower memory than their readable bases; Java and Python improve both recorded metrics. Rust has equal displayed time and lower recorded memory than its readable base. Readable versions are retained; all exact compiler, time, memory and submission pairs appear only in the tables.

## Language notes

The shared [rating criteria](../../RATING_CRITERIA.md) assess actual source-matched receipts; memory is omitted only strictly below 1024 KB. Qualification does not require the readable version to meet the optimized target. The readable Rust implementation exceeds its memory target, so a qualifying compact implementation is necessary.

Readable C++, Java, Python and Rust retain full decimal output; readable Go streams it. All implementations retain the board. Recursive Java/Python retain at most one formatted row, optimized Rust emits bounded chunks, and optimized C++ uses bounded output chunks. At fixed n≤9 total auxiliary storage is O(4^n), with O(n) traversal state. The C++ maximum board allocation is fixed at 512 by 512 rather than proportional to the actual small board. No solution assumes a unique tiling.

`tests/test_checker.py` exercises independently searched small exact-cover tilings, valid relabelling and malformed outputs. Complete language suites also cover every supplied generated large-board case.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1401_constructive.cpp](1401_constructive.cpp) | G++ 13.2 x64 | constructive | O(4^n) | AC | 0.031 s | 3760 KB | 11286021 |
| [1401_constructive.go](1401_constructive.go) | Go 1.14 x64 | constructive | O(4^n) | AC | 0.031 s | 4732 KB | 11286022 |
| [1401_constructive.java](1401_constructive.java) | Java 1.8 | constructive | O(4^n) | AC | 0.203 s | 13044 KB | 11286024 |
| [1401_constructive.py](1401_constructive.py) | Python 3.12 x64 | constructive | O(4^n) | AC | 0.375 s | 10628 KB | 11286023 |
| [1401_constructive.rs](1401_constructive.rs) | Rust 1.75 x64 | constructive | O(4^n) | AC | 0.031 s | 4276 KB | 11286025 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1401_constructive_optimized.cpp](1401_constructive_optimized.cpp) | G++ 13.2 x64 | constructive | O(4^n) | AC | 0.031 s | 888 KB | 11326640 |
| [1401_constructive_optimized.go](1401_constructive_optimized.go) | Go 1.14 x64 | constructive | O(4^n) | AC | 0.031 s | 2136 KB | 11305934 |
| [1401_constructive_optimized.java](1401_constructive_optimized.java) | Java 1.8 | constructive | O(4^n) | AC | 0.125 s | 5600 KB | 11305935 |
| [1401_constructive_optimized.py](1401_constructive_optimized.py) | Python 3.12 x64 | constructive | O(4^n) board work/storage; O(n) recursion | AC | 0.218 s | 2016 KB | 11341192 |
| [1401_constructive_optimized.rs](1401_constructive_optimized.rs) | Rust 1.75 x64 | constructive | O(4^n) | AC | 0.031 s | 1092 KB | 11341148 |
