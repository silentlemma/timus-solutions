# 1000. Sum of two integers

[Timus 1000](https://acm.timus.ru/problem.aspx?space=1&num=1000) · difficulty 16 · math

Original problem by Pavel Atnashev.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

**Current Accepted receipts.** These revised files now have their own source-matched Accepted: `1000_math_optimized.go` — #11334922, 0.015 s / 284 KB; `1000_math_optimized.py` — #11334930, 0.031 s / 496 KB; `1000_math_optimized.rs` — #11334936, 0.015 s / 44 KB. The tables use the time and memory from each single listed submission. Comparisons and rank observations labelled historical below refer to earlier receipts and do not override the current tables. Readable basic versions remain.

**Current rating check (saved cohorts).** Covered language families: cpp, go, java, python, rust. Memory below 1024 KB is ignored; at or above 1024 KB both time and memory are checked. Basic teaching versions are retained regardless of speed when another source covers the language.

## Task

Two integers `a` and `b` are given. Output their sum `a + b`.

The original problem does not state bounds for `a` and `b`; the fixed-width
solutions use 64-bit integers, so both operands and their sum must fit in a
signed 64-bit integer.

Time limit: 1 second. Memory limit: 64 MB.

## Input

Two integers `a` and `b`, separated by whitespace (a space or a line break).

## Output

One integer: `a + b`.

## Checking

The output is compared token by token; extra whitespace does not matter.

## Examples

### Example 1

Input:

```
2 3
```

Output:

```
5
```

### Example 2

Input:

```
2000000000 2000000000
```

Output:

```
4000000000
```

## Solution

Read the two numbers and print their sum. The addition uses `O(1)` time and
space for 64-bit operands; this is the arithmetic bound shown in the tables.

Including input processing, let `L` be the input length. For bounded 64-bit
operands, reading and writing take `O(L)` time. Both Python versions and the
simple Rust version keep the whole input and use `O(L)` space; the streaming
versions use constant-sized storage. Python also accepts larger integers:
adding operands of at most `D` digits takes `O(D)` time and space, and decimal
conversion has an additional size-dependent cost.

Pitfalls:

- the sum of two values that fit in 32 bits may not fit in 32 bits, so a
  64-bit type is used for both operands and the result;
- the numbers are read as whitespace-separated tokens, so it does not matter
  whether they are on one line or on two.

## Optimized solutions

`1000_math_optimized.go`. The sum still uses two int64 operands and constant storage. Use bounded 256-byte input and 64-byte output buffers with Go 1.14 syscall.Read/Write, retrying EINTR and partial writes and handling zero-byte EOF. This removes fmt/bufio/os.File initialization overhead. Linux tests and Windows cross-builds establish functional/build checks; the paired memory figures below come from our own exact Windows judge Accepted. Preserve the readable teaching source.

Compared with `1000_math.go`: time 0.015 s → 0.015 s; memory 1060 KB → 284 KB (#11334922).

The optimized Java solution parses the two numbers byte by byte from
`System.in` instead of using `Scanner`: 0.046 s instead of 0.078 s and
336 KB instead of 1548 KB.

The additional Python version reads raw bytes without the decoded input string,
flushes its answer explicitly and exits without normal interpreter teardown.
Its source-matched Accepted #11334930 is 0.031 s / 496 KB, versus the simple
Python #11277410 at 0.078 s / 132 KB: the recorded time is 60.3% lower,
while memory increases. Keep the small, readable base as well. Rust parses
and prints signed integers through the C runtime without Rust input/output
strings or formatting. Its Accepted #11334936 uses 44 KB versus 228 KB
for base #11303841, an 80.7% reduction. Both retain the addition algorithm
with the input-storage costs described above. These paired runs do not
establish a portable causal speedup. The optimized Python version meets
the shared [rating criteria](../../RATING_CRITERIA.md) in the cached audit
and is unstarred; below 1024 KB only its time ranking is compared.

## Language notes

- **C++**: `long long` and `scanf("%lld %lld")`.
- **Go**: `int64` with `fmt.Scan`, which skips any whitespace.
- **Python**: integers have arbitrary precision; reading all tokens with
  `sys.stdin.read().split()` copes with any line layout.
- **Java**: the simple solution uses `long` and `Scanner`.
- **Rust**: read the whole input into a `String`, split on whitespace and parse
  `i64`.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|------------|
| [1000_math.cpp](1000_math.cpp) | G++ 13.2 x64 | math | O(1) | AC | 0.015 s | 124 KB | 11303840 |
| [1000_math.go](1000_math.go) | Go 1.14 x64 | math | O(1) | AC | 0.015 s | 1060 KB | 11277409 |
| [1000_math.java](1000_math.java) | Java 1.8 | math | O(1) | AC | 0.078 s | 1548 KB | 11277412 |
| [1000_math.py](1000_math.py) | Python 3.12 x64 | math | O(1) | AC | 0.078 s | 132 KB | 11277410 |
| [1000_math.rs](1000_math.rs) | Rust 1.75 x64 | math | O(1) | AC | 0.001 s | 228 KB | 11303841 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|------------|
| [1000_math_optimized.java](1000_math_optimized.java) | Java 1.8 | math | O(1) | AC | 0.046 s | 336 KB | 11303693 |
| [1000_math_optimized.py](1000_math_optimized.py) | Python 3.12 x64 | math | O(1) | AC | 0.031 s | 496 KB | 11334930 |
| [1000_math_optimized.rs](1000_math_optimized.rs) | Rust 1.75 x64 | math | O(1) | AC | 0.015 s | 44 KB | 11334936 |
| [1000_math_optimized.go](1000_math_optimized.go) | Go 1.14 x64 | math | O(1) | AC | 0.015 s | 284 KB | 11334922 |
