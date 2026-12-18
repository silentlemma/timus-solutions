# 1987. Shortest containing interval in a laminar family

[Timus 1987](https://acm.timus.ru/problem.aspx?space=1&num=1987) · difficulty 168 · greedy

Original problem by Mikhail Rubinchik, idea by Nikita Pervukhin, from the Open Ural FU Championship 2013.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

Given `n` distinct closed intervals, every pair is either disjoint or
one contains the other. For each of `m` query points, find the shortest
interval containing it. Output its original 1-based input index, or −1
if none exists.

The bounds are `1≤n,m≤10⁵`, `1≤aᵢ<bᵢ≤10⁹`, and `1≤cⱼ≤10⁹`. Intervals are
sorted by nondecreasing left endpoint; ties are ordered by decreasing
length. Queries are sorted nondecreasingly. Time limit: 1 second; memory
limit: 64 MB.

## Input

All counts, endpoints and query coordinates are integers. Read n on the first line, then n lines aᵢ bᵢ, then m on a line and m lines cⱼ. The bounds and supplied ordering are as stated above; original input numbering determines output indices.

## Output

For each query, one line containing the index of the shortest covering
interval, or −1.

## Checking

Outputs are compared token by token.

## Examples

Input:

```
6
3 22
3 8
5 8
11 19
13 16
25 29
18
1
3
4
5
8
8
9
11
13
16
17
19
20
22
23
25
29
30
```

Output:

```
-1
2
2
3
3
3
1
4
5
5
4
4
1
1
-1
6
6
-1
```

## Solution

Sweep through the query points from left to right and advance a pointer
through the already sorted intervals. Keep a stack of interval indices.
Its entries form a chain from outer intervals to inner ones.

For query `c`, process every not-yet-seen interval whose left endpoint
`a` satisfies `a≤c`. Before pushing it, pop stack entries with right
endpoint strictly less than `a`: they are disjoint from this interval
and have ended. If an entry remains, it contains the new interval.
Indeed, they intersect at `a`; the laminar condition excludes a partial
overlap, and input ordering excludes a new outer interval arriving after
its inner one. When left endpoints are equal, the outer interval is
explicitly listed first. Thus pushing preserves the containment chain.

After all starts at most `c` have been processed, pop intervals with
right endpoint strictly less than `c`. Every remaining entry contains
`c`, since its left endpoint has already been reached and its right
endpoint has not passed. The top is the innermost member and therefore
the shortest. If the stack is empty, return −1.

No discarded interval can answer a later query: it ended before an
already reached coordinate, and queries never move left. An interval not
yet processed starts after `c` and cannot contain it. Every previously
processed covering interval remains in the chain, so the top is optimal
among all intervals, not only among an arbitrary subset. Distinct nested
intervals have strictly different lengths, making the shortest covering
choice unique.

In the own example, points 3 and 4 select interval 2. Point 5 and both queries at 8 select interval 3, including its shared right endpoint. Point 9 and points 20, 22 fall back to interval 1. Points 11, 17, 19 select interval 4, while 13 and 16 select interval 5. Points 25 and 29 select the separate interval 6. Points 1, 23 and 30 are uncovered. These give the eighteen output lines.

Each interval is pushed at most once and popped at most once across both
cleanup loops. The interval pointer only advances, so total time is
`O(n+m)`, despite the nested loops. The stack needs `O(n)` auxiliary
memory. Readable programs may retain input or answers; the complete per-language
storage bounds, including the parent-link alternatives, are given below. No sorting, recursion, heap or binary
search is required.

Pitfalls:

- Both expiration checks use strict `<`, because right endpoints still
  belong to the interval.
- Process every interval starting at the query coordinate before answering it.
- Equal left endpoints must retain the supplied outer-before-inner order.
- Preserve original 1-based interval indices; do not renumber the stack depth.
- Pop ended children before falling back to an enclosing ancestor.
- The laminar and sorted-input guarantees are essential to the linear algorithm.

## Optimized solutions

The memory-oriented Python alternative is intentionally in the basic table: its paired time is slower than readable Python. It changes the sweep representation, reusing each activated left endpoint as its parent index and storing endpoints in signed four-byte arrays. Only the unactivated suffix still needs original left endpoints. Parent links always point to earlier indices or −1, so they cannot cycle; monotone queries ensure expired nodes never return. A refillable 4 KB reader and batches of at most 1024 answers avoid storage proportional to the complete input or query count. This is a useful alternative algorithm representation rather than a claimed speed improvement.

Optimized Rust implements the same parent-link representation with two i32 vectors, a refillable standard Rust reader and a BufWriter. Its supplied Accepted pair records lower time and lower memory than readable Rust; a single timer tick does not establish a general speed guarantee. The whole-input Go I/O adapter fails the memory target and adds no different algorithm to the qualifying readable Go sweep; it is retained privately with its full source, comments and exact receipt. Every original readable solution remains public.

## Language notes

All five families have source-matched qualifying coverage under the shared [rating criteria](../../RATING_CRITERIA.md). Memory is ignored only strictly below 1024 KB. Coordinates up to 10⁹, indices up to 10⁵ and sentinel −1 fit signed 32-bit cells. There is no pregeneration.

The sweep takes O(n+m) operations and complete running time O(I+n+m), where I is physical input size. Readable C++/Go/Java store intervals, queries, an explicit stack and answers, O(n+m) space. Readable Python streams query values from tokenized input but retains the full input tokens and answers, O(I+n+m) space; readable Rust also retains its input and output text. The parent-link Python/Rust implementations need O(n) endpoint storage plus bounded input/output buffers, without a separate stack or query list.

`tests/test_scan.py` independently scans all intervals for each small query and selects minimum length. It validates each small stored answer against the scan, and compares valid generated laminar families with readable Python, including duplicate queries and shared endpoints. Full task suites also execute all maximum-size modes on the actual compiler versions.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1987_greedy.cpp](1987_greedy.cpp) | G++ 13.2 x64 | greedy | O(n+m) | AC | 0.031 s | 1288 KB | 11292362 |
| [1987_greedy.go](1987_greedy.go) | Go 1.14 x64 | greedy | O(n+m) | AC | 0.171 s | 6776 KB | 11307320 |
| [1987_greedy.java](1987_greedy.java) | Java 1.8 | greedy | O(n+m) | AC | 0.140 s | 5492 KB | 11307231 |
| [1987_greedy.py](1987_greedy.py) | Python 3.12 x64 | greedy | O(n+m) | AC | 0.187 s | 24900 KB | 11292364 |
| [1987_greedy.rs](1987_greedy.rs) | Rust 1.75 x64 | greedy | O(n+m) | AC | 0.031 s | 5328 KB | 11292367 |
| [1987_greedy_implementation.py](1987_greedy_implementation.py) | Python 3.12 x64 | greedy, implementation | O(n+m) | AC | 0.250 s | 1996 KB | 11307366 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1987_greedy_optimized.rs](1987_greedy_optimized.rs) | Rust 1.75 x64 | greedy | O(n+m) | AC | 0.015 s | 976 KB | 11307324 |

