# 1112. Keeping the most segments with no common inner point

[Timus 1112](https://acm.timus.ru/problem.aspx?space=1&num=1112) · difficulty 165 · greedy

Original problem from the Bulgarian National Olympiad in Informatics, Day 2.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

There are `N` segments on a line (`1 ≤ N ≤ 99`), segment `i` from `A_i`
to `B_i` with integers `−999 ≤ A_i < B_i ≤ 999`. Remove as few segments as
possible so that no two of the remaining ones share an inner point; ends
may touch. Print the remaining segments.

Time limit: 0.5 seconds. Memory limit: 64 MB.

## Input

`N`, then `N` lines `A_i B_i`.

## Output

The number `P` of segments kept, then `P` lines `A B` in increasing order
of the left ends. Any optimal answer is accepted.

## Checking

The count occupies its own first line; each selected interval occupies its own following line, with one space between its two coordinates.

Any optimal answer is accepted. The checker computes the largest possible
number of segments by a quadratic DP and verifies that the output keeps
that many, takes them from the input, lists them by left end and has no
two of them overlapping.

## Examples

Input:

```
6
-4 -1
-2 2
-1 1
1 4
4 7
-4 7
```

Output:

```
4
-4 -1
-1 1
1 4
4 7
```

## Solution

Sort by increasing right endpoint. Choose an interval if its left endpoint is at least the last chosen right endpoint. Replacing the first interval of any optimal schedule by the earliest-finishing one cannot exclude any later interval. Applying this exchange to the remaining suffix proves maximum cardinality. Because every interval has positive length and chosen interiors are disjoint, this order also strictly increases left endpoints. Touching endpoints are allowed; equal or nested intervals cannot both be selected.

In the own example, keep the four consecutive intervals from −4 to 7, skipping the crossing interval and the interval spanning the whole range. Sorting by earliest start or shortest length alone does not give the exchange guarantee.

Comparison sorting costs O(N log(N+1)) time. Readable programs store O(N) intervals and a separate chosen list. Java's readable object sort has this worst-case bound; the compact Java version instead uses insertion sort, O(N²) time and O(N) arrays. With I physical input bytes, complete running times additionally include O(I). Readable Python/Rust retain the input, so their space is O(I+N); C++/Go/Java use bounded input buffering and O(N) storage. Collected output costs O(N), since endpoint width is bounded.

## Optimized solutions

C++ uses a fixed array for at most 99 pairs and compacts selected pairs into its scanned prefix. Go packs each shifted endpoint in eleven bits, sorts the keys by right endpoint then left endpoint with in-place heapsort, and compacts the same array. Shifted coordinates lie in 0..1998 and each key fits uint32. A selected write never reaches an unvisited input slot. Manual decimal input uses a refillable 256-byte buffer; the complete answer needs at most 99 ten-byte interval lines and a three-byte count, fitting the 1024-byte output buffer. This replaces reflection-based sorting and general formatted I/O while preserving O(N log(N+1)) worst-case work and bounded maximum-size storage.

Java uses primitive endpoint arrays, a refillable reader and insertion sort. Its quadratic bound is intentional for N≤99, and its paired result improves both recorded costs. C++ and Go keep the displayed basic time and reduce recorded memory. Slower Python and Rust adapters of the same greedy method are archived privately with full comments and exact receipts; their readable versions already qualify. All five readable versions remain.

## Language notes

All five language families have source-matched qualifying coverage under the shared [rating criteria](../../RATING_CRITERIA.md). Memory is excluded only strictly below 1024 KB. Displayed time and memory always come from the same Accepted, not from separately selected runs. A qualifying basic implementation needs no duplicate optimized file. There is no pregenerated sequence.

`tests/checker.py` validates input multiplicity, output order, non-overlap and maximum cardinality using an independent quadratic longest-chain DP. `tests/test_subsets.py` additionally enumerates subsets on small valid families, checks stored answers and exercises rejection of malformed candidate output. Full task suites also cover maximum count, endpoint limits, nested/repeated intervals and touching chains under the listed compiler versions.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1112_greedy.cpp](1112_greedy.cpp) | G++ 13.2 x64 | greedy | O(N log N) | AC | 0.015 s | 192 KB | 11279212 |
| [1112_greedy.go](1112_greedy.go) | Go 1.14 x64 | greedy | O(N log N) | AC | 0.015 s | 1156 KB | 11279213 |
| [1112_greedy.java](1112_greedy.java) | Java 1.8 | greedy | O(N log N) | AC | 0.156 s | 3944 KB | 11279215 |
| [1112_greedy.py](1112_greedy.py) | Python 3.12 x64 | greedy | O(N log N) | AC | 0.078 s | 460 KB | 11279214 |
| [1112_greedy.rs](1112_greedy.rs) | Rust 1.75 x64 | greedy | O(N log N) | AC | 0.015 s | 232 KB | 11279216 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1112_greedy_optimized.cpp](1112_greedy_optimized.cpp) | G++ 13.2 x64 | greedy | O(N log N) | AC | 0.015 s | 112 KB | 11307228 |
| [1112_greedy_optimized.java](1112_greedy_optimized.java) | Java 1.8 | greedy | O(N²) | AC | 0.093 s | 416 KB | 11307227 |
| [1112_greedy_optimized.go](1112_greedy_optimized.go) | Go 1.14 x64 | greedy | O(N log N) | AC | 0.015 s | 300 KB | 11341158 |

