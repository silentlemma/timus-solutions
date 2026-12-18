# 1878. Align four layers in the fewest quarter turns

[Timus 1878](https://acm.timus.ru/problem.aspx?space=1&num=1878) · difficulty 219 · implementation

Original problem by Denis Mukhametianov, from the Ural Regional Team Programming Contest 2011.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

A puzzle is made of four transparent 4 × 4 layers on a common axis.
Each layer has four coloured squares, one of each of four colours,
placed so that a quarter turn of the layer moves each of them into the
next quadrant. Each layer's four squares form an orbit under this turn,
and all layers have the same clockwise cyclic colour order, up to
rotation, as in the [original layer diagram](https://acm.timus.ru/image/get.aspx/a394d0eb-f9d5-4bc2-846a-74ef972e9e4b).
Seen from above the layers fill the 4 × 4 grid. The
puzzle is solved when every 2 × 2 quadrant has a single colour. One
move turns one layer by 90° either way. Given the view from above, find
the fewest moves that solve the puzzle.

Time limit: 0.5 seconds. Memory limit: 64 MB.

## Input

Four lines, each containing four integers 1..4, describe the top view of the physical puzzle. Different numbers denote different colours; the numbering need not identify any particular named colour. The orbit and shared cyclic-order constraints come from the layer diagram, so arbitrary arrays of 16 colour labels are not additional valid puzzle states.

## Output

The least number of moves.

## Checking

The manifest uses token comparison. The output must match the single expected integer token. Whitespace may vary. Extra tokens and leading zeroes change the answer.

A separate unit test starts breadth-first search from every solved board. Each edge rotates one four-cell layer by 90° in either direction. The test verifies the stored answers, checks that each generated board is reachable and compares both Python solutions with the shortest distances on all 1536 boards. The main test runner uses the C++ reference for generated inputs.

## Examples

### Example 1

Input:

```
1 1 1 2
3 4 3 2
3 2 1 2
3 4 4 4
```

Output:

```
3
```

## Solution

All layers share the same cyclic colour order, so aligning their colour 1
squares also aligns every other colour. Every layer has exactly one square
of colour 1, and that square tells
the layer's orientation: its quadrant. Number the quadrants in the
order a quarter turn moves a square through them (top left, top right,
bottom right, bottom left). The puzzle is solved when all four colour 1
squares are in the same quadrant t. A layer whose square is in quadrant
p then needs min(d, 4 − d) moves, where d = (p − t) mod 4. Try all four
t and take the cheapest. `O(1)`.

Our own example has colour 1 counts a,b,c,d=(2,1,0,1) in row-major quadrants. Top-left and top-right targets each cost 3 moves; the two bottom targets each cost 5. Hence the optimum is 3, with a tie between two solved orientations.

Pitfalls:

- aligning colour 1 relies on the shared cyclic colour order (as in test
  01); having each colour once per layer alone is not enough;
- the solved state may have colour 1 in any quadrant: the cube may end
  up turned as a whole;
- a layer half a turn away costs two moves whichever way it turns;
- the quadrants must be numbered round the circle, not row by row,
  for the distances to be right.

The Python solution agrees with an independent breadth-first search over
physical layer turns on all 1,536 solvable boards, including every
number-to-colour assignment.

A second Python solution counts colour 1 by quadrant in row-major order a, b, c, d. For target a the cost is b+c+2d = 4−a+d. Its opposite costs 4−d+a. Taking the better direction for each diagonal gives 4−max(|a−d|, |b−c|). This closed form on PyPy used less memory but more time than direct enumeration on CPython.

## Optimized solutions

Java uses the diagonal formula and byte I/O. Go and Rust keep the four-target enumeration and read and write bytes directly.

In Java each valid label contributes one nonzero digit. Ignoring leading zeroes and separators preserves the cell index even across input blocks. The minimum costs at most four moves, so the answer fits in one digit.

## Language notes

For I input bytes the work is O(I) with fixed board storage. All three variants reduced both measured time and memory.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1878_implementation.cpp](1878_implementation.cpp) | G++ 13.2 x64 | implementation | O(I), fixed 16-cell work | AC | 0.015 s | 108 KB | 11309211 |
| [1878_implementation.go](1878_implementation.go) | Go 1.14 x64 | implementation | O(I), fixed 16-cell work | AC | 0.031 s | 1084 KB | 11291010 |
| [1878_implementation.java](1878_implementation.java) | Java 1.8 | implementation | O(I), fixed 16-cell work | AC | 0.140 s | 1668 KB | 11291012 |
| [1878_implementation.py](1878_implementation.py) | Python 3.12 x64 | implementation | O(I), fixed 16-cell work | AC | 0.093 s | 448 KB | 11341778 |
| [1878_implementation.rs](1878_implementation.rs) | Rust 1.75 x64 | implementation | O(I), fixed 16-cell work | AC | 0.046 s | 208 KB | 11309213 |
| [1878_math.py](1878_math.py) | PyPy 3.10 x64 | math | O(I), fixed 16-cell work | AC | 0.125 s | 292 KB | 11333970 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1878_math_optimized.java](1878_math_optimized.java) | Java 1.8 | math | O(I), fixed 16-cell work | AC | 0.093 s | 424 KB | 11341901 |
| [1878_implementation_optimized.rs](1878_implementation_optimized.rs) | Rust 1.75 x64 | implementation | O(I), fixed 16-cell work | AC | 0.031 s | 52 KB | 11341859 |
| [1878_implementation_optimized.go](1878_implementation_optimized.go) | Go 1.14 x64 | implementation | O(I), fixed 16-cell work | AC | 0.015 s | 292 KB | 11325658 |
