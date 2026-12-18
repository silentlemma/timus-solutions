# 1336. A square-cube identity for every input

[Timus 1336](https://acm.timus.ru/problem.aspx?space=1&num=1336) · difficulty 123 · math

Original problem by Den Raskovalov, from the Tenth Team Programming Championship for Schoolchildren of the Sverdlovsk Region, October 16, 2004.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

Write a whole number n, 1 ≤ n ≤ 10⁹, as the ratio of a square to a cube:
find whole numbers m and k from 1 to 10¹⁰⁰ with m² = k³ · n. Any such
pair is accepted.

Time limit: 1 second. Memory limit: 64 MB.

## Input

The number n.

## Output

m on the first line and k on the second.

## Checking

The checker requires one decimal integer per line and accepts any m and k from 1 to 10¹⁰⁰ with m² = k³ · n.

## Examples

### Example 1

Input:

```
7
```

Output:

```
49
7
```

### Example 2

Input:

```
13
```

Output:

```
169
13
```

## Solution

Take k = n and m = n². Then m² = n⁴ = n³ · n. So a pair always exists,
which is also why the problem always has a solution. `O(1)`.

Pitfalls:

- m reaches 10¹⁸, which needs a 64-bit integer (test 03);
- any pair satisfying the equation is valid; the displayed examples use the construction m=n², k=n.

## Optimized solutions

The optimized Java solution reads n byte by byte from `System.in`
instead of creating a `Scanner`, whose regular expressions and locale
data are the main cost of a program that does one multiplication; n²
still fits in `long`, since it is at most 10¹⁸.

### Measured gains

Current paired Accepted measurements belong to the solution tables. A one-tick timing difference does not establish a portable speed improvement, and cross-runtime observations do not isolate an implementation change. Keep the meaningful readable references alongside the distinct accepted variants.

- optimized Java implementation: time reduction +0.00%; memory reduction
  +77.24%; base: basic Java implementation.

The entries below use the shared [rating criteria](../../RATING_CRITERIA.md) and exact-source Accepted evidence. Earlier performance discussions describe historical runs and snapshots, not a separate current admission rule. Meaningful simple versions and earlier distinct implementations remain available.

optimized Go implementation. Use direct typed conversion over a 256-byte refill buffer and compact output with complete writes. Signed integer conversion accumulates negative values directly, including the signed minimum; no reflection-based input or generic output dispatch is needed. Specialize token conversion and numeric output to the types actually used, removing unused generic branches while retaining the algorithm and comments.

## Language notes

The current Go implementation already has verified exact-source Accepted evidence, recorded in its solution row. Naming its buffer capacities changed neither their values nor the construction algorithm; no submission remains pending for this revision.

Current table roles follow the [implementation policy](../../IMPLEMENTATION_POLICY.md). The basic table preserves readable solutions and useful different algorithms; a qualifying basic already closes its language. Separate optimized rows are selected by recorded time first and lower memory at equal time. Historical tuning names do not override the table roles.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1336_math.cpp](1336_math.cpp) | G++ 13.2 x64 | math | O(1) | AC | 0.015 s | 128 KB | 11285033 |
| [1336_math.go](1336_math.go) | Go 1.14 x64 | math | O(1) | AC | 0.031 s | 1068 KB | 11285034 |
| [1336_math.java](1336_math.java) | Java 1.8 | math | O(1) | AC | 0.093 s | 1564 KB | 11285036 |
| [1336_math.py](1336_math.py) | Python 3.12 x64 | math | O(1) | AC | 0.062 s | 352 KB | 11285035 |
| [1336_math.rs](1336_math.rs) | Rust 1.75 x64 | math | O(1) | AC | 0.015 s | 240 KB | 11285038 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1336_math_optimized.java](1336_math_optimized.java) | Java 1.8 | math | O(1) | AC | 0.093 s | 356 KB | 11304378 |
| [1336_parsing_optimized.go](1336_parsing_optimized.go) | Go 1.14 x64 | parsing | O(1) | AC | 0.015 s | 856 KB | 11331001 |
