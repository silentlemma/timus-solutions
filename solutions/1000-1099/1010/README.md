# 1010. The steepest chord above a discrete function

[Timus 1010](https://acm.timus.ru/problem.aspx?space=1&num=1010) · difficulty 295 · math

Original problem from the Third Open USTU Collegiate Programming Contest (PhysTech Cup), 2000.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

A function is given by its values `f(1), ..., f(N)` (`2 ≤ N ≤ 100 000`,
`-2^31 ≤ f(i) ≤ 2^31 - 1`). A pair of points `A = (a, f(a))` and
`B = (b, f(b))`, `a < b`, is **valid** if every point `(i, f(i))` with
`a < i < b` lies strictly below the line `AB`. Among the valid pairs find one
with the largest absolute value of the slope of `AB`; if there are several,
the one with the smallest `a`.

Time limit: 1 second. Memory limit: 64 MB.

## Input

`N`, then the `N` values `f(1), ..., f(N)`, one per line.

## Output

`a` and `b`.

## Checking

The output is compared token by token; extra whitespace does not matter.

## Examples

### Example 1

Input:

```
4
1
5
2
-4
```

Output:

```
3 4
```

### Example 2

Input:

```
2
7
7
```

Output:

```
1 2
```

## Solution

The answer is always a pair of neighbours `(a, a + 1)`: the first one with
the largest `|f(a + 1) - f(a)|`.

Why: the slope of a chord from `a` to `b` is the mean of the slopes of the
`b - a` unit steps under it, so its absolute value is at most the largest
absolute step slope. Neighbouring pairs are always valid (there is nothing
between them), so the maximum is reached on a step. A longer chord can only
tie if all its steps have the same slope — but then the points between lie on
the line, not strictly below it, and the chord is not valid. So the steps
with the largest `|difference|` are exactly the optimal pairs, and the first
of them has the smallest `a`.

All versions take `O(N)` time. C++, Go and Java stream the input with `O(1)` extra space. Rust and the Python list version use `O(N)` space. The Python block reduction uses `O(√N)`.

Pitfalls:

- a difference of two values can reach `2^32 - 1`: use 64-bit integers;
- ties: keep the first maximum (a strict comparison while scanning left to
  right);
- the validity condition looks like it needs a convex hull, but it never
  matters for the answer.

## Optimized solutions

The adjacent-point proof and strict-improvement tie rule are unchanged.
The simple C++ and Java programs already retain only the previous value
and best difference, so their optimized versions do not remove an array.
C++ replaces `scanf` with a custom 16 KiB `fread` buffer. Simple Java
already has a 64 KiB buffered `DataInputStream`; optimized Java reads
`System.in` into an 8 KiB byte buffer, parses signed `int` values directly
and widens before subtracting.

Compared with the basic versions in the tables, the recorded runs show these differences. A single timing tick does not establish a repeatable speedup.

- **C++** — less time, less memory.
- **Java** — less time, less memory.

## Language notes

Go compares each value with the previous one as it reads. Rust stores the entire input string and a vector of values before comparing neighbours.

Python illustrates a memory tradeoff with two basic algorithms. The list version keeps all N values and their absolute differences. The other version summarizes independent blocks of ⌊√N⌋ values by length, endpoints and the largest step with its first local index. To merge consecutive summaries, compare the left maximum, the joining step and the right maximum in that order. Shift the right index by the left length. Strict updates keep the first tie. A singleton has no internal step, so its score is −1. A merge takes constant time, giving O(N) total time and O(√N) working space. The block version used less memory but took longer on the judge.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1010_math.cpp](1010_math.cpp) | G++ 13.2 x64 | math | O(N) | AC | 0.046 s | 136 KB | 11277744 |
| [1010_math.go](1010_math.go) | Go 1.14 x64 | math | O(N) | AC | 0.031 s | 2668 KB | 11277751 |
| [1010_math.java](1010_math.java) | Java 1.8 | math | O(N) | AC | 0.109 s | 580 KB | 11277761 |
| [1010_math.py](1010_math.py) | Python 3.12 x64 | math | O(N) | AC | 0.062 s | 14648 KB | 11277757 |
| [1010_sqrt_decomposition.py](1010_sqrt_decomposition.py) | Python 3.12 x64 | sqrt_decomposition | O(N) | AC | 0.093 s | 456 KB | 11344032 |
| [1010_math.rs](1010_math.rs) | Rust 1.75 x64 | math | O(N) | AC | 0.046 s | 3696 KB | 11277762 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1010_math_optimized.cpp](1010_math_optimized.cpp) | G++ 13.2 x64 | math | O(N) | AC | 0.015 s | 88 KB | 11309321 |
| [1010_math_optimized.java](1010_math_optimized.java) | Java 1.8 | math | O(N) | AC | 0.093 s | 388 KB | 11309322 |
