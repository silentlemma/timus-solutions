# 1028. Counting points below and to the left of each point

[Timus 1028](https://acm.timus.ru/problem.aspx?space=1&num=1028) · difficulty 265 · fenwick, segment_tree

Original problem from the Third Ural Collegiate Team Programming Championship, 1999.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

`N` distinct points, `1 ≤ N ≤ 15000`, have integer coordinates `0 ≤ x, y ≤ 32000`. They arrive in increasing `y`, then increasing `x` for equal `y`. A point's level is the number of other points with `x' ≤ x` and `y' ≤ y`. Count the points at every level from 0 to `N − 1`. Time limit: 0.25 seconds. Memory limit: 64 MB.

## Input

`N`, followed by `N` lines `x y` in the stated order; no two points coincide.

## Output

`N` lines, giving the counts of levels 0, 1, …, `N − 1`.

## Checking

The output is compared token by token; extra whitespace does not matter.

## Examples

### Example 1

Input:

```
6
2 0
6 0
0 2
4 2
4 4
1 6
```

Output:

```
2
2
1
1
0
0
```

### Example 2

Input:

```
1
32000 32000
```

Output:

```
1
```

## Solution

At the current point, every earlier point already has `y′ ≤ y`.
A later point either has larger `y`, or equal `y` and larger `x`, so it
cannot contribute. The level is therefore the number of previous points
with `x′ ≤ x`.

Use a Fenwick tree of frequencies over `x = 0..32000`. Shift `x` by one:
query the prefix ending at `x + 1`, increment that level's histogram cell,
then insert this point. A Fenwick cell stores a suffix of its index
prefix; repeatedly clearing the lowest set bit partitions the queried
prefix into disjoint intervals. An insertion visits precisely the cells
whose intervals contain its index. Thus each query counts exactly the
required previous points. Querying before inserting excludes the point
itself. Equal-`y` points are processed immediately, not as a batch, since
the earlier points on the same row must count.

Time is `O(C + N log C)`, `C = 32001`, and the tree plus histogram use
`O(C + N)` cells. The original C++ segment tree is also retained: it
queries `[0, x + 1)` and inserts `x` with the same ordering argument.
Its asymptotic bound is the same, with a larger tree. All six original
Accepted sources are preserved without byte changes.

The `C` term accounts for zero-initializing the tree before processing
points. `C` is fixed for this problem; the expanded bound exposes that
initialization work when treating the coordinate domain as a parameter.

## Optimized solutions

C++ and Rust use unsigned 16-bit cells for both the Fenwick tree and the histogram. Each counter is bounded by N ≤ 15000. The prefix sum uses a wider accumulator. At the maximum size these arrays need 2 × (32002 + 15000) = 94004 bytes, excluding I/O and allocator overhead. Both keep O(C + N log C) time and O(C + N) counters.

## Language notes

The compact C++ version refills a small buffer. Both Rust versions retain the input text. Basic Rust collects parsed numbers in a vector and builds the output string. Compact Rust parses tokens lazily and writes through a buffered writer. Python retains split input, x-coordinate references and the final output string. Add the sizes of these buffers to the counter storage.

In the recorded runs, the compact Fenwick trees in C++ and Rust reduced both time and memory compared with their basic counterparts.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1028_fenwick.cpp](1028_fenwick.cpp) | G++ 13.2 x64 | fenwick | O(C + N log C), C = 32001 | AC | 0.031 s | 348 KB | 11278320 |
| [1028_fenwick.go](1028_fenwick.go) | Go 1.14 x64 | fenwick | O(C + N log C), C = 32001 | AC | 0.046 s | 1512 KB | 11278322 |
| [1028_fenwick.java](1028_fenwick.java) | Java 1.8 | fenwick | O(C + N log C), C = 32001 | AC | 0.093 s | 888 KB | 11278326 |
| [1028_fenwick.py](1028_fenwick.py) | Python 3.12 x64 | fenwick | O(C + N log C), C = 32001 | AC | 0.109 s | 3644 KB | 11278325 |
| [1028_fenwick.rs](1028_fenwick.rs) | Rust 1.75 x64 | fenwick | O(C + N log C), C = 32001 | AC | 0.031 s | 1076 KB | 11278327 |
| [1028_segment_tree.cpp](1028_segment_tree.cpp) | G++ 13.2 x64 | segment_tree | O(C + N log C), C = 32001 | AC | 0.031 s | 472 KB | 11278321 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1028_fenwick_optimized.cpp](1028_fenwick_optimized.cpp) | G++ 13.2 x64 | fenwick | O(C + N log C), C = 32001 | AC | 0.015 s | 228 KB | 11342436 |
| [1028_fenwick_optimized.rs](1028_fenwick_optimized.rs) | Rust 1.75 x64 | fenwick | O(C + N log C), C = 32001 | AC | 0.015 s | 584 KB | 11342440 |
