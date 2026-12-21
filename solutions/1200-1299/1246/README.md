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

- a turn at an arbitrary vertex can give the wrong orientation for a concave polygon (tests 04 and 05). Using the signed area avoids having to find a strictly convex vertex.
- each term reaches 5·10⁹, beyond 32 bits, so use 64-bit or
  arbitrary-precision integers.

## Optimized solutions

Optimized C++ keeps the very same streaming shoelace state as simple C++: the concrete change is replacing formatted scanf calls with a 16384-byte fread parser, not eliminating a stored vertex array. Optimized Rust replaces its base whole-input/string/integer/point collections with locked byte input and the first/previous point. Both retain signed 64-bit products and accumulator and add the closing edge once; their geometric state and bounded I/O space are constant.

Compared with the basic versions in the tables, the recorded runs show these differences. A single timing tick does not establish a repeatable speedup.

- **C++** — less time, less memory.
- **Rust** — less time, less memory.
- **Python 3.12 x64 → PyPy 3.10 x64** — less time, less memory.

## Language notes

Python processes successive edges using exact integer arithmetic, keeping the first and previous vertices for the closing edge. Its 65536-byte tokenizer preserves tokens split between blocks. It flushes output explicitly before skipping interpreter shutdown.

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
| [1246_geometry_optimized.py](1246_geometry_optimized.py) | PyPy 3.10 x64 | geometry | O(I+N) | AC | 0.187 s | 10140 KB | 11325066 |
