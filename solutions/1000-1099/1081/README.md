# 1081. The K-th binary string without two adjacent ones

[Timus 1081](https://acm.timus.ru/problem.aspx?space=1&num=1081) · difficulty 271 · dp

Original problem by Emil Kelevedzhiev, from the Informatics Tournament of the Winter Mathematical Festival, Varna 2001.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

Consider all strings of length `N` (`0 < N < 44`) made of 0 and 1 with no
two adjacent ones, sorted lexicographically. Print the `K`-th of them
(`0 < K < 10^9`), or `-1` if there are fewer than `K`.

Time limit: 0.5 seconds. Memory limit: 64 MB.

## Input

`N` and `K`.

## Output

The string, or `-1`.

## Checking

The checker compares exactly one token and ignores surrounding whitespace. The token must contain all N bits, including leading zeros, or be `-1` if the rank does not exist.

## Examples

### Example 1

Input:

```
5 1
```

Output:

```
00000
```

## Solution

Let `count[r]` be the number of valid strings of length `r`: a string
starts either with 0 and any valid rest, or with `10` and any valid rest,
so `count[r] = count[r − 1] + count[r − 2]` with `count[0] = 1` and
`count[1] = 2`, the Fibonacci numbers.

Build the answer from the left. If the previous character is 1, this one
must be 0. Otherwise the strings with 0 here come first in the order, and
there are `count[rest]` of them, where `rest` is the number of positions
after this one (the 0 does not restrict the next character). If
`K ≤ count[rest]`, write 0; otherwise subtract `count[rest]` from `K` and
write 1. If `K > count[N]` from the start, print `-1`. `O(N)`.

Teaching versions use O(N) count words and O(N) answer characters.
Compact Java uses O(1) count words but still stores its O(N) char answer.
Compact Python uses O(1) count variables and an O(N)-bit packed answer
plus its formatted string; this is not O(1) total bit storage. Rust
optimized uses a fixed 44-cell count array and emits bits directly.
All are iterative; input/output buffers are counted separately. Counts
fit signed 32 bits at N<=43, though teaching native versions use wider
counts and Python integers are unbounded.

Pitfalls:

- count[43] = 1 134 903 170 exceeds every allowed K, so N=43 always
  has an answer. The largest count fits signed 32 bits; wider teaching
  integer types are preserved.
- after a 1 the next character is forced and `K` is not changed;
- the strings are counted from `K = 1`, the all-zero string.

The answers were checked against the sorted list of all valid strings for
`N ≤ 20`, and for longer strings by computing the rank of the answer back
from a memoised count.

## Optimized solutions

Java and Python keep two adjacent counts and recover the previous one by subtraction. For a zero-based rank, choose one when the rank reaches the size of the zero block. Subtracting that size leaves a rank too small to choose another one immediately.

Compared with the basic versions in the tables, the recorded runs show these differences. A single timing tick does not establish a repeatable speedup.

- **Java** — less time, less memory.
- **Python** — less time, more memory.
- **Rust** — same time, less memory.

## Language notes

C++ and Go use the basic count table. Java fills a character array. Python packs the bits into an integer and pads the output to N digits. Compact Rust keeps 44 unsigned 32-bit counts and emits the bits in order.

Optimized Python explicitly flushes the answer before calling `os._exit(0)`. This skips normal interpreter cleanup and shutdown handlers. The measured difference of one timer tick cannot isolate this change from packing the bits and counting backwards.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1081_dp.cpp](1081_dp.cpp) | G++ 13.2 x64 | dp | O(N) | AC | 0.015 s | 184 KB | 11343994 |
| [1081_dp.go](1081_dp.go) | Go 1.14 x64 | dp | O(N) | AC | 0.031 s | 1080 KB | 11344034 |
| [1081_dp.java](1081_dp.java) | Java 1.8 | dp | O(N) | AC | 0.093 s | 1608 KB | 11344036 |
| [1081_dp.py](1081_dp.py) | Python 3.12 x64 | dp | O(N) | AC | 0.078 s | 372 KB | 11343995 |
| [1081_dp.rs](1081_dp.rs) | Rust 1.75 x64 | dp | O(N) | AC | 0.015 s | 216 KB | 11344037 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1081_dp_optimized.java](1081_dp_optimized.java) | Java 1.8 | dp | O(N) | AC | 0.078 s | 372 KB | 11309292 |
| [1081_dp_optimized.py](1081_dp_optimized.py) | Python 3.12 x64 | dp | O(N) | AC | 0.062 s | 652 KB | 11343980 |
| [1081_dp_optimized.rs](1081_dp_optimized.rs) | Rust 1.75 x64 | dp | O(n) time; O(n) counts | AC | 0.015 s | 60 KB | 11344038 |
