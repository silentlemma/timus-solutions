# 1741. Minimum download size for updates with license restrictions

[Timus 1741](https://acm.timus.ru/problem.aspx?space=1&num=1741) · difficulty 289 · dp

Original problem by Alex Samsonov (prepared by Marina Mukhacheva), from the XIV Open USU Championship.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

Time limit: 1.0 second. Memory limit: 64 MB.

A licensed client of version 1 has to reach version n. Each update
takes version x to version y > x and has a size. A pirated update
makes the client pirated for good; a cracked update installs on any
client; a licensed update installs only on a client that is still
licensed. Find the least total size of updates, or report that version
n cannot be reached.

## Input

n and m (2 ≤ n ≤ 10⁴, 1 ≤ m ≤ 10⁴), then m updates `x y d s`
(1 ≤ x < y ≤ n, 1 ≤ d ≤ 10⁶), where s is `Pirated`, `Cracked` or
`Licensed`.

The first line contains n and m. Each of the next m lines gives one update. Fields on a line are separated by a single space. The size d is measured in megabytes.

## Output

If reachable, print Online on the first line and the minimum integer traffic on the second; otherwise print the single line Offline.

## Checking

Tokens are compared exactly, ignoring whitespace. Online must be followed by exactly one decimal integer; Offline has no numeric token. Case, integer spelling and token counts matter. No floating tolerance or alternate path witness is used.

## Examples

### Example 1

Input:

```
4 5
1 4 15 Licensed
1 2 2 Pirated
2 4 1 Licensed
2 3 3 Cracked
3 4 4 Pirated
```

Output:

```
Online
9
```

### Example 2

Input:

```
4 2
1 2 3 Pirated
2 4 1 Licensed
```

Output:

```
Offline
```

## Solution

Updates only raise the version, so the versions can be handled in
increasing order, each after everything that leads to it. The state is
the version together with whether the client is still licensed or
already pirated. From each reached state, a pirated update leads to the
pirated state of its target, a cracked one keeps the state, and a
licensed one is allowed only from the licensed state. The answer is
the smaller of the two values at version n. `O(n + m)`.

The simple implementations store n+1 adjacency containers, m updates and two costs per version, giving O(n+m) auxiliary space as well as time. C++/Go/Rust use typed edge records, Java has per-edge long[] objects and per-vertex containers, and Python stores tuples, decoded kind strings and per-vertex lists: equal asymptotic bounds do not mean equal memory overhead. Simple Rust and the whole-input Python variants also retain/read I physical input bytes, for O(I+n+m) peak storage. A legal path has at most n−1 updates and total size at most 9999·10⁶=9999000000, so costs need 64 bits while a single edge weight and all indices fit 32 bits. Python uses arbitrary-precision integers; its infinity sentinel does not convert finite costs to float.

In our first example, pirated 1→2, cracked 2→3 and pirated 3→4 cost 2+3+4=9, beating the direct licensed cost 15. The cheap licensed 2→4 cannot follow piracy. In the second, the only version path has that forbidden transition, so the answer is Offline.

Pitfalls:

- the total can reach about 10¹⁰, more than 32 bits hold;
- a cracked update keeps a licensed client licensed;
- it does not matter whether version n ends up licensed.

Stored and generated fixtures are checked independently by Dijkstra on the expanded graph of version/license states, including the 9999-edge maximum-size chain; this is local verification, separate from Accepted measurements.

## Optimized solutions

Process versions in increasing order and keep the minimum cost for each license state. A pirated update always leads to the pirated state. A cracked update preserves either state. A licensed update requires the licensed state. All transitions point forward, so each cost is final when processed.

C++, Go and Java use buffered byte readers and flat edge arrays to reduce parsing costs and allocations for individual vertices. Python compares byte tokens without decoding them and handles the three transitions directly. These changes add implementation detail and leave the asymptotic bounds unchanged.

Compared with the basic versions in the tables, the recorded runs show these differences. A single timing tick does not establish a repeatable speedup.

- **C++** — less time, less memory.
- **Java** — less time, less memory.
- **Go** — less time, less memory.
- **Python** — less time, less memory.

## Language notes

C++, Go and Java use flat edge arrays and 64-bit path costs. Python retains adjacency tuples, reads byte tokens and uses two separate cost lists. It also stores O(I) input bytes at peak. All transitions take O(n+m) time and the graph needs O(n+m) space. Rust keeps the basic implementation.

Optimized Python explicitly flushes the answer before calling `os._exit(0)`. This saves shutdown work but skips normal cleanup and exit handlers. The timing includes all changes together.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1741_dp.cpp](1741_dp.cpp) | G++ 13.2 x64 | dp | O(n + m) | AC | 0.031 s | 1068 KB | 11308918 |
| [1741_dp.go](1741_dp.go) | Go 1.14 x64 | dp | O(n + m) | AC | 0.046 s | 3284 KB | 11289495 |
| [1741_dp.java](1741_dp.java) | Java 1.8 | dp | O(n + m) | AC | 0.156 s | 5788 KB | 11308919 |
| [1741_dp.py](1741_dp.py) | Python 3.12 x64 | dp | O(n + m) | AC | 0.109 s | 6872 KB | 11308920 |
| [1741_dp.rs](1741_dp.rs) | Rust 1.75 x64 | dp | O(n + m) | AC | 0.015 s | 2164 KB | 11289501 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1741_dp_optimized.cpp](1741_dp_optimized.cpp) | G++ 13.2 x64 | dp | O(N+M) | AC | 0.015 s | 196 KB | 11309342 |
| [1741_dp_optimized.java](1741_dp_optimized.java) | Java 1.8 | dp | O(N+M) | AC | 0.093 s | 748 KB | 11309343 |
| [1741_dp_optimized.go](1741_dp_optimized.go) | Go 1.14 x64 | dp | O(n+m) | AC | 0.031 s | 1184 KB | 11325051 |
| [1741_dp_parsing_optimized.py](1741_dp_parsing_optimized.py) | Python 3.12 x64 | dp, parsing | O(n + m) | AC | 0.093 s | 5352 KB | 11328660 |
