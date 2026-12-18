# 1298. Cover Every Square by Knight Moves

[Timus 1298](https://acm.timus.ru/problem.aspx?space=1&num=1298) · difficulty 234 · backtracking

Original problem: folklore (prepared by Den Raskovalov), from the Ninth Open Team Programming Contest for Schoolchildren, March 13, 2004.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

On an N × N board (1 ≤ N ≤ 8), find a knight's tour: a path of knight
moves that visits every square exactly once. Print the squares in
order, as a letter for the column and a number for the row, or
`IMPOSSIBLE` if there is no tour.

Time limit: 1 second. Memory limit: 64 MB.

## Input

The number N.

## Output

N² squares, one per line, or `IMPOSSIBLE`.

## Checking

The expected answer identifies impossible sizes. Otherwise the checker requires N² lines with one distinct board coordinate each and checks every consecutive knight move. The fixtures cover all sizes from 1 to 8.

## Examples

### Example 1

Input:

```
2
```

Output:

```
IMPOSSIBLE
```

### Example 2

Input:

```
6
```

Output:

```
a1
b3
a5
c6
e5
f3
e1
c2
a3
b1
d2
f1
e3
f5
d4
e6
f4
e2
c1
a2
b4
a6
c5
d3
f2
d1
b2
c4
d6
b5
c3
e4
f6
d5
b6
a4
```

## Solution

View each board square as a vertex, with edges for legal knight moves.
Let `V=N²`. The simple versions perform depth-first backtracking from every
starting square. Mark the current square, append it to the path, and try
every unvisited neighbor; undo the mark and append when that branch fails.
A path of V vertices is a tour. If every branch from every start fails,
there is no tour. This proves completeness independently of the move order.

Warnsdorff's rule tries neighbors with fewer currently free onward moves
first. It changes only the order: no branch is omitted. It often finds
a witness quickly, but is not a polynomial-time guarantee. A coarse
worst-case bound is `O(V·8^V)` time and `O(V)` storage, since each square
has at most eight neighbors and recursion depth is at most V. The entire
allowed range is small (`V≤64`) and is checked explicitly below.

N=1 has the one-square tour a1. N=2,3,4 have no tour; plain exhaustive
search proves their impossibility. For N=5,6,7,8, actual output supplies
a full tour. A tour need not be closed and may start at any square.
Do not treat the heuristic's empirical behavior as an asymptotic proof.

## Optimized solutions

Java and Python represent unvisited squares and moves by bit masks. Reflections and transposition preserve knight moves, so only one starting square per symmetry class is needed. With two or more unvisited squares, an isolated square in their induced graph makes a continuation impossible. A single square is exempt. Even with pruning, a conservative time bound is O(V²·8^V), with O(V) bounded words for V ≤ 64.

## Language notes

Optimized Go skips sizes 2 through 4, ruled out by exhaustive search. Otherwise it tries starts until success, using fixed move arrays, stable insertion sorting and buffered byte I/O to cut allocations. Optimized Java updates degrees and the isolated mask incrementally and restores them on backtracking. It uses all 64 bits of a long for N = 8. Optimized Python uses integer masks. The recorded Go run uses less memory, Java improves time and memory, and Python trades a little more memory for lower time.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1298_backtracking.cpp](1298_backtracking.cpp) | G++ 13.2 x64 | backtracking | O(V·8^V) | AC | 0.015 s | 216 KB | 11284706 |
| [1298_backtracking.go](1298_backtracking.go) | Go 1.14 x64 | backtracking | O(V·8^V) | AC | 0.015 s | 4468 KB | 11284709 |
| [1298_backtracking.java](1298_backtracking.java) | Java 1.8 | backtracking | O(V·8^V) | AC | 0.156 s | 7116 KB | 11284720 |
| [1298_backtracking.py](1298_backtracking.py) | Python 3.12 x64 | backtracking | O(V·8^V) | AC | 0.171 s | 544 KB | 11284718 |
| [1298_backtracking.rs](1298_backtracking.rs) | Rust 1.75 x64 | backtracking | O(V·8^V) | AC | 0.015 s | 244 KB | 11284723 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1298_backtracking_optimized.py](1298_backtracking_optimized.py) | Python 3.12 x64 | backtracking | O(V²·8^V) | AC | 0.062 s | 636 KB | 11308531 |
| [1298_backtracking_optimized.java](1298_backtracking_optimized.java) | Java 1.8 | backtracking | O(V²·8^V) time; O(V) bounded words | AC | 0.078 s | 420 KB | 11341971 |
| [1298_backtracking_parsing_optimized.go](1298_backtracking_parsing_optimized.go) | Go 1.14 x64 | backtracking, parsing | O(V·8^V) | AC | 0.015 s | 804 KB | 11341970 |
