# 1157. Rectangle Counts Before and After Adding Tiles

[Timus 1157](https://acm.timus.ru/problem.aspx?space=1&num=1157) · difficulty 200 · number_theory

Original problem from the Ural Team Programming Championship, Perm, April 2001, English round.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

Use all unit squares to form one rectangle with integer sides. Rotating a rectangle gives the same shape. Find the smallest L ≤ 10000 such that L squares give N shapes and L−K positive squares give M shapes. Time limit 1 second, memory limit 64 MB.

## Input

M, N, K (1 ≤ M, N ≤ 50, 1 ≤ K ≤ 9999).

## Output

Print the smallest valid L, or 0 if no such value exists within the limit.

## Checking

Compare one integer token. The cases include squares, a gap of 9999 and an impossible count.

## Examples

### Example 1

Input:

```
2 4 5
```

Output:

```
30
```

## Solution

For `x` tiles, each unordered divisor pair `a × b = x`, `a ≤ b`,
gives one rectangle; rotating it does not give another shape. Let `d[x]`
be the number of divisors. Pairing each divisor with its quotient gives
`shapes[x] = (d[x] + 1) // 2`: a square's middle divisor pairs with itself.

The simple sieve increments `d[x]` for every multiple of each divisor
`1..B`, where `B = 10000`. It counts every divisor once. Search `L` in
increasing order from `K + 1` through `B`, checking both required shape
counts. The first match is minimal; if none matches, output `0`.
Starting at `K + 1` ensures `L − K ≥ 1`. This proves both the count and
the answer selection. Time is `O(B log B)` and auxiliary space `O(B)`.
The basic Python version reads the three numbers across line breaks and builds
a second list of shape counts, while the native bases compute them from
the divisor table when needed.

## Optimized solutions

For each shorter side a ≤ √B, visit a², a²+a, … up to B. Each visit represents exactly one pair (a,b) with b ≥ a. Squares count once. There are at most 100 possible shorter sides, so byte counters suffice. This sieve uses O(B log B) time and O(B) space.

## Language notes

C++, Java, Python and Rust use the pair sieve. Go keeps the divisor sieve and replaces formatted I/O with byte parsing and buffered output. C++ and Python saved memory at equal time. Go, Java and Rust recorded lower time and memory, with no claim of a stable speedup from one tick.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1157_number_theory.cpp](1157_number_theory.cpp) | G++ 13.2 x64 | number_theory | O(B log B) | AC | 0.015 s | 216 KB | 11281313 |
| [1157_number_theory.go](1157_number_theory.go) | Go 1.14 x64 | number_theory | O(B log B) | AC | 0.031 s | 1172 KB | 11281331 |
| [1157_number_theory.java](1157_number_theory.java) | Java 1.8 | number_theory | O(B log B) | AC | 0.125 s | 1620 KB | 11281380 |
| [1157_number_theory.py](1157_number_theory.py) | Python 3.12 x64 | number_theory | O(B log B) | AC | 0.078 s | 700 KB | 11341613 |
| [1157_number_theory.rs](1157_number_theory.rs) | Rust 1.75 x64 | number_theory | O(B log B) | AC | 0.046 s | 300 KB | 11281448 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1157_number_theory_optimized.cpp](1157_number_theory_optimized.cpp) | G++ 13.2 x64 | number_theory | O(B log B) | AC | 0.015 s | 120 KB | 11308304 |
| [1157_number_theory_optimized.java](1157_number_theory_optimized.java) | Java 1.8 | number_theory | O(B log B) | AC | 0.078 s | 420 KB | 11308317 |
| [1157_number_theory_optimized.py](1157_number_theory_optimized.py) | Python 3.12 x64 | number_theory | O(B log B) | AC | 0.078 s | 428 KB | 11308301 |
| [1157_number_theory_optimized.rs](1157_number_theory_optimized.rs) | Rust 1.75 x64 | number_theory | O(B log B) | AC | 0.015 s | 224 KB | 11308320 |
| [1157_number_theory_optimized.go](1157_number_theory_optimized.go) | Go 1.14 x64 | number_theory | O(B log B) | AC | 0.015 s | 1024 KB | 11331013 |
