# 1210. The cheapest climb through levels of planets

[Timus 1210](https://acm.timus.ru/problem.aspx?space=1&num=1210) · difficulty 169 · dp

Original problem by Leonid Volkov, from the USU Open Collegiate Programming Contest, October 2002, Junior Session.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

A directed graph has integer-numbered layers 0 through N, with 1≤N≤29 and between 1 and 30 vertices per layer. Layer 0 contains only the starting vertex. Each edge goes from layer i−1 to layer i and has an integer weight in −32768..32767. Find the minimum total weight of a path from the start to any vertex in layer N. At least one such path exists; negative totals are allowed. Time limit: 1 second. Memory limit: 64 MB.

## Input

`N`, then `N` blocks separated by lines holding `*`. Block `i` starts
with the number `K_i` of planets on level `i`, numbered from 1 to `K_i`;
then, for each of them in that order, a line of pairs "planet of level
`i − 1`, cost" ended by `0`.

## Output

The least total cost.

## Checking

`tests/tests.json` uses `tokens`: the single integer result is compared ignoring whitespace and line breaks; additional or missing tokens fail. The own example includes an unreachable branch with tempting negative edges. Other fixtures cover signed cost bounds, zero ties, dead ends, unsorted links and the maximum number of levels.


## Examples

### Example 1

Input:

```
3
3
1 8 0
1 3 0
0
*
2
1 -4 2 7 0
3 -100 0
*
2
1 2 2 -30000 0
1 -9 0
```

Output:

```
-5
```

## Solution

Let d[v] be the minimum cost of a path from the start to vertex v in the current layer. Initially the only cost is zero. For each vertex of the next layer, take the minimum d[u]+w over its listed incoming edges with reachable u; an empty set stays unreachable. Every path to that vertex must end in exactly one such edge, and every reachable predecessor path can be extended along it. Induction over layers proves both reachability and optimality. No cycle can occur because every edge advances one layer, so negative weights are safe. The answer is the minimum reachable cost in the final layer.

Let P count vertices outside layer 0, L count links and W≤30 be maximum width. Complete time is O(I+N+P+L) for I physical input bytes: even a vertex with no incoming edge must be initialized and its terminating zero consumed. Only previous/current cost arrays are needed, O(W) DP space, without retaining the graph. Every route has N≤29 edges, so its absolute cost is at most 29·32768=950272. The compact sentinel 1000000 is larger than every finite cost. Integer versions explicitly skip unreachable predecessors before adding; Python uses mathematical infinity. A tempting negative edge from an unreachable vertex must not create a route.

The own example has a reachable final cost −5 and an unreachable branch carrying very negative edges; that branch remains unreachable. The literal `*` separator lines contain no graph edge and are skipped by the readers.

## Optimized solutions

All retained optimizations use the same rolling minimum-cost DP. C++ and Java parse signed integers from refillable 4096-byte buffers, skipping nonnumeric separators including `*`. They avoid general token conversion and Java's final stream reduction. Rust also uses standard input through a refillable reader instead of retaining a full input String. Python carries an unfinished token between 4096-byte chunks and discards literal `*` tokens. Every reader preserves numbers crossing a buffer boundary.

The displayed paired C++/Java/Python time is lower than its readable base; Rust has equal time and lower memory. These are measurements of actual receipts rather than a universal speed guarantee. All readable versions, including the qualifying Go implementation, remain. No separate optimized Go copy is needed.

## Language notes

All five families have source-matched qualifying coverage under the shared [rating criteria](../../RATING_CRITERIA.md). Memory is excluded only strictly below 1024 KB. Raw table measurements remain unchanged even when ranking comparisons floor historical sub-tick times. No pregenerated sequence is used.

Readable Python retains split input tokens and readable Rust its input String, adding O(I) storage to O(W). Readable Java retains the current line and tokenizer, O(H+B+W) for maximum line length H and library buffer B. Readable C++/Go use bounded input buffers plus current tokens and cost arrays. Optimized C++/Java/Rust add a fixed 4096-byte buffer; chunked Python adds O(B+T) for chunk size B and longest unfinished token T. Legal numeric tokens have bounded length. Python integers and the chosen integer types safely cover all finite path costs.

`tests/test_paths.py` independently enumerates complete paths on 300 small valid maps, including unreachable vertices, and checks readable Python. A general edge-relaxation oracle validates every stored reference answer, independently of the rolling layer implementation. Full compiler suites include negative/positive weight limits, dead branches, zero ties, unsorted incoming links, widest layers and all 29 transitions.


## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1210_dp.cpp](1210_dp.cpp) | G++ 13.2 x64 | dp | O(I+N+P+L) time; see storage analysis | AC | 0.031 s | 384 KB | 11283629 |
| [1210_dp.go](1210_dp.go) | Go 1.14 x64 | dp | O(I+N+P+L) time; see storage analysis | AC | 0.031 s | 1220 KB | 11283633 |
| [1210_dp.java](1210_dp.java) | Java 1.8 | dp | O(I+N+P+L) time; see storage analysis | AC | 0.140 s | 5668 KB | 11283635 |
| [1210_dp.py](1210_dp.py) | Python 3.12 x64 | dp | O(I+N+P+L) time; see storage analysis | AC | 0.125 s | 3276 KB | 11283634 |
| [1210_dp.rs](1210_dp.rs) | Rust 1.75 x64 | dp | O(I+N+P+L) time; see storage analysis | AC | 0.046 s | 732 KB | 11283636 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1210_dp_optimized.cpp](1210_dp_optimized.cpp) | G++ 13.2 x64 | dp | O(I+N+P+L) time; see storage analysis | AC | 0.001 s | 132 KB | 11307238 |
| [1210_dp_optimized.java](1210_dp_optimized.java) | Java 1.8 | dp | O(I+N+P+L) time; see storage analysis | AC | 0.109 s | 412 KB | 11307239 |
| [1210_dp_optimized.py](1210_dp_optimized.py) | Python 3.12 x64 | dp | O(I+N+P+L) time; see storage analysis | AC | 0.093 s | 552 KB | 11307241 |
| [1210_dp_optimized.rs](1210_dp_optimized.rs) | Rust 1.75 x64 | dp | O(I+N+P+L) time; see storage analysis | AC | 0.046 s | 184 KB | 11307240 |
