# 1525. Counting endpoints of a walk inside a box

[Timus 1525](https://acm.timus.ru/problem.aspx?space=1&num=1525) · difficulty 376 · implementation

Original problem by Dmitry Gozman, from Dmitry Gozman Contest 1 at the Petrozavodsk Winter Training Camp, January 2007.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

A robot stands in an unknown cell of an n × m × k box (1 ≤ n, m, k ≤ 10⁵)
and runs a program of at most 10⁵ moves: 'l' and 'r' along the width,
'd' and 'u' along the height, 'b' and 'f' along the length. A move that
would leave the box is ignored. Count the cells where the robot can end.

Time limit: 1 second. Memory limit: 64 MB.

## Input

n, m and k, then the program on one line.

## Output

The number of possible final cells.

## Checking

Repository tests compare the complete output text, ignoring only trailing whitespace. Preserve meaningful spaces, line breaks, case and punctuation.

## Examples

### Example 1

Input:

```
2 1 1
rrrr
```

Output:

```
1
```

### Example 2

Input:

```
2 2 3
lludfff
```

Output:

```
1
```

### Example 3

Input:

```
4 5 6
llrrudbf
```

Output:

```
40
```

## Solution

The three axes do not affect each other, so the answer is the product
of the counts for each axis. On one axis a move shifts every start by
one or leaves it at the wall, so two neighbouring starts stay in order
and at most one apart. Hence the finishes of all starts fill the whole
range between the finishes of the two extreme starts 1 and L, and that
axis gives f(L) − f(1) + 1. Simulate just those two starts. `O(len)`.

Pitfalls:

- the count reaches about 10¹⁵ and needs 64 bits (test 04, gen1);
- the program can be empty, and then every cell counts (test 05);
- a long enough run of identical moves pushes every start against a wall
  (tests 01, 06).

The basic endpoint simulation keeps a constant number of counters but stores the L instructions. Three passes take O(L) time. All optimized implementations stream the instructions. C++ reads one character at a time with std::getchar(), while Go, Python and Rust read blocks of up to 4096 bytes. These four track the current displacement and its minimum and maximum on each of the three axes. Java updates three intervals of possible endpoints. The numeric state and instruction buffers use O(1) space. Count the dimension line separately wherever it is stored in full. An empty program needs no enumeration of starting cells.

## Optimized solutions

For one axis, track the unrestricted displacement s and its prefix extremes lo and hi, including zero. With coordinates 0 through L − 1, the reachable interval has endpoints s − lo and L − 1 + s − hi until they meet. A new prefix minimum clamps the first endpoint to zero, and a new maximum clamps the second to L − 1. Once the endpoints meet, later moves cannot separate them. The count is max(1, L − (hi − lo)). The three counts are multiplied after one streaming pass.

Compared with the basic versions in the tables, the recorded runs show these differences. A single timing tick does not establish a repeatable speedup.

- **C++** — same time, less memory.
- **Go** — same time, less memory.
- **Python** — less time, less memory.
- **Rust** — less time, less memory.
- **Java** — less time, less memory.

## Language notes

C++, Go, Python and Rust derive the count from the displacement range on each axis. Java keeps the endpoint simulation with a buffered input reader.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1525_implementation.cpp](1525_implementation.cpp) | G++ 13.2 x64 | implementation | O(len) | AC | 0.015 s | 528 KB | 11287395 |
| [1525_implementation.go](1525_implementation.go) | Go 1.14 x64 | implementation | O(len) | AC | 0.015 s | 1748 KB | 11287396 |
| [1525_implementation.java](1525_implementation.java) | Java 1.8 | implementation | O(len) | AC | 0.140 s | 2212 KB | 11287401 |
| [1525_implementation.py](1525_implementation.py) | Python 3.12 x64 | implementation | O(len) | AC | 0.109 s | 692 KB | 11287398 |
| [1525_implementation.rs](1525_implementation.rs) | Rust 1.75 x64 | implementation | O(len) | AC | 0.046 s | 468 KB | 11287405 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1525_math_optimized.cpp](1525_math_optimized.cpp) | G++ 13.2 x64 | math | O(len) | AC | 0.015 s | 116 KB | 11344178 |
| [1525_math_optimized.go](1525_math_optimized.go) | Go 1.14 x64 | math | O(len) | AC | 0.015 s | 916 KB | 11344183 |
| [1525_math_optimized.py](1525_math_optimized.py) | Python 3.12 x64 | math | O(len) | AC | 0.078 s | 560 KB | 11344187 |
| [1525_math_optimized.rs](1525_math_optimized.rs) | Rust 1.75 x64 | math | O(len) | AC | 0.015 s | 220 KB | 11344191 |
| [1525_implementation_optimized.java](1525_implementation_optimized.java) | Java 1.8 | implementation | O(L) | AC | 0.093 s | 496 KB | 11325017 |
