# 1246. Which way a polygon is run around

[Timus 1246](https://acm.timus.ru/problem.aspx?space=1&num=1246) · difficulty 333 · geometry

Original problem by Evgeny Kobzev, from the Ural State University Personal Contest, March 1, 2003.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

Given the cyclic order of the vertices of a simple polygon of nonzero area, determine its orientation: clockwise (`cw`) or counterclockwise (`ccw`). There are `3 ≤ N ≤ 200000` vertices; coordinates are integers in `[-50000,50000]`. The polygon may be concave. The last vertex connects back to the first.

Time limit: 1 second. Memory limit: 64 MB.

## Input

Integer N, then N lines of integer coordinates x,y in the specified cyclic order.

## Output

`cw` or `ccw`.

## Checking

Repository tests compare the output tokens exactly; whitespace between tokens is insignificant.

## Examples

### Example 1

Input:

```
3
-3 -2
-1 4
5 -2
```

Output:

```
cw
```

## Solution

Compute the signed double area `Σ (x_i·y_{i+1} − x_{i+1}·y_i)`, including the closing edge. Positive means `ccw`, negative `cw`; a simple polygon of nonzero area cannot give zero. Each term has magnitude at most 5·10^9, and summing at most 200000 terms gives the safe bound 10^15, within signed 64-bit range. Time is O(N), or O(I+N) including I input bytes.

Simple C++ and Go already stream vertices and retain only first/previous point and a 64-bit accumulator, O(1) geometric state plus bounded I/O buffers. Simple Java stores two long[N] coordinate arrays, O(N); simple Python retains all input integers, two coordinate slices and rotated-list temporaries, O(I+N) storage. Simple Rust retains the input string, parsed integer vector and point vector, also O(I+N). Thus the bases do not share one storage cost. Coordinate/vertex bounds keep all arithmetic values bounded here.

Pitfalls:

- the polygon need not be convex, so the turn at one vertex says nothing;
  only the total area decides (tests 04 and 05);
- each term reaches 5·10⁹, beyond 32 bits, so use 64-bit or
  arbitrary-precision integers.

## Optimized solutions

Optimized C++ keeps the very same streaming shoelace state as simple C++: the concrete change is replacing formatted scanf calls with a 16384-byte fread parser, not eliminating a stored vertex array. Optimized Rust replaces its base whole-input/string/integer/point collections with locked byte input and the first/previous point. Both retain signed 64-bit products and accumulator and add the closing edge once; their geometric state and bounded I/O space are constant.

The exact-source cache and shared [rating criteria](../../RATING_CRITERIA.md) admit the Go and Java bases, but not the simple Python source. Go 4120 KB compares both metrics against the second of two exact-compiler peers; Java 3584 KB meets both ordinary rankings. Simple Python 0.218 s / 41236 KB fails required memory and stays as an unstarred teaching version; distinct PyPy streaming0.187 s / 10140 KB qualifies against the third of seven exact-compiler peers, with both metrics. Simple C++ misses time and is covered by its optimized source. Both Rust versions qualify through the same-language compiler fallback: base 10468 KB needs both metrics, fast 196 KB only time. Simple sources stay unstarred; remove the obsolete Java/Python base stars without calling failed Python numerically admitted.

`1246_geometry_optimized.py`. Keep the shoelace orientation test, but accumulate each edge as the next vertex arrives and finally close the last-to-first edge. Retain only the first and previous vertex and the exact signed double area; positive means ccw, otherwise cw as in the base. The 65536-byte tokenizer carries a split numeric token between blocks, replacing the complete input integer list, coordinate slices and rotated copies. With B input bytes and N vertices, time O(B+N); storage is bounded parser blocks plus constant arithmetic state under the coordinate and vertex limits. The standalone judge program explicitly flushes stdout before os._exit(0), skipping normal interpreter finalization. Its own Accepted measures the memory gain. The exit change alone does not improve asymptotic complexity, and its runtime benefit is not a portable guarantee. The simple version remains unchanged.

Compared with `1246_geometry.py`: time 0.218 s → 0.187 s; memory 41236 KB → 10 140 KB.

## Language notes

The 18 November 2026 figures for the new PyPy source, time 2/22 and memory 7/22, remain historical pooled ranks, not its present sparse-reference admission formula. Current criteria use top ten/top 15% when applicable, or the prescribed reference with 15%/one-tick time allowance for 1–10 exact-compiler rivals. Memory below 1024 KB is not compared. Other authors' entries below 0.015 s are excluded; our raw values remain paired and receive the comparison floor where applicable. There is no separate first-place-for-non-C++ or 30%-gain exception. The Python flush+os._exit source remains distinct and source-matched; no interpreter-exit speed guarantee is inferred.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1246_geometry.cpp](1246_geometry.cpp) | G++ 13.2 x64 | geometry | O(N) | AC | 0.265 s | 128 KB | 11283934 |
| [1246_geometry.go](1246_geometry.go) | Go 1.14 x64 | geometry | O(N) | AC | 0.062 s | 4120 KB | 11283936 |
| [1246_geometry.java](1246_geometry.java) | Java 1.8 | geometry | O(N) | AC | 0.156 s | 3584 KB | 11283939 |
| [1246_geometry.py](1246_geometry.py) | Python 3.12 x64 | geometry | O(N) | AC | 0.218 s | 41236 KB | 11283937 |
| [1246_geometry.rs](1246_geometry.rs) | Rust 1.75 x64 | geometry | O(N) | AC | 0.062 s | 10468 KB | 11283943 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1246_geometry_optimized.cpp](1246_geometry_optimized.cpp) | G++ 13.2 x64 | geometry | O(n) | AC | 0.015 s | 76 KB | 11310921 |
| [1246_geometry_optimized.rs](1246_geometry_optimized.rs) | Rust 1.75 x64 | geometry | O(n) | AC | 0.031 s | 196 KB | 11310553 |
| [1246_geometry_optimized.py](1246_geometry_optimized.py) | PyPy 3.10 x64 | geometry | O(B+N) | AC | 0.187 s | 10140 KB | 11325066 |
