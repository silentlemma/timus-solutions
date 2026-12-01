# 1209. Digits of 1, 10, 100, 1000 written in a row

[Timus 1209](https://acm.timus.ru/problem.aspx?space=1&num=1209) · difficulty 34 · math

Original problem by Alexey Lakhtin, from the USU Open Collegiate Programming Contest, October 2002, Junior Session.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

Write the powers of ten one after another: `110100100010000…`. For up
to 65535 positions `1 ≤ K < 2³¹`, print the digit at each position.

Time limit: 1 second. Memory limit: 64 MB.

## Input

The first line contains integer `1 ≤ N ≤ 65535`. Each of the next `N` lines contains one integer position `1 ≤ K ≤ 2³¹ − 1`.

## Output

The `N` digits separated by spaces.

## Examples

### Example 1

Input:

```
8
1
2
3
4
10
11
15
16
```

Output:

```
1 1 0 1 0 1 0 1
```

## Solution

The `m`-th power written is `10^(m−1)`, which takes `m` digits, so it
starts at position `1 + (1 + 2 + … + (m − 1)) = 1 + m(m − 1)/2`, and that
is where the only 1 in it stands. Position `K` holds a 1 exactly when
`K − 1 = m(m − 1)/2` for some `m`, that is when `8(K − 1) + 1 = (2m − 1)²`
is a perfect square. `O(1)` per position.

For all queries the arithmetic takes `O(N)` time on the bounded input integers. Let `I` be the input length in bytes. Simple C++ and Java retain `O(N)` answer characters; simple Go streams through bounded library buffers. Simple Python and Rust retain the whole input and use `O(I + N)` space. Optimized C++ and Rust stream with bounded I/O buffers; optimized Python uses 4096-byte input/output chunks and an unfinished token, also bounded for legal positions. These storage costs are separate from the `O(1)` arithmetic per query.

Pitfalls:

- `8(K − 1) + 1` reaches about `1.7·10¹⁰`, beyond 32 bits;
- a floating-point square root can be off by one near large squares, so
  it has to be corrected with exact integer checks.

The answers were compared with a separately written solution on every
position from 1 to 65535, on random positions and on positions next to
the ones.

## Optimized solutions

`1209_math_optimized.py`. Keep the exact isqrt test: K is selected iff 8*(K-1)+1 is a perfect square. The reader now uses 4096-byte blocks and carries incomplete tokens. Extend an output bytearray with a digit and separator together, flushing at 4096 bytes; do not retain all queries or answers. A final newline also handles an exactly full output block. Bounded input integers give O(N) arithmetic work with bounded I/O buffers; no floating-point rounding or answer table. Raw output and os._exit(0) are inside main.

Current exact-source CPython 3.12 x64 Accepted #11327504 records 0.125 s / 748 KB. The saved 2026-11-20 comparison gives time rank 7/209 and memory rank 23/209; below 1024 KB only time is required. It qualifies under the shared [rating criteria](../../RATING_CRITERIA.md), with no separate first-place target or retained asterisk. The preserved simple Python #11283626 also takes 0.125 s, with 6556 KB: the current optimized run ties its time and lowers recorded memory.

Historical optimized CPython 3.12 runs are separate pairs: #11326663 at 0.156 s / 1076 KB (saved time rank 21/209, memory rank 32/209), and #11303724 at 0.218 s / 492 KB. They are not the measurement or exact-source receipt of the currently published file. Do not combine their best time and memory into a new pair or infer a speed guarantee from judge variation.

The optimized solutions (C++, Rust) parse the positions by hand and
write each answer as two bytes, a digit and a separator, instead of
collecting the answers in a string: C++ with `getchar` and `putchar`,
Rust from a 1 KB input buffer into a `BufWriter`. The test is the same.
C++: 0.031 s instead of 0.062 s and 84 KB instead of 388 KB; Rust:
188 KB instead of 3160 KB, with the same time.

## Language notes

- Python uses `math.isqrt`, which is exact; the other languages correct
  the floating-point root with integer comparisons.

The cached exact-source audit qualifies optimized C++, Python and Rust, and simple Go/Java. Simple C++, Python and Rust remain unstarred teaching sources even where they miss the numerical target. Go/Java require both metrics at their recorded memory; optimized C++/Python/Rust require time only. Go and Rust use the applicable exact-compiler reference comparisons from the shared policy.

## Checking

`tests/tests.json` uses `tokens`: compare the N output digits in order, ignoring whitespace and line breaks; extra or missing tokens fail. The own example covers both digits and adjacent block starts. Other fixtures cover maximum query counts, large discriminants, repeated queries, all small positions and long zero runs.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|------------|
| [1209_math.cpp](1209_math.cpp) | G++ 13.2 x64 | math | O(N) time; O(N) output | AC | 0.062 s | 388 KB | 11283621 |
| [1209_math.go](1209_math.go) | Go 1.14 x64 | math | O(N) time; bounded I/O buffers | AC | 0.062 s | 2664 KB | 11283625 |
| [1209_math.java](1209_math.java) | Java 1.8 | math | O(N) time; O(N) output | AC | 0.062 s | 1372 KB | 11283627 |
| [1209_math.py](1209_math.py) | Python 3.12 x64 | math | O(N) time; O(I + N) space | AC | 0.125 s | 6556 KB | 11283626 |
| [1209_math.rs](1209_math.rs) | Rust 1.75 x64 | math | O(N) time; O(I + N) space | AC | 0.015 s | 3160 KB | 11283628 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|------------|
| [1209_math_optimized.cpp](1209_math_optimized.cpp) | G++ 13.2 x64 | math | O(N) time; bounded I/O buffers | AC | 0.031 s | 84 KB | 11303960 |
| [1209_math_optimized.py](1209_math_optimized.py) | Python 3.12 x64 | math | O(N) time; bounded I/O buffers | AC | 0.125 s | 748 KB | 11327504 |
| [1209_math_optimized.rs](1209_math_optimized.rs) | Rust 1.75 x64 | math | O(N) time; bounded I/O buffers | AC | 0.015 s | 188 KB | 11303961 |
