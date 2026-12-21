# 1053. Cutting pieces until one remains

[Timus 1053](https://acm.timus.ru/problem.aspx?space=1&num=1053) · difficulty 344 · number_theory

Original problem from the Rybinsk State Aviation Academy.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

There are `N` pieces (`1 ≤ N ≤ 1000`) with integer lengths from 1 to
`2^31 − 1`. While more than one piece is left, take any two: if they are
equal, throw one away; otherwise cut a part as long as the shorter piece
off the longer one and throw that part away. Print the length of the last
piece, or `IMPOSSIBLE` if it depends on the choices.

Time limit: 1 second. Memory limit: 64 MB.

## Input

`N`, then `N` lengths, one per line.

## Output

The length of the last piece.

## Checking

The output is compared token by token; extra whitespace does not matter.

## Examples

### Example 1

Input:

```
3
14
35
49
```

Output:

```
7
```

### Example 2

Input:

```
4
12
18
30
42
```

Output:

```
6
```

## Solution

Both steps keep the greatest common divisor of all lengths:
`gcd(a, b) = gcd(a − b, b)`, and dropping one of two equal pieces does not
change the set of divisors. The process ends with a single piece, and the
gcd of one number is the number itself, so the last piece is always the
gcd of the initial lengths, whatever the choices. `IMPOSSIBLE` is never
the answer. `O(N log L)`.

The gcd fold itself needs constant state in the iterative versions.
C++/Go stream the values with bounded I/O. Simple Java/Rust retain O(I)
input bytes; Python also keeps O(N) parsed lengths and uses O(I+N).
Rust's simple recursive gcd adds O(log L) call frames. I is input length. Thus constant mathematical state
does not imply constant total storage in every simple implementation.

This is the subtraction form of Euclid's algorithm, run on many numbers
at once.

Pitfalls:

- the lengths reach `2^31 − 1`, which still fits in a signed 32-bit
  integer;
- a single piece is the answer by itself;
- simulating the cuts one by one is far too slow for lengths like
  `2^31 − 1` and 1.

## Optimized solutions

Go updates the running gcd as each length arrives. Once it reaches one, no later length can change it. Fixed byte buffers and direct reads and writes replace general-purpose formatting and keep auxiliary storage constant.

Compared with the basic versions in the tables, the recorded runs show these differences. A single timing tick does not establish a repeatable speedup.

- **Go** — same time, less memory.

## Language notes

These notes describe the simple implementations.

- All languages fold the lengths with Euclid's algorithm.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1053_number_theory.cpp](1053_number_theory.cpp) | G++ 13.2 x64 | number_theory | O(N log L) | AC | 0.015 s | 132 KB | 11278705 |
| [1053_number_theory.go](1053_number_theory.go) | Go 1.14 x64 | number_theory | O(N log L) | AC | 0.015 s | 1100 KB | 11278706 |
| [1053_number_theory.java](1053_number_theory.java) | Java 1.8 | number_theory | O(N log L) | AC | 0.093 s | 776 KB | 11278708 |
| [1053_number_theory.py](1053_number_theory.py) | Python 3.12 x64 | number_theory | O(N log L) | AC | 0.078 s | 488 KB | 11278707 |
| [1053_number_theory.rs](1053_number_theory.rs) | Rust 1.75 x64 | number_theory | O(N log L) | AC | 0.015 s | 244 KB | 11278709 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1053_number_theory_optimized.go](1053_number_theory_optimized.go) | Go 1.14 x64 | number_theory | O(N log L) | AC | 0.015 s | 296 KB | 11311219 |
