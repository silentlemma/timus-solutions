# 1213. Gathering loads at one vertex

[Timus 1213](https://acm.timus.ru/problem.aspx?space=1&num=1213) · difficulty 170 · graphs

Original problem by Evgeny Krokhalev, from the USU Open Collegiate Programming Contest, October 2002, Junior Session.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

Every vertex of a connected undirected graph with at most 30 vertices initially holds a load. One move transfers the entire contents of a vertex to a neighbour, combining loads there. Find the minimum number of moves to collect everything at the designated vertex.

Time limit: 1 second. Memory limit: 64 MB.

## Input

The first line names the target. Each following edge is a line of two names separated by `-`. A line containing only `#` ends the input. Names contain up to 20 Latin letters and digits and are case-sensitive.

## Output

Print the minimum number of moves.

## Checking

Repository tests compare the output tokens exactly; whitespace between tokens is insignificant.

## Examples

### Example 1

Input:

```
Dock
Dock-A1
A1-a1
a1-B2
Dock-B2
#
```

Output:

```
3
```

## Solution

Count distinct names, including the target. Each of the U−1 other vertices must send its initial load at least once. A move has just one sender. Conversely, root a spanning tree at the target and process children before parents. Each non-root vertex sends everything to its parent once, so U−1 moves suffice. No tree needs to be built. With no edges the target alone gives zero.

Let P count edges, A ≤ 20 bound name length, I count input bytes, H be the maximum line length and B the reader buffer size. The C++ ordered set takes O(I + P A log(U+1)) time. The other basic versions use hash sets or maps in expected O(I + P A) time. All store O(U A) name data. Go and Java stream tokens with reader buffers, while Python and Rust also retain O(I) input data.

## Optimized solutions

C++ and Rust scan up to 30 names per lookup, taking O(I + P U A) time. C++ uses a fixed 30 × 21 table and a 42-byte token buffer including the terminator. Rust reads one line at a time. Java keeps hashing but replaces Scanner and split with buffered tokens and a dash lookup. Rust and Java use O(U A + H + B) space. C++ ties its basic time with less memory, while Java and Rust improve both measured values.

## Language notes

Go and Python already meet the targets with their basic implementations. Keep names as strings so case and leading zeros remain significant.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1213_graphs.cpp](1213_graphs.cpp) | G++ 13.2 x64 | graphs | O(I + P A log(U+1)) time; O(U A) space | AC | 0.015 s | 392 KB | 11283651 |
| [1213_graphs.go](1213_graphs.go) | Go 1.14 x64 | graphs | O(I + P A) expected time; O(U A + B) space | AC | 0.015 s | 1064 KB | 11283652 |
| [1213_graphs.java](1213_graphs.java) | Java 1.8 | graphs | O(I + P A) expected time; O(U A + B) space | AC | 0.109 s | 1876 KB | 11283654 |
| [1213_graphs.py](1213_graphs.py) | Python 3.12 x64 | graphs | O(I + P A) expected time; O(I + U A) space | AC | 0.078 s | 384 KB | 11283653 |
| [1213_graphs.rs](1213_graphs.rs) | Rust 1.75 x64 | graphs | O(I + P A) expected time; O(I + U A) space | AC | 0.062 s | 416 KB | 11283655 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1213_graphs_optimized.cpp](1213_graphs_optimized.cpp) | G++ 13.2 x64 | graphs | O(I + P U A) time; fixed name table | AC | 0.015 s | 100 KB | 11307251 |
| [1213_graphs_optimized.java](1213_graphs_optimized.java) | Java 1.8 | graphs | O(I + P A) expected time; O(U A + H + B) space | AC | 0.078 s | 524 KB | 11307254 |
| [1213_graphs_optimized.rs](1213_graphs_optimized.rs) | Rust 1.75 x64 | graphs | O(I + P U A) time; O(U A + H + B) space | AC | 0.031 s | 204 KB | 11307256 |
