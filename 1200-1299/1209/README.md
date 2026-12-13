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

## Checking

`tests/tests.json` uses `tokens`: compare the N output digits in order, ignoring whitespace and line breaks; extra or missing tokens fail. The own example covers both digits and adjacent block starts. Other fixtures cover maximum query counts, large discriminants, repeated queries, all small positions and long zero runs.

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
- here the discriminant is below `2^34` and exactly representable in binary64;
  a correctly rounded square root cannot cross an integer boundary in this range.
  The retained integer correction is defensive; the final exact square test decides membership.

The answers were compared with a separately written solution on every
position from 1 to 65535, on random positions and on positions next to
the ones.

## Optimized solutions

**Python.** Keep the exact isqrt test: K is selected iff 8*(K-1)+1 is a perfect square. The reader now uses 4096-byte blocks and carries incomplete tokens. Extend an output bytearray with a digit and separator together, flushing at 4096 bytes; do not retain all queries or answers. A final newline also handles an exactly full output block. Bounded input integers give O(N) arithmetic work with bounded I/O buffers; no floating-point rounding or answer table. Raw output and os._exit(0) are inside main.

The optimized C++ source still uses the corrected floating square root and exact integer comparisons. It now parses through a 16 KB `fread` buffer and emits digit/separator pairs through a 4 KB `fwrite` buffer, instead of the retained basic version's `scanf` input and accumulated answer string printed with `fputs`. Tokens may cross refills; the answer string is not retained in full. Arithmetic and order are unchanged, with O(N) work for bounded-width positions and O(B) storage for fixed buffers. Individual judge runs do not isolate a causal speedup. Rust keeps its 1 KB input buffer and `BufWriter`.

## Language notes

- Python uses `math.isqrt`, which is exact; the other languages correct the floating-point root with integer comparisons.

The simple Go and Java implementations already meet the performance criteria and serve both roles. Separate optimized C++, Python and Rust implementations are retained alongside their readable bases.

Paired table comparisons with the shared time floor: C++: lower recorded time and memory; Python: lower recorded time and memory; Rust: equal comparison time and lower recorded memory. These observations support the retained roles; specialized parsing/output adds implementation detail, and individual runs do not establish repeatable causal speedups.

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
| [1209_math_optimized.cpp](1209_math_optimized.cpp) | G++ 13.2 x64 | math | O(N) time; bounded I/O buffers | AC | 0.015 s | 96 KB | 11340794 |
| [1209_math_optimized.py](1209_math_optimized.py) | Python 3.12 x64 | math | O(N) time; bounded I/O buffers | AC | 0.078 s | 780 KB | 11335137 |
| [1209_math_optimized.rs](1209_math_optimized.rs) | Rust 1.75 x64 | math | O(N) time; bounded I/O buffers | AC | 0.015 s | 188 KB | 11303961 |
