# 1146. The sub-rectangle with the largest sum in a square array

[Timus 1146](https://acm.timus.ru/problem.aspx?space=1&num=1146) · difficulty 79 · dp

Original problem on Timus; its author and source are not given.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

Given an `N × N` array, `1 ≤ N ≤ 100`, of integers from −127 to 127, find the
largest sum of a sub-rectangle, that is of a block of at least `1 × 1`
neighbouring rows and columns.

Time limit: 0.5 seconds. Memory limit: 64 MB.

## Input

The first line contains only `N`. The following `N²` integers give the matrix in row-major order, separated by arbitrary whitespace.

## Output

The largest sum.

## Checking

Repository tests use exact token comparison (`tests/tests.json`).
One integer sum must match the reference; whitespace is insignificant.
The rectangle is nonempty, so an all-negative input does not admit zero.

## Examples

### Example 1

Input:

```
3
2 -5 4
-1 3 -2
6 -4 1
```

Output:

```
7
```

## Solution

Fix the top row of the rectangle and move the bottom row down one row at
a time, keeping for every column the sum of its cells between the two
rows. For a fixed pair of rows, the best rectangle is the best run of
neighbouring columns in that list of column sums, which Kadane's scan
finds in one pass: keep the best sum of a run ending at the current
column, restarting at the column when the run so far is negative. The
column sums for the next bottom row are the old ones plus one row, so
each pair of rows costs `O(N)` and the whole search `O(N³)`, about half a
million steps for `N = 100`.

Pitfalls:

- the rectangle must not be empty: when all numbers are negative the
  answer is the largest one, not `0`, so the best value starts at a cell
  of the array;
- the numbers can be spread over lines in any way, so they are read as a
  stream of tokens;
- sums do not exceed `100² · 127`, which fits in 32 bits.

Enumerating every rectangle with a two-dimensional prefix-sum table provides an independent oracle for small matrices. The bundled runner uses saved expected answers and the declared basic C++ reference on generated inputs; it does not itself run that separate exhaustive oracle.

## Optimized solutions

optimized Python implementation. Use signed-short vertical prefix arrays: N≤100 and entries −127..127 keep each prefix within ±12700. Each row-band is obtained by subtracting two prefix rows, then Kadane finds its best nonempty interval. Sum of all positive cells in a band is a sound upper bound; skip only bands that cannot beat the incumbent, handling all-nonpositive matrices separately. Parse 512-byte chunks and release the final token batch/row. O(N³) worst-case time, O(N²) storage; no heuristic pruning or empty rectangle. The incremental-column DP remains.

The separate earlier Python alternative uses a4096-byte reader, signed-byte rows and map-based column additions. The prefix-array alternative uses a512-byte reader and signed-short vertical prefixes. Rust uses manual BufRead parsing, a flat i8 matrix and a reused column-sum vector. Packing changes storage constants, not the O(N^2) matrix bound; the alternatives retain O(N^3) worst-case work.

## Language notes

Current admission uses the shared [rating criteria](../../RATING_CRITERIA.md):
ordinary top-ten/top-15% comparisons or the exact-compiler small-cohort
reference when applicable, with time only below 1 MiB. A 30% gain and a
separate first-place language target are not admission criteria. Keep
meaningful teaching versions without optimization-target stars.

- All languages run the same scan.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|------------|
| [1146_dp.cpp](1146_dp.cpp) | G++ 13.2 x64 | dp | O(N³) | AC | 0.015 s | 248 KB | 11279486 |
| [1146_dp.go](1146_dp.go) | Go 1.14 x64 | dp | O(N³) | AC | 0.031 s | 1308 KB | 11279491 |
| [1146_dp.java](1146_dp.java) | Java 1.8 | dp | O(N³) | AC | 0.078 s | 620 KB | 11279494 |
| [1146_dp.py](1146_dp.py) | Python 3.12 x64 | dp | O(N³) | AC | 0.187 s | 1372 KB | 11279492 |
| [1146_dp.rs](1146_dp.rs) | Rust 1.75 x64 | dp | O(N³) | AC | 0.015 s | 372 KB | 11279497 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|------------|
| [1146_dp_optimized.py](1146_dp_optimized.py) \* | Python 3.12 x64 | dp | O(N³) | AC | 0.171 s | 632 KB | 11303714 |
| [1146_dp_prefix_sums.py](1146_dp_prefix_sums.py) | Python 3.12 x64 | dp, prefix_sums | O(N³) time; O(N²) storage | AC | 0.14 s | 940 KB | 11335768 |
| [1146_dp_optimized.rs](1146_dp_optimized.rs) \* | Rust 1.75 x64 | dp | O(N³) | AC | 0.046 s | 212 KB | 11303715 |

\* Both starred optimized alternatives are Accepted but miss current
criteria: old Python misses its ordinary time rank; Rust misses the
small-cohort time reference. Both use less than 1 MiB, so memory is
not an admission metric. The prefix-array Python source passes by
time. Retained Rust/C++/Java bases pass time-only comparisons, Go
passes both small-cohort metrics; teaching Python remains unstarred
despite missing its required metrics.
