# 2149. Turning ASCII pigeons into a neat pattern

[Timus 2149](https://acm.timus.ru/problem.aspx?space=1&num=2149) · difficulty 148 · implementation

Original problem by Kirill Borozdin, from the Ural Team Programming Contest 2019.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

n pigeons sit in a row, n even, each looking left or right, and they are
drawn as ASCII art. The row is neat when the left half looks one way and
the right half the other, or when the pigeons at even positions look one
way and those at odd positions the other. Find the fewest pigeons to turn
around. The limits are 0.5 seconds and 256 MB.

## Input

n, 2 ≤ n ≤ 100, then three lines of 5n − 1 characters with the pigeons:
`<@..`, `.OO=`, `./\.` for a pigeon looking left and `..@>`, `=OO.`,
`./\.` for one looking right, separated by columns of dots.

## Output

The fewest turns.

## Checking

The manifest uses exact comparison: the runner compares complete output strings after rstrip() on both. Trailing whitespace is ignored; leading whitespace, leading zeroes, extra tokens and altered numeric spelling are not ignored. Print the single minimum as an ordinary decimal integer.

## Examples

### Example 1

Input:

```
10
..@>...@>...@>...@>...@>...@>...@>...@>...@>.<@..
=OO..=OO..=OO..=OO..=OO..=OO..=OO..=OO..=OO...OO=
./\.../\.../\.../\.../\.../\.../\.../\.../\.../\.
```

Output:

```
4
```

### Example 2

Input:

```
6
<@.....@>.<@.....@>...@>...@>
.OO=.=OO...OO=.=OO..=OO..=OO.
./\.../\.../\.../\.../\.../\.
```

Output:

```
1
```

## Solution

Only the first line is needed: with zero-based indices, pigeon i looks
left exactly when the character at position 5i is `<`. Check four
candidate neat patterns, in two pairs of opposites. Count the pigeons
that differ from "left half looks left, right half looks right"; its
opposite pattern differs at exactly the other pigeons, so it needs n
minus that count. The same holds for "even positions look left, odd ones
right". The answer is the smallest of the four numbers, found in O(n).

Let I be input bytes. Full time is O(I+n), O(n) for the canonical four-line drawing. The orientation counters use O(1) words, but storing input is additional: basic C++/Go/Java/Python retain the top row in O(n) space; Rust retains the complete input String in O(I). Counting Python retains the top bytes row and creates row[::10], so its peak storage is O(n), not constant. Optimized C++ actually allocates row[500] and row_format[16]: O(MAX_N) fixed-capacity storage with MAX_N=100, constant under this task cap. Optimized Java uses a 4096-byte refill buffer and a 21-byte numeric-output array, with O(1) working space independent of n. Arbitrary prefix whitespace may affect bytes read; it is not an extra pigeon. None of these storage bounds removes the input scan.

The own first example has ten pigeons and minimum four turns. The second has six pigeons; one of the last two positions breaks a suitable neat pattern, so its minimum is one. Both examples were constructed here, and their exact drawings are stored with the tests.

## Optimized solutions

C++ uses scanf and a fixed 500-byte row instead of iostream/string, enough for at most 499 characters plus NUL. The top row determines every orientation; the other two rows are redundant for this calculation, although the middle row also depicts directions. C++ consumes both lower rows. Java reads the first characters directly through a 4096-byte buffer, stepping across the five-column blocks; it avoids Scanner, the top-row String and formatted numeric output. Buffering may consume lower rows without explicitly draining them. These variants retain the same four-target mismatch algorithm.

The paired table observations show equal C++ time with less memory and lower Java time and memory. The Python counting identity is a separate basic algorithm: if L pigeons face left, F of them are in the first half and E at even zero-based positions, the minimum is h−max(|2F−L|,|2E−L|), h=n/2. It follows by expressing each pair of opposite Hamming costs as h±(2F−L) or h±(2E−L). Its stride slice selects every other first character. The selected PyPy run uses less memory but more time than the direct CPython loop, so it is a teaching alternative, not a faster implementation; cross-runtime measurements do not isolate an algorithmic gain.

## Language notes

The cached numerical audit qualifies basic C++/Go/CPython/Rust and optimized C++/Java. Basic Java remains for clarity. The distinct counting Python basic needs correctness, not a fast-ranking target; the qualifying direct CPython basic covers that family. All use the shared [rating criteria](../../RATING_CRITERIA.md), including exact-compiler sparse references and time-only admission strictly below 1024 KB. Each current receipt belongs to its own bytes and runtime.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [2149_implementation.cpp](2149_implementation.cpp) | G++ 13.2 x64 | implementation | O(I+n) | AC | 0.015 s | 392 KB | 11304075 |
| [2149_implementation.go](2149_implementation.go) | Go 1.14 x64 | implementation | O(I+n) | AC | 0.015 s | 1100 KB | 11295005 |
| [2149_implementation.java](2149_implementation.java) | Java 1.8 | implementation | O(I+n) | AC | 0.125 s | 1576 KB | 11304076 |
| [2149_implementation.py](2149_implementation.py) | Python 3.12 x64 | implementation | O(I+n) | AC | 0.078 s | 412 KB | 11295006 |
| [2149_implementation.rs](2149_implementation.rs) | Rust 1.75 x64 | implementation | O(I+n) | AC | 0.046 s | 240 KB | 11295008 |
| [2149_math.py](2149_math.py) | PyPy 3.10 x64 | math | O(I+n) | AC | 0.125 s | 244 KB | 11323575 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [2149_implementation_optimized.cpp](2149_implementation_optimized.cpp) | G++ 13.2 x64 | implementation | O(I+n) | AC | 0.015 s | 116 KB | 11341076 |
| [2149_implementation_optimized.java](2149_implementation_optimized.java) | Java 1.8 | implementation | O(I+n) | AC | 0.093 s | 360 KB | 11327419 |

