# 1352. Indexing known Mersenne-prime exponents

[Timus 1352](https://acm.timus.ru/problem.aspx?space=1&num=1352) · difficulty 132 · number_theory

Original problem by Vladimir Yakovlev, from the School Championship, March 2005.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

A Mersenne prime is a prime of the form 2^p − 1. Given T queries, each
a number N ≤ 38, print the exponent p of the N-th Mersenne prime in
increasing order.

Time limit: 1 second. Memory limit: 64 MB.

## Input

T, then T lines with N.

## Output

T lines with the exponents.

## Checking

Repository tests compare the output tokens exactly; whitespace between tokens is insignificant.

## Examples

### Example 1

Input:

```
4
1
4
8
38
```

Output:

```
2
7
31
6972593
```

## Solution

No program can find these primes in a second: the 38th exponent is
6 972 593, and checking even one number of that size takes a lot of
computation. The order of the first 38 Mersenne primes was settled long
ago, so the solutions keep the list of their exponents as a constant
table and answer each query by indexing it. `O(T)`.

Pitfalls:

- N counts from 1: the first Mersenne prime is 2² − 1 = 3, exponent 2
  (test 03);
- all exponents fit in 32-bit integers.

The retained table is the first 38 entries of the named scientific sequence [OEIS A000043](https://oeis.org/A000043), the exponents of Mersenne primes. It is an identified published sequence rather than a custom pregenerated answer payload; no task-local search for those primes is claimed by this implementation.

Read the exponents in order, from left to right and top to bottom. For query N, return the value at zero-based index N−1.

```text
2 3 5 7 13 17 19 31 61 89
107 127 521 607 1279 2203 2281 3217 4253 4423
9689 9941 11213 19937 21701 23209 44497 86243 110503 132049
216091 756839 859433 1257787 1398269 2976221 3021377 6972593
```

## Optimized solutions

The current Java pair records lower time and memory than its basic counterpart. Go records equal comparison time with lower memory; Rust also ties its basic comparison time after applying the shared 0.015-second floor and uses less recorded memory. Each comparison uses the exact source-specific Accepted pair listed in the tables. These are whole-program observations, not proof of a stable hardware-independent speedup.

The optimized Rust source uses the same fixed exponent table and direct C-runtime integer I/O. The readable Rust version uses standard buffered line iteration and formatted output. Both now stream the query batch; their source-specific paired measurements belong in the tables.

The entries below use the shared [rating criteria](../../RATING_CRITERIA.md) and exact-source Accepted evidence. Earlier performance discussions describe historical runs and snapshots, not a separate current admission rule. Meaningful simple versions and earlier distinct implementations remain available.

optimized Go implementation. Use direct typed conversion over a 256-byte refill buffer and compact output with complete writes. Signed integer conversion accumulates negative values directly, including the signed minimum; no reflection-based input or generic output dispatch is needed. Specialize token conversion and numeric output to the types actually used, removing unused generic branches while retaining the algorithm and comments. Convert complete digit runs within the current input block, keeping the cursor local until a token or block boundary. Negative accumulation handles the full signed minimum and removes a sign branch or byte-reader call per digit; EOF and optional signs are preserved.

optimized Java implementation. Keep the same 38 Mersenne-prime exponents, with their OEIS citation. Parse queries and format answers through reusable 1 KiB byte buffers, avoiding StreamTokenizer, character decoding and temporary decimal strings. Write the final buffered bytes before Runtime.halt(0). The query count need not fit in either buffer: processing is streamed. The readable standard-library implementation is preserved.

Each distinct optimized source must qualify using its own exact-source Accepted. Keep time and memory paired from one actual submission. Judge timing variation does not prove a stable general speedup.

## Language notes

The readable CPython implementation now processes query lines and writes each answer incrementally. Its own current source-matched receipt is listed in the table; earlier whole-input trials do not certify the revised bytes. A qualifying basic implementation closes Python without an optimized duplicate.

Rust uses the documented same-language fallback with three eligible older-compiler rivals. Each Rust source is assessed using its own current table measurements; the cohort is not empty and no peerless qualitative exception is needed.

The fixed 38-entry table uses O(1) space. Every version processes queries and answers incrementally; none retains an O(T) answer container. C++/Go/Java use bounded stream buffers. Basic Go additionally retains the count string of length W, using O(W) storage; optimized Go/Rust discard it in bounded space. Basic Python and Rust keep only the current line, with peak O(B+W) input/output storage for bounded stream buffers B and the longest physical input line W, including the count line. The first count record is consumed without narrowing: C++/Java and optimized Go/Rust discard its token, basic Go reads a string, and basic Python/Rust skip its line; on valid input, the remaining records are exactly the T queries. The lookup work is O(T), and full byte-input work is O(I+T) for I input bytes.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1352_number_theory.cpp](1352_number_theory.cpp) | G++ 13.2 x64 | number_theory | O(T) | AC | 0.015 s | 116 KB | 11340287 |
| [1352_number_theory.go](1352_number_theory.go) | Go 1.14 x64 | number_theory | O(T) | AC | 0.015 s | 1124 KB | 11340838 |
| [1352_number_theory.java](1352_number_theory.java) | Java 1.8 | number_theory | O(T) | AC | 0.078 s | 592 KB | 11340288 |
| [1352_number_theory.py](1352_number_theory.py) | Python 3.12 x64 | number_theory | O(T) | AC | 0.062 s | 384 KB | 11340295 |
| [1352_number_theory.rs](1352_number_theory.rs) | Rust 1.75 x64 | number_theory | O(T) | AC | 0.015 s | 220 KB | 11340290 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1352_number_theory_optimized.rs](1352_number_theory_optimized.rs) | Rust 1.75 x64 | number_theory | O(T) time; O(1) auxiliary space | AC | 0.015 s | 56 KB | 11340841 |
| [1352_parsing_optimized.go](1352_parsing_optimized.go) | Go 1.14 x64 | parsing | O(T) | AC | 0.015 s | 796 KB | 11340847 |
| [1352_number_theory_parsing_optimized.java](1352_number_theory_parsing_optimized.java) | Java 1.8 | number_theory, parsing | O(T) time; O(1) auxiliary space | AC | 0.046 s | 476 KB | 11340291 |
