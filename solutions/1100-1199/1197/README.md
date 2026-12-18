# 1197. How many squares a lone knight attacks

[Timus 1197](https://acm.timus.ru/problem.aspx?space=1&num=1197) · difficulty 28 · implementation

Original problem: folklore, from the Fifth Team Programming Championship for Schoolchildren, March 2, 2002.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

A knight stands alone on a chessboard. For each of `N ≤ 64` given
squares, count how many squares of the board the knight attacks from
there.

Time limit: 1 second. Memory limit: 64 MB.

## Input

The first line contains N, 1 ≤ N ≤ 64. Each of the next N lines contains one square: a lowercase file letter a–h followed by a rank digit 1–8.

## Output

For each square, the number of attacked squares on its own line.

## Checking

Repository tests compare the answer tokens exactly, ignoring whitespace and line separators. Output still requires one count per query line; the token checker alone does not enforce that layout.

## Examples

### Example 1

Input:

```
4
b1
c2
h8
e5
```

Output:

```
3
6
2
8
```

## Solution

A knight has eight possible jumps, two squares one way and one square
across. Try all eight and count the ones that land on the board. `O(N)`.

Pitfalls:

- near an edge or a corner only some jumps stay on the board, so every
  jump needs both coordinates checked;
- the letter is the column and the digit the row, but the board is
  symmetric, so swapping them would not change the answer.

The answers were compared with a separately written solution on all 64
squares.

## Optimized solutions

**Java.** Java counts the same eight knight moves by factoring independent axis choices. Let oneX/twoX be the numbers of valid horizontal shifts of magnitude one/two, and define oneY/twoY similarly. The answer is `oneX * twoY + twoX * oneY`; the two move shapes are disjoint. This removes the jump loop and two-dimensional arrays, without a table of board answers. A 256-byte input buffer reads coordinates directly. Each answer is one digit, so the output array holds exactly 2*N bytes including newlines. Time O(N), answer storage O(N), otherwise fixed state. The readable move-enumeration bases remain.

The optimized C++ solution reads with `getchar` instead of `iostream` and counts the jumps without a table. A jump moves one coordinate by 1 and the other by 2, each in either direction, and the choices for the two coordinates are independent; so the count is `ways(x, 1) · ways(y, 2) + ways(x, 2) · ways(y, 1)`, where `ways(p, s)` says how many of `p - s` and `p + s` stay on the board.

## Language notes

The simple solutions enumerate the eight knight moves. Optimized Go reads each coordinate into a two-byte array and writes the counts as buffered bytes.

The readable basic implementations already provide source-verified qualifying coverage for Python; a separate fast file is not required for those families. The current solution tables retain each remaining implementation's own Accepted and paired measurements.

The basic and optimized Go timings in the tables are equal after applying the shared 0.015-second floor. The optimized receipt records lower memory, which supports its optimized role; the displayed sub-tick time alone does not demonstrate a speedup.

Paired table comparisons with the shared time floor: C++: equal comparison time and lower recorded memory; Java: lower recorded time and memory. These observations support the retained roles; specialized parsing/output adds implementation detail, and individual runs do not establish repeatable causal speedups.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|------------|
| [1197_implementation.cpp](1197_implementation.cpp) | G++ 13.2 x64 | implementation | O(N) | AC | 0.001 s | 396 KB | 11283494 |
| [1197_implementation.go](1197_implementation.go) | Go 1.14 x64 | implementation | O(N) | AC | 0.015 s | 1072 KB | 11283496 |
| [1197_implementation.java](1197_implementation.java) | Java 1.8 | implementation | O(N) | AC | 0.093 s | 1576 KB | 11283500 |
| [1197_implementation.py](1197_implementation.py) | Python 3.12 x64 | implementation | O(N) | AC | 0.046 s | 328 KB | 11283499 |
| [1197_implementation.rs](1197_implementation.rs) | Rust 1.75 x64 | implementation | O(N) | AC | 0.015 s | 216 KB | 11283504 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|------------|
| [1197_implementation_optimized.cpp](1197_implementation_optimized.cpp) | G++ 13.2 x64 | implementation | O(N) | AC | 0.001 s | 84 KB | 11303578 |
| [1197_implementation_optimized.java](1197_implementation_optimized.java) | Java 1.8 | implementation | O(N) time; O(N) answer space | AC | 0.078 s | 192 KB | 11327340 |
| [1197_implementation_optimized.go](1197_implementation_optimized.go) | Go 1.14 x64 | implementation | O(N) | AC | 0.001 s | 908 KB | 11301829 |
