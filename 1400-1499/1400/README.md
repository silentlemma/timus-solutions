# 1400. Cellular Characters

[Timus 1400](https://acm.timus.ru/problem.aspx?space=1&num=1400) · difficulty 549 · graphs

Original problem by Vladimir Yakovlev, from the Twelfth Team Programming Championship for Schoolchildren of the Sverdlovsk Region, October 15, 2005.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

N ≤ 256 extra characters of a phone stand in a table with M columns,
filled row by row, the last row possibly short. The cursor moves left,
right, up and down; left and right also run on to the previous or next
row and from one end of the table to the other, while up from the first
row or down to a missing cell leaves it in place. Choose the starting
cell with the smallest average number of key presses to reach a
character, and print that average and the presses for every character.

Time limit: 1 second. Memory limit: 64 MB.

## Input

Integers N and M with 1 ≤ N ≤ 256 and 1 ≤ M ≤ min(N,20).

## Output

"Mean = X" with two digits after the point, then the N numbers of key
presses, M per line. Any best starting cell is accepted.

## Checking

The semantic checker requires `Mean = X`, with X equal to the minimum distance sum divided by N, formatted from binary64 to two decimal places. It then checks N integer distances, M per row except a short final row. The distances must be exactly one shortest-distance vector from an optimal start; other optimal starts are accepted. It does not require the particular example vector.

## Examples

### Example 1

Input:

```
6 4
```

Output:

```
Mean = 1.17
0 1 2 2
1 1
```

## Solution

Number the cells 0 … N − 1 row by row. Left and right are then i − 1
and i + 1 modulo N, up is i − M if that is a cell, and down is i + M if
that is a cell; otherwise the cursor stays. A breadth-first search from
every starting cell gives all its distances, and the start with the
smallest sum wins. `O(N²)`.

Pitfalls:

- with a single character the answer is Mean = 0.00 and one 0 (test 02);
- a mean like 13/8 = 1.625 is an exact tie at the second digit; the
  solutions print what C's printf prints, 1.62, so Java rounds the exact
  value of the double with BigDecimal instead of String.format (test 07);
- the forum reports tests beyond the stated bounds, such as 46 columns,
  so nothing is sized by them (test 06).

The tests are judged by a checker that asks for the smallest mean and
for distances that come from some starting cell with that mean.

## Optimized solutions

Go keeps the all-start BFS method but reuses one256-byte distance row, one256-byte queue and a256×4 byte neighbor table. The horizontal edges contain the N-cycle, so distances≤floor(N/2)≤128;255 safely marks unseen and vertex indices≤255 fit a byte. Reversal v↦N−1−v preserves horizontal and valid vertical edges, so equal-sum starts come in mirrored pairs. Search only ceil(N/2) starts, remember the best index, then rerun BFS once for its displayed row. The two decimal mean uses the same binary64 division and formatting as the base, including halfway rounding. Time O(N²), bounded O(N) working storage under N≤256; no new distance/queue allocation per start, fmt or string joins. The simpler Go file remains; C++/Java/Python reuse qualifying originals; Rust uses its separate optimized source.

Reuse the C++/Java/Python bases, not the Rust base. Rust has one exact-compiler rival with time limit 0.046 s, memory excluded below 1024 KB: optimized #11328701, 0.031 s / 264 KB, passes; base #11286020, 0.062 s / 324 KB, fails time. Java has ten exact-compiler rivals: the third reference gives limits 0.12535 s / 5280.80 KB, both passed by 0.125 s / 4384 KB. Python has five exact CPython rivals and a third-reference 0.52095 s limit, passed by 0.125 s / 516 KB. C++ time 1/29 passes. Go's one exact rival gives 0.046 s / 6053.60 KB; its base passes both, its 916 KB fast variant compares time only. Shared [criteria](../../RATING_CRITERIA.md) exclude memory only strictly below 1024 KB; exactly 1024 KB requires both. Exclude rivals below 0.015 s and floor only our time. Simple files and paired Accepted metrics remain.

### Accepted source update

The entries below use the shared [rating criteria](../../RATING_CRITERIA.md) and exact-source Accepted evidence. Earlier performance discussions describe historical runs and snapshots, not a separate current admission rule. Meaningful simple versions and earlier distinct implementations remain available.

`1400_graphs_optimized.rs`. Reflection v → n−1−v preserves both cyclic horizontal edges and valid vertical edges. Therefore only half the start cells need BFS. Reuse its distance/queue buffers and accumulate each distance when discovered; the first minimum remains a valid optimal start.

Accepted #11328701 (Rust 1.75 x64): **0.031 s / 264 KB**. Archived comparison: `1400_graphs.rs` (Rust 1.75 x64) — 0.062 s / 324 KB (#11286020).

## Language notes

Java reads with Scanner and rounds the exact binary64 mean through BigDecimal with HALF_EVEN, matching the intended two-place printf-style result. Optimized Rust still uses standard-input/output Strings; it reuses BFS distance/queue buffers and searches only mirrored-start representatives. Go's compact variant uses byte-sized vertices/distances under the 256-cell cap.

Case06 (N=100,M=46) is explicitly supplemental robustness coverage outside the printed M≤20 bound. It does not change the legal input promise; the other fixtures follow the printed constraints.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1400_graphs.cpp](1400_graphs.cpp) | G++ 13.2 x64 | graphs | O(N^2) | AC | 0.015 s | 216 KB | 11286012 |
| [1400_graphs.go](1400_graphs.go) | Go 1.14 x64 | graphs | O(N^2) | AC | 0.031 s | 2780 KB | 11286015 |
| [1400_graphs.java](1400_graphs.java) | Java 1.8 | graphs | O(N^2) | AC | 0.125 s | 4384 KB | 11286018 |
| [1400_graphs.py](1400_graphs.py) | Python 3.12 x64 | graphs | O(N^2) | AC | 0.125 s | 516 KB | 11286016 |
| [1400_graphs.rs](1400_graphs.rs) | Rust 1.75 x64 | graphs | O(N^2) | AC | 0.062 s | 324 KB | 11286020 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1400_graphs_optimized.go](1400_graphs_optimized.go) | Go 1.14 x64 | graphs | O(N²) | AC | 0.031 s | 916 KB | 11315773 |
| [1400_graphs_optimized.rs](1400_graphs_optimized.rs) | Rust 1.75 x64 | graphs | O(n²) time; O(n) space | AC | 0.031 s | 264 KB | 11328701 |
