# 1142. Counting the orderings with ties of N objects

[Timus 1142](https://acm.timus.ru/problem.aspx?space=1&num=1142) · difficulty 155 · combinatorics

Original problem on Timus; its author and source are not given.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

Between any two of `N` comparable objects one of `a = b`, `a < b`,
`b < a` holds. Count the different ways to order `N` objects in this
sense, allowing ties: for three objects there are 13, from
`a = b = c` to `c < b < a`. Answer this for several `N` from 2 to 10; the
input ends with `-1`.

Time limit: 1 second. Memory limit: 64 MB.

## Input

Values of `N`, one per line, then `-1`.

## Output

The count for each `N`, one per line.

## Checking

Repository tests compare the output tokens exactly; whitespace between tokens is insignificant.

## Examples

### Example 1

Input:

```
4
6
-1
```

Output:

```
75
4683
```

## Solution

An ordering with ties is a sequence of groups of equal objects, the
groups strictly increasing. Look at the first group: it is any nonempty
set of `k` objects, chosen in `C(n, k)` ways, and the remaining `n − k`
objects form an ordering with ties of their own. So with `a(0) = 1`

`a(n) = Σ_{k=1..n} C(n, k)·a(n − k)`.

These are the ordered Bell (Fubini) numbers 1, 1, 3, 13, 75, 541, …; the
largest needed, `a(10) = 102247563`, fits in 32 bits. The table is built
once with Pascal's triangle, and each query is a lookup. `O(10²)` to build.

Pitfalls:

- the input has no count; read until `-1`;
- the same `N` may be asked several times.

The values were compared with the independent formula
`a(n) = Σ k!·S(n, k)` with Stirling numbers of the second kind, and for
`n ≤ 6` with a listing of all orderings.

## Optimized solutions

All implementations compute weak-order counts at runtime and answer queries until −1. The number of queries is not bounded by the statement, so input and output are processed incrementally with answer buffering bounded independently of the batch size. Readable Python iterates input lines and writes each answer through standard buffered stdout. Readable Rust uses BufRead lines and a BufWriter. Readable Java uses a PrintWriter with bounded standard buffering. Optimized Java flushes a reused StringBuilder at 4096 characters; an answer has at most ten characters, so at most 4105 live characters are retained. The readable Pascal-matrix recurrence and its comments remain.

Compact Go retains the same recurrence and 11×11 Pascal matrix, but uses bounded 256-byte input and 64-byte output buffers with Go 1.14 syscall.Read/Write, handling interrupted calls and partial writes. Java and Rust instead generate each binomial row incrementally, choose=choose·(n−k+1)/k, retaining only L+1 answer counts for L=10. Java uses a refillable 1 KB byte reader instead of Scanner; Rust uses C-runtime getchar/putchar with no pointer arguments and the Windows msvcrt link. After applying the shared timing floor, the two Go receipts tie in time and the compact version uses less memory. The optimized Java and Rust receipts record both lower comparison time and lower memory than their respective basics. These are paired single-run observations, not guaranteed speedups; exact current measurements remain in the tables.

## Language notes

Let Q be the number of queries, I the physical input bytes, B the emitted output bytes and H the longest current input record. The recurrence costs O(L²); queries cost O(1) each for the allowed sizes, and complete byte processing costs O(L²+I+B). Readable versions retain O(L²) recurrence data; line-based Python/Rust additionally retain the current line, O(H), and a conservative reader allowance O(H) also covers Java's Scanner. Retained answer storage is bounded independently of Q. C++ and ordinary Go use bounded I/O buffers; compact Go adds only fixed buffers to its O(L²) matrix. Compact Java/Rust retain O(L) counts and bounded buffers. Under ordinary bounded-width records these bounds are independent of Q in memory.

The shared [rating criteria](../../RATING_CRITERIA.md) use source-matched Accepted pairs. Raw sub-tick measurements remain in the tables while the comparison floor is applied only by the policy. Readable teaching versions remain without unnecessary duplicate files. A runtime or library change is not a portable causal speed guarantee. No offline answer table is embedded: all counts are derived from the recurrence.

`tests/test_counts.py` checks independent Stirling/surjection identities and stored values. Full compiler-version suites include every allowed query size, sentinel-only input, repeated queries and a generated stream of 100000 largest-size queries. That count is a regression parameter, not a new input limit.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1142_combinatorics.cpp](1142_combinatorics.cpp) | G++ 13.2 x64 | combinatorics | O(L²+I+B) time; O(L²) space | AC | 0.001 s | 128 KB | 11279451 |
| [1142_combinatorics.go](1142_combinatorics.go) | Go 1.14 x64 | combinatorics | O(L²+I+B) time; O(L²) space | AC | 0.001 s | 1084 KB | 11279453 |
| [1142_combinatorics.java](1142_combinatorics.java) | Java 1.8 | combinatorics | O(L²+I+B) time; O(L²+H) space | AC | 0.078 s | 1596 KB | 11341179 |
| [1142_combinatorics.py](1142_combinatorics.py) | Python 3.12 x64 | combinatorics | O(L²+I+B) time; O(L²+H) space | AC | 0.046 s | 304 KB | 11341184 |
| [1142_combinatorics.rs](1142_combinatorics.rs) | Rust 1.75 x64 | combinatorics | O(L²+I+B) time; O(L²+H) space | AC | 0.031 s | 212 KB | 11341186 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1142_combinatorics_optimized.java](1142_combinatorics_optimized.java) | Java 1.8 | combinatorics | O(L²+I+B) time; O(L) space | AC | 0.062 s | 408 KB | 11341210 |
| [1142_combinatorics_optimized.rs](1142_combinatorics_optimized.rs) | Rust 1.75 x64 | combinatorics | O(L²+I+B) time; O(L) space | AC | 0.001 s | 44 KB | 11341228 |
| [1142_combinatorics_optimized.go](1142_combinatorics_optimized.go) | Go 1.14 x64 | combinatorics | O(L²+I+B) time; O(L²) space | AC | 0.015 s | 272 KB | 11325652 |

