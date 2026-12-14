# 1272. Connect tunnel components using as few bridges as possible

[Timus 1272](https://acm.timus.ru/problem.aspx?space=1&num=1272) · difficulty 144 · dsu

Original problem by Magaz Asanov (prepared by Igor Goldberg), from the Ural State University Championship, October 25, 2003.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

A town has 1 ≤ N ≤ 10000 islands, 0 ≤ K ≤ 12000 tunnels and 0 ≤ M ≤ 12000 bridges. All available links together connect the islands. Build a connected subway using the minimum total number of crossings; among such networks, minimize bridges. Output that bridge count.

Time limit: 1 second. Memory limit: 64 MB.

## Input

N, K and M, then K tunnels and M bridges, each as two island numbers
from 1 to N.

## Output

The least number of bridges.

## Checking

Repository tests compare the output tokens exactly; whitespace between tokens is insignificant.

## Examples

### Example 1

Input:

```
7 4 4
1 2
2 3
4 5
6 7
1 3
2 4
5 6
6 7
```

Output:

```
2
```

## Solution

A connected N-vertex network needs at least N−1 crossings, attained by a spanning tree. Union the endpoints of every tunnel to find C tunnel components. For the actual tree keep only the successful tunnel unions: they form a forest with N−C edges. Any connection of the C components needs at least C−1 bridges. The connected full network guarantees a bridge spanning tree after contraction, so those bridges exist. This constructs N−1 crossings with the minimum C−1 bridges. Repeated tunnels, self-loops and bridges internal to a tunnel component do not change the argument.

Basic native implementations link roots without rank and use path halving. Their amortized DSU bound is O((N+K)log(N+1)), not inverse Ackermann; one find can be linear ([Tarjan–van Leeuwen, Lemmas 7–8](https://doi.org/10.1145/62.2160)). Include O(Iᶜ) for bytes actually consumed and bounded reader prefetch. Basic C++/Go/Java stop after tunnels, while basic Python/Rust read the whole input. They keep N+1 parent entries plus bounded buffers or retained O(I) text/tokens. No bridge list is needed. With N=1 or one tunnel component the answer is zero.

## Optimized solutions

C++ parses from a 4096-byte buffer and reserves 10001 global parent cells rather than a vector; Go parses bytes through bufio.Reader and stores parents as uint16, sufficient for IDs≤10000. Both retain unranked path halving and consume bridge records without storing them. Their time is O((N+K)log(N+1)+Iᶜ), with O(W+B) fixed C++ storage for W=10000, or O(N+B) Go storage.

Python combines union by size with path splitting: save the old parent, rewire toward the grandparent and advance to the old parent, rather than halving's new parent. Negative roots hold sizes. It parses needed tokens in 1024-byte chunks and stops at one component; N=1 or K=0 returns without a DSU. Work is amortized O(N+K·α(N)+Iᶜ), space O(N+B). The readable DSU versions remain.

The paired table receipts show tied time and lower memory in C++ and Go, and lower time and memory in Python. The Java input adapter gave equal time with higher memory than its basic; streaming Rust was slower than its qualifying basic. Those redundant candidates are preserved privately with their comments.

## Language notes

The cached numerical audit qualifies retained C++/Go alternatives and basic Java/Rust. Python uses its compact weighted DSU for coverage; its readable basic remains without a fast-ranking requirement. Current tables contain exact-source Accepted pairs, with no pending-receipt claim. Apply the shared [rating criteria](../../RATING_CRITERIA.md), using time alone strictly below 1024 KB.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1272_dsu.cpp](1272_dsu.cpp) | G++ 13.2 x64 | dsu | O((N+K)log(N+1)+Iᶜ) amortized | AC | 0.015 s | 216 KB | 11331137 |
| [1272_dsu.go](1272_dsu.go) | Go 1.14 x64 | dsu | O((N+K)log(N+1)+Iᶜ) amortized | AC | 0.031 s | 1396 KB | 11331005 |
| [1272_dsu.java](1272_dsu.java) | Java 1.8 | dsu | O((N+K)log(N+1)+Iᶜ) amortized | AC | 0.109 s | 472 KB | 11331044 |
| [1272_dsu.py](1272_dsu.py) | Python 3.12 x64 | dsu | O((N+K)log(N+1)+Iᶜ) amortized | AC | 0.125 s | 3220 KB | 11331064 |
| [1272_dsu.rs](1272_dsu.rs) | Rust 1.75 x64 | dsu | O((N+K)log(N+1)+Iᶜ) amortized | AC | 0.015 s | 724 KB | 11331101 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1272_dsu_optimized.cpp](1272_dsu_optimized.cpp) | G++ 13.2 x64 | dsu | O((N+K)log(N+1)+Iᶜ) amortized | AC | 0.015 s | 128 KB | 11331138 |
| [1272_dsu_optimized.go](1272_dsu_optimized.go) | Go 1.14 x64 | dsu | O((N+K)log(N+1)+Iᶜ) amortized | AC | 0.031 s | 924 KB | 11331006 |
| [1272_dsu_optimized.py](1272_dsu_optimized.py) | Python 3.12 x64 | dsu | O(N+K·α(N)+Iᶜ) amortized | AC | 0.078 s | 828 KB | 11341130 |
