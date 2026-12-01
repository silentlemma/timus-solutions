# 1934. Black Spot

[Timus 1934](https://acm.timus.ru/problem.aspx?space=1&num=1934) · difficulty 360 · shortest_paths, probability

Original problem from Open Ural FU Championship 2012 | by Denis Dublennykh (prepared by Egor Shchelkonogov).

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

Find a route from s to t in a simple undirected graph. An edge with
integer percentage p has independent failure probability p/100.
First minimize the number of visited vertices, counting both endpoints.
Among those routes, minimize the probability of at least one failure.
A shortest route whose risk differs from the optimum by at most 10⁻⁶
is also permitted. Limits: 1 second, 64 MB.

## Input

First n,m, with 2≤n≤100000 and 1≤m≤100000. Next come distinct endpoints
s,t in 1..n. The following m records contain a,b,p, where 1≤a,b≤n,
a≠b and 0≤p≤99. There is at most one edge per unordered pair.
The requested output describes an existing s–t route.

## Output

First print k and the route's failure probability as a fraction in 0..1,
with absolute error at most 10⁻⁶. Then print the k vertex identifiers
in route order. The path must minimize k; its true risk may exceed the
best risk for that length by at most 10⁻⁶. Any qualifying path is valid.

## Checking

A checker verifies that the route exists and has the least number of
vertices. Its true failure probability must be within 10⁻⁶ of the optimum,
and the printed probability must be within 10⁻⁶ of that route's true risk.
Any such route is accepted.

## Examples

```
4 4
1 3
1 2 50
2 3 50
1 4 10
4 3 10
```

```
3 0.19
1 4 3
```

## Solution

For an edge, let q=1−p/100. Survival along a path is the product of q;
failure risk is one minus that product. Since q>0, define the additive
edge cost c=−log(q). Minimizing total c maximizes survival.

Run ordinary FIFO BFS from s. Store distance, minimum log cost among
paths of that distance, and the corresponding predecessor. On an edge
u→v, discover v at distance[u]+1 if necessary. Relax its cost only when
distance[v]=distance[u]+1. Thus backward and same-layer edges cannot
introduce longer routes. Every preceding-layer vertex is processed
before a vertex is removed from the queue. By induction on layers,
all shortest predecessors have already offered their candidates, so
the stored cost is optimal when that vertex is removed. It is safe to
stop when t is removed, but not when t is first discovered.

Follow predecessor pointers back from t and reverse the result.
If C is the selected total log cost, compute risk as −expm1(−C).
The log1p and expm1 functions retain accuracy near zero. Logs remain
finite even when multiplying many survival factors would underflow.
Double precision and twelve printed decimal places comfortably meet
the 10⁻⁶ probability tolerance. The edge cost table has only 100 entries.

O(n+m) time and O(n+m) space, including adjacency, BFS state, path and
input/output buffers. No priority queue or recursive traversal is needed.

Read s,t before the edges. Minimize vertex count before probability:
a longer zero-risk route cannot beat a shorter risky route. Summing
percentages is wrong; multiply survival, or add negative logarithms.
Do not stop at the first encounter with t, and do not compare paths
byte for byte. Zero-risk edges and output risk rounded to 1 are legal.
Test 06 illustrates the permitted route-risk tolerance. Apply the two
tolerances separately: the printed value describes the selected route,
so it can differ from the optimum by more than 10⁻⁶.

## Optimized solutions

The Go and Rust versions keep the same breadth-first search and store all directed edges in a single array. Each 32-bit word packs a destination and a seven-bit risk percentage. A second 32-bit word points to the next edge from the same vertex. The search queue is reused to reconstruct the route. Time and space remain O(n + m). Go went from 0.187 s and 15636 KB to 0.046 s and 5368 KB. Rust used 4676 KB instead of 14136 KB, with runtime rising from 0.046 s to 0.062 s.

The accepted base implementations [1934_shortest_paths.cpp](1934_shortest_paths.cpp), [1934_shortest_paths.java](1934_shortest_paths.java), [1934_shortest_paths.py](1934_shortest_paths.py) also cover the fast set without duplicate source files. Under the [rating criteria](../../RATING_CRITERIA.md), the saved comparison snapshot puts C++ at shared ranks 5/44 for time and 1/44 for memory, and Java at 1/30 for both: both meet the ordinary top-ten rule. Python instead uses the exact-compiler small-cohort rule: among six rival Python 3.12 x64 submissions, the third reference is #11105188 (0.531 s, 31096 KB). Its limits are 0.61065 s and 35760.40 KB, so our paired result of 0.406 s and 33792 KB passes both. Python does not use the memory exemption.

## Language notes

These notes describe the simple implementations.

Adjacency packs a neighbor and its percentage as 100·neighbor+p using
zero-based identifiers; the largest value is 9,999,999, safe in 32 bits.
C++, Go and Rust use vectors/slices of packed edges. Java uses primitive
head/next/edge arrays and a buffered integer reader. Python releases the
input token iterator before BFS and uses typed arrays for distances,
parents and costs. All versions reconstruct iteratively and buffer output.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1934_shortest_paths.cpp](1934_shortest_paths.cpp) | G++ 13.2 x64 | shortest_paths | O(n+m) | AC | 0.093 s | 7288 KB | 11291762 |
| [1934_shortest_paths.go](1934_shortest_paths.go) | Go 1.14 x64 | shortest_paths | O(n+m) | AC | 0.187 s | 15636 KB | 11291768 |
| [1934_shortest_paths.java](1934_shortest_paths.java) | Java 1.8 | shortest_paths | O(n+m) | AC | 0.125 s | 9132 KB | 11328324 |
| [1934_shortest_paths.py](1934_shortest_paths.py) | Python 3.12 x64 | shortest_paths | O(n+m) | AC | 0.406 s | 33792 KB | 11291770 |
| [1934_shortest_paths.rs](1934_shortest_paths.rs) | Rust 1.75 x64 | shortest_paths | O(n+m) | AC | 0.046 s | 14136 KB | 11291781 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1934_shortest_paths_optimized.go](1934_shortest_paths_optimized.go) | Go 1.14 x64 | shortest_paths | O(n+m) | AC | 0.046 s | 5368 KB | 11310370 |
| [1934_shortest_paths_optimized.rs](1934_shortest_paths_optimized.rs) \* | Rust 1.75 x64 | shortest_paths | O(n+m) | AC | 0.062 s | 4676 KB | 11310369 |

\* Accepted; the numeric Rust target is unknown because there are no rival Rust submissions, including older compilers. The existing source-bound qualitative approval covers the simple Rust file, which closes the language position; it neither supplies a numeric rank nor approves the optimized file. The optimized Rust star records the missing numeric comparison, not a measured failure.
