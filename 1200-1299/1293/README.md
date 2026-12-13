# 1293. Coating Both Faces

[Timus 1293](https://acm.timus.ru/problem.aspx?space=1&num=1293) · difficulty 14 · math

Original problem by Den Raskovalov, from the Ninth Open Team Programming Contest for Schoolchildren, March 13, 2004.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

N rectangular panels of A by B metres must be coated on both sides,
and one square metre takes one nanogram of coating
(1 ≤ N, A, B ≤ 100). How many nanograms are needed?

Time limit: 1 second. Memory limit: 64 MB.

## Input

Three integers N, A and B on one line, each in `[1, 100]`.

## Output

The number of nanograms.

## Checking

Repository tests compare the output tokens exactly; whitespace between tokens is insignificant.

## Examples

### Example 1

Input:

```
3 4 7
```

Output:

```
168
```

## Solution

Each panel has two sides of A · B square metres, so the answer is
2 · N · A · B. `O(1)`.

Pitfalls:

- both sides count: forgetting the factor 2 gives 84 instead of 168 on
  our example (test 01);
- the largest answer is 2 000 000, which fits easily in 32 bits
  (test 03).

## Optimized solutions

All versions compute the same exact integer area `2*N*A*B`, at most 2000000. The simple formula versions remain; improvements concern I/O and runtime overhead.

Go uses `syscall.Read/Write` and fixed 64-byte input/output buffers instead of formatted `fmt` scanning/printing. Reads retry EINTR; writes handle partial progress and EINTR.

Python actually calls `open(0, "rb", buffering=0).read().split()`, reading the whole input and allocating a list of byte tokens. `map(int, ...)` then unpacks exactly three integers. It does not use a streaming numeric parser. With input length I, reading/splitting uses `O(I)` time and auxiliary space; the arithmetic itself is `O(1)`. For the three bounded-width numbers in the specified format the program is `O(1)`, but arbitrary whitespace padding would increase I. It prints, flushes stdout, then calls `os._exit(0)`. The exit behavior does not change the algorithm or guarantee a speed gain.

Rust uses C-runtime `getchar`/`putchar`, direct integer conversion and a fixed 20-byte digit array, avoiding the base input String/value vector. Java reads `System.in` byte by byte instead of `Scanner`. Buffered/streamed fast Go, Java and Rust use bounded auxiliary I/O storage.

For the Python pair in the tables, the optimized submission has lower recorded time but higher recorded memory than the basic one. These are observations from two actual runs; they do not establish that the I/O or exit changes caused either difference or guarantee a repeatable speedup.

## Language notes

Every implementation uses the same bounded integer product. Python integers are exact; the native integer types also cover the maximum area. The optimized versions change input/output and representation, not the mathematical algorithm.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|------------|
| [1293_math.cpp](1293_math.cpp) | G++ 13.2 x64 | math | O(1) | AC | 0.015 s | 124 KB | 11303289 |
| [1293_math.go](1293_math.go) | Go 1.14 x64 | math | O(1) | AC | 0.031 s | 1152 KB | 11284602 |
| [1293_math.java](1293_math.java) | Java 1.8 | math | O(1) | AC | 0.093 s | 1596 KB | 11284606 |
| [1293_math.py](1293_math.py) | Python 3.12 x64 | math | O(1) | AC | 0.078 s | 344 KB | 11284604 |
| [1293_math.rs](1293_math.rs) | Rust 1.75 x64 | math | O(1) | AC | 0.031 s | 224 KB | 11284608 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|------------|
| [1293_math_optimized.java](1293_math_optimized.java) | Java 1.8 | math | O(1) | AC | 0.093 s | 312 KB | 11303733 |
| [1293_math_optimized.go](1293_math_optimized.go) | Go 1.14 x64 | math | O(1) | AC | 0.015 s | 260 KB | 11334924 |
| [1293_math_optimized.py](1293_math_optimized.py) | Python 3.12 x64 | math | O(1) | AC | 0.062 s | 596 KB | 11327023 |
| [1293_math_optimized.rs](1293_math_optimized.rs) | Rust 1.75 x64 | math | O(1) | AC | 0.001 s | 52 KB | 11334937 |
