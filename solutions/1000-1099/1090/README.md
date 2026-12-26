# 1090. The row of recruits that jumps the most: counting inversions

[Timus 1090](https://acm.timus.ru/problem.aspx?space=1&num=1090) · difficulty 366 · fenwick, binary_search

Original problem by Nikita Shamgunov, from the USU Open Collegiate Programming Contest, March 2001, Senior Session.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

There are `K` rows (`1 ≤ K ≤ 20`) of `N` recruits each (`2 ≤ N ≤ 10000`),
numbered by height from 1 (tallest) to `N`; each row is a permutation of
`1 … N`. Every recruit jumps once for each recruit standing before them
in the row with a larger number. Print the row with the most jumps in
total, the smallest such row on ties.

Time limit: 0.5 seconds. Memory limit: 64 MB.

## Input

`N` and `K`, then `K` lines with `N` numbers each.

## Output

The number of the row.

## Checking

The output is compared token by token; extra whitespace does not matter.

## Examples

### Example 1

Input:

```
4 3
1 3 2 4
4 3 2 1
4 3 2 1
```

Output:

```
2
```

## Solution

The total number of jumps in a row is the number of inversions of the
permutation: pairs of positions `i < j` with `a[i] > a[j]`. For `N = 10000`
the double loop is too slow, so count them while reading the row.
Before recruit `x` at position `i` there are `i` recruits, and the number
of those with a smaller number is a prefix count in a Fenwick tree over
the numbers `1 … N`; the jumps of `x` are `i` minus that count. Then add
`x` to the tree. `O(K · N log N)`.

The teaching Python version instead keeps earlier values in sorted
order. bisect returns the insertion index, so i-index earlier values
are greater and contribute that many inversions; then list.insert
shifts the suffix to keep it sorted. Values in a row are distinct.
Binary search costs O(log N), but shifting costs O(N) per insertion,
so K rows take O(K N^2) time. The current row list/slice uses O(N)
working words; this exact implementation also retains O(KN) parsed
input integers, separate from that working state.

Pitfalls:

- the maximum is N(N-1)/2=49 995 000, which fits signed 32 bits.
  Teaching C++/Go/Java/Rust use 64-bit totals; optimized C++ uses int
  and optimized Go native int safely within this bound. Python integers
  are unbounded.
- on ties the first row wins, so only a strictly larger total replaces
  the best one;
- the tree must be cleared for every row.

The answers were checked against inversion counts by merge sort, and for
`N ≤ 300` also by the double loop.

## Optimized solutions

C++ and Go retain the Fenwick algorithm with fixed-size input buffers. Each tree cell stores at most N and fits in 16 bits. Python replaces sorted-list insertion with Fenwick prefix queries and updates, reducing the bound from O(KN²) to O(KN log N), with O(N) working space. The Rust alternative uses a bounded native input buffer. Tokens up to 32 bytes stay inline; longer tokens use spill storage. Conversion preserves signed bounds, and the C entry point calls the solver and flushes output before returning. The ordinary-entry Rust version remains available as the basic implementation. The recorded optimized runs improve time, or tie time with lower memory, over their corresponding basic versions; single runs do not establish repeatable gains.

## Language notes

The sorted-list Python implementation illustrates direct inversion counting. The basic C++ implementation provides a readable Fenwick reference, and basic Java already supplies its qualifying run. The separate Fenwick Python implementation improves the algorithm, while optimized C++, Go and Rust reduce input and storage overhead. The solution tables contain the current source-matched Accepted pairs. Apply the shared [rating criteria](../../../docs/RATING_CRITERIA.md), including sparse cohorts, the time tick and the memory exception strictly below 1024 KB.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1090_binary_search.py](1090_binary_search.py) | PyPy 3.10 x64 | binary_search | O(K·N^2) | AC | 0.437 s | 20044 KB | 11279088 |
| [1090_fenwick.cpp](1090_fenwick.cpp) | G++ 13.2 x64 | fenwick | O(K·N log N) | AC | 0.156 s | 236 KB | 11279084 |
| [1090_fenwick.go](1090_fenwick.go) | Go 1.14 x64 | fenwick | O(K·N log N) | AC | 0.046 s | 1916 KB | 11279085 |
| [1090_fenwick.java](1090_fenwick.java) | Java 1.8 | fenwick | O(K·N log N) | AC | 0.125 s | 512 KB | 11279089 |
| [1090_fenwick.rs](1090_fenwick.rs) | Rust 1.75 x64 | fenwick | O(K·N log N) | AC | 0.015 s | 2120 KB | 11279090 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1090_fenwick_optimized.cpp](1090_fenwick_optimized.cpp) | G++ 13.2 x64 | fenwick | O(K·N log N) | AC | 0.015 s | 108 KB | 11345821 |
| [1090_fenwick_optimized.go](1090_fenwick_optimized.go) | Go 1.14 x64 | fenwick | O(K·N log N) | AC | 0.031 s | 828 KB | 11345824 |
| [1090_fenwick_optimized.py](1090_fenwick_optimized.py) | PyPy 3.10 x64 | fenwick | O(K·N log N) | AC | 0.156 s | 9076 KB | 11310319 |
| [1090_fenwick_implementation_optimized.rs](1090_fenwick_implementation_optimized.rs) | Rust 1.75 x64 | fenwick, implementation | O(K·N log N) | AC | 0.015 s | 232 KB | 11331115 |
