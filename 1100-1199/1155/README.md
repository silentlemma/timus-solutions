# 1155. Clearing particles from the corners of a cube by pairs

[Timus 1155](https://acm.timus.ru/problem.aspx?space=1&num=1155) · difficulty 171 · constructive

Original problem from the Ural Team Programming Championship, Perm, April 2001, English round.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

Eight chambers `A` to `H` sit at the corners of a cube (`A B C D` around
one face, `E F G H` above them in the same order), each holding 0 to 100
particles. One operation creates or destroys two particles in two
neighbouring chambers, one in each. Print at most 1000 operations that
empty every chamber, or `IMPOSSIBLE`.

Time limit: 0.5 seconds. Memory limit: 64 MB.

## Input

One line with eight integers from 0 to 100, for `A` to `H` in order.

## Output

One operation per line: the two chambers and `+` or `-`; or
`IMPOSSIBLE`.

## Checking

Any valid sequence is accepted. The checker replays the operations: each
must join neighbouring chambers, no chamber may go below zero, there may
be at most 1000 of them, and all chambers must end empty. `IMPOSSIBLE`
must be printed exactly when the sides below differ.

## Examples

### Example 1

Input:

```
2 1 0 0 0 0 1 0
```

Output:

```
AB-
BC+
AB-
CG-
```

### Example 2

Input:

```
0 0 1 0 0 0 0 0
```

Output:

```
IMPOSSIBLE
```

## Solution

Colour the corners like a chessboard: `A C F H` on one side and
`B D E G` on the other. Every edge joins the two sides, so every operation
changes both side totals by the same amount, and their difference never
changes. If the difference is not zero, the answer is `IMPOSSIBLE`.

Otherwise, first go over the twelve edges once and destroy as many pairs
on each as both ends allow. Counts only fall, so afterwards every edge
has an empty end. A corner that still holds particles then has all three
neighbours empty, and its opposite corner, which is the only one of the
other side not next to it, holds all the particles of that side. Since
the totals are equal, what is left is `k` particles in each of two
opposite corners `u` and `w`. They are three edges apart, `u x y w`, and
the triple "create on `x y`, destroy on `u x`, destroy on `y w`" removes
one from each. The first pass takes at most 400 operations and the
leftover at most `3·100`, so the 1000 limit is never reached.

For T initial particles, R output operations and I input bytes, work is O(I + R), or O(T + 1) with eight bounded numbers, since R ≤ 3T/2. Cube state is constant. C++, Java, Python and basic Rust accumulate O(R + 1) output. Go and optimized Rust buffer a stream. Rust, Python and optimized Go also retain O(I) input.

## Optimized solutions

Go replaces formatted scanning with token conversion over a byte buffer. Both Go versions use the same buffered writer for moves. Java uses fixed arrays and buffered byte input. Both languages improved time and memory. Rust uses fixed arrays and streams the answer. Python repeats byte blocks for each edge and each of the four opposite pairs, joining them before writing. Both tie their basic time with lower memory.

## Language notes

- All versions use the bipartite invariant and edge elimination, but
  their operation sequences need not be identical. For B=H=1 and all
  other counts zero, simple Python uses the H-G-F-B path, optimized
  Python the H-D-C-B path. Both valid three-operation routes are
  accepted by replay; compare legality and final counts, not bytes.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1155_constructive.cpp](1155_constructive.cpp) | G++ 13.2 x64 | constructive | O(T+1) | AC | 0.015 s | 404 KB | 11281010 |
| [1155_constructive.go](1155_constructive.go) | Go 1.14 x64 | constructive | O(T+1) | AC | 0.031 s | 1116 KB | 11281106 |
| [1155_constructive.java](1155_constructive.java) | Java 1.8 | constructive | O(T+1) | AC | 0.156 s | 3884 KB | 11281181 |
| [1155_constructive.py](1155_constructive.py) | Python 3.12 x64 | constructive | O(T+1) | AC | 0.078 s | 612 KB | 11281128 |
| [1155_constructive.rs](1155_constructive.rs) | Rust 1.75 x64 | constructive | O(T+1) | AC | 0.015 s | 436 KB | 11281207 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1155_constructive_optimized.java](1155_constructive_optimized.java) | Java 1.8 | constructive | O(T+1) | AC | 0.093 s | 456 KB | 11307261 |
| [1155_constructive_optimized.rs](1155_constructive_optimized.rs) | Rust 1.75 x64 | constructive | O(T+1) | AC | 0.015 s | 216 KB | 11307262 |
| [1155_constructive_optimized.py](1155_constructive_optimized.py) | Python 3.12 x64 | constructive | O(T+1) | AC | 0.078 s | 580 KB | 11323578 |
| [1155_constructive_optimized.go](1155_constructive_optimized.go) | Go 1.14 x64 | constructive | O(T+1) | AC | 0.015 s | 948 KB | 11331195 |
