# 1789. Catch a moving target with two sweeps

[Timus 1789](https://acm.timus.ru/problem.aspx?space=1&num=1789) · difficulty 220 · constructive

Original problem by Mikhail Rubinchik, from the Ural Regional Team Programming Contest 2010.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

An artifact stands on one of n pedestals in a row, and copies stand on
the others. Each turn one pedestal is touched. If the artifact is there,
it is found; if not, the artifact moves to a neighbouring pedestal, left
or right, as it likes. Print a sequence of at most 1000 touches that
finds the artifact wherever it starts and however it moves.

Time limit: 1.0 second. Memory limit: 64 MB.

## Input

n (2 ≤ n ≤ 100).

## Output

First print a nonnegative integer m≤1000, then exactly m pedestal labels in 1..n, in touch order on the second line. The sequence must guarantee discovery for every initial position and every legal move after each miss. Any such sequence is allowed; minimum length is not required.

## Checking

The real constructive checker reads digit-only nonnegative tokens, requires one count and exactly m labels, checks m≤1000 and every label in 1..n. It starts with all positions possible; each touch removes that position, then every survivor moves one edge left or right within the row. The final set must be empty. Whitespace and leading zeroes are allowed; explicit signs, fractions, wrong counts and out-of-range labels fail. The expected output file is ignored, so a valid alternative or redundant touches may pass without matching its token sequence.

## Examples

### Example 1

Input:

```
5
```

Output:

```
7
1 4 3 2 2 3 4
```

## Solution

Every missed touch forces one edge of movement, so position parity flips. For n>2 touch 2, 3, …, n−1. A target initially on an even pedestal has the same parity as each touched pedestal and begins at or to its right. After a miss its distance on that side is at least two; moving one edge cannot put it left of the next touch. At the final pedestal n−1, equal parity and the row boundary leave no uncaught position on that side.

An initially odd target that survives the first n−2 misses now has the parity of n−1. Touch n−1, n−2, …, 2 from the right. It begins at or to the left, and the symmetric invariant catches it by 2. Repeating the turnaround pedestal changes the relation between target and sweep parity; a second same-direction pass is not a general substitute. For n=2 use 1, 1. This gives m=2(n−2)≤196 for n>2 and m=2 otherwise, below 1000. Construction time is O(n).

Our n=5 example first touches endpoint 1, then the mirrored sweep 4, 3, 2, 2, 3, 4. Seven touches are valid although the stored programs produce six; any survivors after the first touch are still caught by the full sweep. An independent test tracks possible positions after each touch printed by the Python solution for all 99 legal values of n. A breadth-first search over possible-position masks checks minimum lengths only for n=2..12. That finite optimality observation is not a required checker condition or a proof of optimality for every larger n.

## Optimized solutions

The two sweeps have a known length, so print the count first and generate positions directly. C++ uses stdio, Go appends decimal labels to a bounded buffer, Java writes buffered bytes and Rust emits the forward and reversed ranges. The special case n = 2 still prints two touches at 1.

## Language notes

For bounded labels all versions take O(n) construction time. The basic versions store O(n) labels or strings. Reading all I input bytes in Python and basic Rust adds O(I) space. The streaming variants need O(1) state and bounded buffers. They used less memory, and all except Rust also ran faster. Rust tied on time.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1789_constructive.cpp](1789_constructive.cpp) | G++ 13.2 x64 | constructive | O(n) | AC | 0.031 s | 380 KB | 11308929 |
| [1789_constructive.go](1789_constructive.go) | Go 1.14 x64 | constructive | O(n) | AC | 0.031 s | 1108 KB | 11289832 |
| [1789_constructive.java](1789_constructive.java) | Java 1.8 | constructive | O(n) | AC | 0.125 s | 1604 KB | 11308930 |
| [1789_constructive.py](1789_constructive.py) | Python 3.12 x64 | constructive | O(n) | AC | 0.062 s | 396 KB | 11289833 |
| [1789_constructive.rs](1789_constructive.rs) | Rust 1.75 x64 | constructive | O(n) | AC | 0.046 s | 204 KB | 11289836 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1789_constructive_optimized.cpp](1789_constructive_optimized.cpp) | G++ 13.2 x64 | constructive | O(n) | AC | 0.015 s | 108 KB | 11308552 |
| [1789_constructive_optimized.java](1789_constructive_optimized.java) | Java 1.8 | constructive | O(n) time; O(1) auxiliary storage | AC | 0.093 s | 336 KB | 11341876 |
| [1789_constructive_optimized.rs](1789_constructive_optimized.rs) | Rust 1.75 x64 | constructive | O(n) | AC | 0.046 s | 52 KB | 11325112 |
| [1789_parsing_optimized.go](1789_parsing_optimized.go) | Go 1.14 x64 | parsing | O(n) time; O(1) state + bounded I/O buffers | AC | 0.015 s | 812 KB | 11329343 |
