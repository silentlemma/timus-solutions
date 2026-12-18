# 1450. Maximum profit along a directed acyclic route

[Timus 1450](https://acm.timus.ru/problem.aspx?space=1&num=1450) · difficulty 149 · dp

Original problem by Dmitry Kovalioff, Ilya Grebnov and Nikita Rybak, from Timus Top Coders: Second Challenge.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

A gas network has N stations (2 ≤ N ≤ 500) and M one-way pipelines
(0 ≤ M ≤ 124750), each from A to B with profit C (1 ≤ C ≤ 10000); a pair
of stations has at most one pipeline, and the network has no cycles: if
gas can flow from X to Y, it cannot flow back. Find the most profitable
route from station S to station F, the profit of a route being the sum
over its pipelines, or print "No solution" if F cannot be reached.

Time limit: 0.5 seconds. Memory limit: 64 MB.

## Input

N and M on the first line, then M lines A, B, C with 1 ≤ A, B ≤ N,
then S and F on the last line, where 1 ≤ S, F ≤ N and S ≠ F. All input fields are integers.

## Output

The largest profit, or "No solution".

## Checking

Repository tests compare complete output exactly after removing trailing whitespace only. Output the decimal maximum profit, or exactly No solution when no S-to-F route exists. Leading whitespace, extra tokens or changed capitalization fail.

## Examples

### Example 1

Input:

```
5 6
1 2 4
1 3 8
2 4 9
3 4 2
4 5 6
1 5 12
1 5
```

Output:

```
19
```

The best route in the example is 1, 2, 4, 5.

## Solution

Without cycles the longest path is a simple dynamic programme. Order the
stations topologically with Kahn's method: start from the stations with
no incoming pipelines and release a station once all pipelines into it
have been taken. In that order every station is final before any of its
pipelines is used, so best[w] = max(best[v] + C) over the pipelines
v → w, with best[S] = 0 and stations unreachable from S left empty. The
answer is best[F]. `O(N + M)`.

Pitfalls:

- an unreachable F, including when the pipelines lead from F to S
  (tests 02, 03, 06);
- the longest route may take more pipelines than the direct one (test
  07);
- stations unreachable from S must not pass on a profit, even though
  they still have to be ordered.

## Optimized solutions

Sparse PyPy optimized implementation. The additional sparse-graph DP follows only actual outgoing edges through forward-star arrays: head per vertex, and packed target/profit/next-edge arrays. Target and positive profit fit unsigned 16-bit cells; signed next-edge indices use -1 for the end of a list. Kahn indegrees still include unreachable vertices, while only reachable best values propagate profit. Time O(N+M), storage O(N+M), instead of scanning an N² matrix. The same longest-path recurrence is retained; dp_graphs identifies the sparse traversal. Keep both the readable DP and the 16-bit matrix version Python matrix basic alternative. Its exact CPython run is 0.25 s / 1108 KB; this new PyPy run is 0.156 s / 4572 KB. The matrix remains a useful lower-memory alternative, and interpreter differences are explicit.

Exact-source PyPy 3.10 Accepted : 0.156 s / 4572 KB. Comparison saved 2026-11-20 on the current language-family compiler cohort: time rank 1/92, memory rank 1/92. At least 1024 KB: both strict metrics are required and pass.

- Sparse PyPy optimized implementation: 0.156 s / 4572 KB; retained teaching base Python basic implementation (Python 3.12 x64): 0.406 s / 35968 KB; time change -61.6%; memory change -87.3%.

The optimized C++ solution parses the numbers by hand from a 4 KB buffer
instead of `scanf` and keeps the network as a matrix of 16-bit
`uint16_t` profits, about 490 KB for `N = 500`, instead of a `vector` of
`vector`s of pairs. Profits are at least 1 and a pair of stations has at
most one pipeline, so a zero cell means no pipeline; a station taken
from the queue scans its whole row, `O(N²)` in total. The best profits
are `int` instead of `long long`: a route has at most 499 pipelines, so
its profit is at most 4 990 000: C++ optimized implementation.

The optimized Go solution parses the numbers byte by byte from a
`bufio.Reader` instead of `fmt.Fscan` and keeps the network as a matrix
of `uint16` profits, about 490 KB for `N = 500`, instead of slices of
structs with two `int` fields. Profits are at least 1 and a pair of
stations has at most one pipeline, so a zero cell means no pipeline; a
station taken from the queue scans its whole row, `O(N²)` in total:
Go optimized implementation.

The basic Java matrix alternative parses the numbers by hand from a 4 KB
buffer instead of `StreamTokenizer` and keeps the network as a matrix of
`short` profits, which hold values up to 10 000, instead of three `int`
arrays of pipelines and the arrays that group them by station. Profits
are at least 1 and a pair of stations has at most one pipeline, so a
zero cell means no pipeline; a station taken from the queue scans its
whole row, `O(N²)` in total. The best profits are `int` instead of
`long`: a route has at most 499 pipelines, so its profit is at most
4 990 000: Java matrix basic alternative.

The basic Python matrix alternative relies on the line layout of the input and
reads it line by line instead of splitting the whole input into a list.
It keeps the network as one `array("H")` row of unsigned 16-bit profits
per station instead of lists of tuples; profits are at least 1 and a
pair of stations has at most one pipeline, so a zero cell means no
pipeline, and a station taken from the queue scans its whole row with
`enumerate`: Python matrix basic alternative.

The optimized Rust solution parses the numbers by hand from a 4 KB
buffer instead of reading the whole input into a `String` and keeps the
network as a matrix of `u16` profits, about 490 KB for `N = 500`,
instead of vectors of `(usize, i64)` pairs. Profits are at least 1 and a
pair of stations has at most one pipeline, so a zero cell means no
pipeline; a station taken from the queue scans its whole row, `O(N²)` in
total. The best profits are plain `i32` with -1 for unreachable instead
of `Option<i64>`: a route has at most 499 pipelines, so its profit is at
most 4 990 000: Rust optimized implementation.

### Measured gains

The selected pairs in the tables describe observed complete-program costs. The implementation details above explain the actual storage and algorithm differences; useful basic versions remain.

- C++ optimized implementation: time reduction +91.98%; memory reduction
  +62.59%; base: C++ basic implementation.

- Go optimized implementation: time reduction +84.73%; memory reduction
  +75.87%; base: Go basic implementation.

- Java matrix basic alternative: time reduction -11.43%; memory reduction
  +62.93%; base: Java basic implementation.

- Python matrix basic alternative: time reduction +38.42%; memory reduction
  +96.92%; base: Python basic implementation.

- Rust optimized implementation: time reduction +67.39%; memory reduction
  +87.71%; base: Rust basic implementation.

## Language notes

Java and CPython matrices are distinct basic alternatives to adjacency lists. They use 16-bit cells and O(N²+M) time. Matrix Java uses less memory but more time than basic Java adjacency arrays; the CPython matrix is lower-memory but misses its own fast time target. Basic alternatives require correctness. Sparse PyPy forward-star is the sole optimized Python row and supplies qualifying family coverage; its different interpreter prevents attributing the entire measured gain to the algorithm. All readable adjacency-list basics remain.



Basic adjacency lists use O(N+M) graph storage, including vertex indegrees, best values and the topological queue. Whole-input readers additionally retain O(I) input bytes. In particular, readable Python stores ordinary adjacency lists of tuples. Dense matrices use O(N²+N) auxiliary storage plus bounded I/O buffers and take O(I+M+N²) total time. The optimized sparse PyPy forward-star stores packed target, profit and next-edge arrays in O(N+M) space and processes actual edges in O(I+N+M) time.

The mathematical DAG recurrence is shared, while graph storage differs: readable adjacency lists, 16-bit matrices with full row scans, or packed sparse forward-star arrays. A maximum path profit is 4 990 000, within signed 32-bit range. Python measurements distinguish CPython matrix from PyPy sparse traversal; do not combine their time and memory. Historical percentage comparisons above are observations; current qualification uses the shared [criteria](../../RATING_CRITERIA.md), including the strict sub-1024-KB time-only exception.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1450_dp.cpp](1450_dp.cpp) | G++ 13.2 x64 | dp | O(N + M) | AC | 0.187 s | 1668 KB | 11286341 |
| [1450_dp.go](1450_dp.go) | Go 1.14 x64 | dp | O(N + M) | AC | 0.203 s | 6332 KB | 11286345 |
| [1450_dp.java](1450_dp.java) | Java 1.8 | dp | O(N + M) | AC | 0.140 s | 2460 KB | 11286355 |
| [1450_dp.py](1450_dp.py) | Python 3.12 x64 | dp | O(N + M) | AC | 0.406 s | 35968 KB | 11286349 |
| [1450_dp.rs](1450_dp.rs) | Rust 1.75 x64 | dp | O(N + M) | AC | 0.046 s | 5760 KB | 11286358 |
| [1450_dp_matrix.java](1450_dp_matrix.java) | Java 1.8 | dp, matrix | O(N² + M) | AC | 0.156 s | 912 KB | 11304542 |
| [1450_dp_matrix.py](1450_dp_matrix.py) | Python 3.12 x64 | dp, matrix | O(N² + M) | AC | 0.250 s | 1108 KB | 11304544 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1450_dp_optimized.cpp](1450_dp_optimized.cpp) | G++ 13.2 x64 | dp | O(N² + M) | AC | 0.015 s | 624 KB | 11304540 |
| [1450_dp_optimized.go](1450_dp_optimized.go) | Go 1.14 x64 | dp | O(N² + M) | AC | 0.031 s | 1528 KB | 11304541 |
| [1450_dp_graphs_optimized.py](1450_dp_graphs_optimized.py) | PyPy 3.10 x64 | dp, graphs | O(N+M) time and space | AC | 0.156 s | 4572 KB | 11326698 |
| [1450_dp_optimized.rs](1450_dp_optimized.rs) | Rust 1.75 x64 | dp | O(N² + M) | AC | 0.015 s | 708 KB | 11304543 |

