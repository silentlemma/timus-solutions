# 1982. Minimum forest reaching supplied vertices

[Timus 1982](https://acm.timus.ru/problem.aspx?space=1&num=1982) · difficulty 128 · graphs, greedy

Original problem by Mikhail Rubinchik, from the Open Ural FU Championship 2013.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

A complete undirected graph has `n` vertices and a nonempty set of `k`
already supplied vertices. Choose edges of minimum total cost so that
every vertex can reach at least one supplied vertex. The supplied
vertices themselves may remain in different connected components.

All input values are integers, `1≤k≤n≤100`. The cost matrix is
symmetric, has zero diagonal, and has off-diagonal entries from 1 to
`10⁵`. Time limit: 0.5 seconds; memory limit: 64 MB.

## Input

Read `n k`, then `k` distinct supplied vertex numbers from 1 to `n`,
followed by the `n×n` cost matrix.

## Output

The minimum total cost, as one integer.

## Checking

Outputs are compared token by token.

## Examples

Input:

```
5 2
2 5
0 4 1 9 8
4 0 7 8 10
1 7 0 2 9
9 8 2 0 3
8 10 9 3 0
```

Output:

```
6
```

## Solution

Add an imaginary vertex joined to every supplied vertex by a zero-cost
edge. A minimum spanning tree in this augmented graph solves the
problem. Indeed, any feasible original network becomes connected after
adding these zero-cost edges, so an augmented spanning tree can cost no
more. Conversely, deleting the imaginary vertex from an augmented
spanning tree leaves components each containing a supplied vertex and
preserves all paid edge costs. The two optima are equal.

Implement dense Prim without explicitly storing the imaginary vertex.
Give every supplied vertex an initial key of zero and every other vertex
an infinite key. This is exactly the state after processing the
imaginary vertex. Repeatedly select the unused vertex with the smallest
key, add its key to the answer, and relax all unused vertices with the
selected matrix row.

The key of an unused vertex is the cheapest edge connecting it to the
processed part of the augmented tree. Prim's cut property makes each
selected edge safe. The initialization includes every supplied vertex,
so existing supply is accounted for everywhere. After all vertices are
processed, the accumulated cost is the augmented MST cost, hence the
required optimum.

Another useful view is a rooted forest. Positive-cost cycles can be
removed. If one tree contains several supplied vertices, remove an edge
separating two of them and keep both sides supplied. Thus an optimum can
have exactly `k` components and `n−k` paid edges. When `k=n`, its cost
is zero.

In the own example, edges 1–3, 3–4 and 4–5 cost 1, 2 and 3. They form a component supplied by vertex 5; the other supplied vertex, 2, stays isolated. The total is 6. Any feasible forest needs at least n−k=3 edges, and no three distinct edges can cost less than 1+2+3, so this is optimal.

There are `n` minimum-key scans and `n` row relaxations, each taking
`O(n)`, so time is `O(n²)`. Storing the input matrix takes `O(n²)`
memory; keys and flags take `O(n)` additional memory. The answer is at
most `(n−k)·10⁵≤9,900,000`.

Pitfalls:

- Initialize all supplied vertices with zero keys, regardless of their
  input order.
- An unsupplied vertex must not receive an initial zero key.
- New edges may connect unsupplied vertices to each other; those
  connections can reduce the total.
- The zero matrix diagonal is not a free connection to a different vertex.
- If all vertices are already supplied, no paid edge is needed.

## Optimized solutions

`1982_greedy_optimized.py` keeps the same dense Prim invariant and O(n²) time. The simple file selects from a generator of (key, vertex) tuples over all vertices and retains a used array; the optimized file uses min(remaining, key=best.__getitem__), removes the selected vertex and relaxes only remaining vertices. Removing from the list still costs O(n), so this changes constants rather than asymptotics. It also reads one line of tokens at a time instead of retaining all split input bytes and stores matrix rows as 32-bit unsigned array("I") values rather than Python integer lists. Costs at most 100000 fit those elements. Exact-source submissions 11326676 and 11292338 both recorded 0.078 s, with 536 KB and 1492 KB respectively: this pair supports lower measured memory, not a measured time improvement. The previous 520 KB mention had no identified paired time or source and is not used as comparison evidence. The teaching version remains.

Exact-source CPython 3.12 Accepted #11326676: 0.078 s / 536 KB. Comparison saved 2026-11-20 on the current language-family compiler cohort: time rank 3/134, memory rank 1/134. Below 1024 KB, strict admission uses time only.

- `1982_greedy_optimized.py`: 0.078 s / 536 KB; retained teaching base `1982_greedy.py` (Python 3.12 x64): 0.078 s / 1492 KB; time change +0.0%; memory change -64.1%.

The optimized C++ solution parses the numbers by hand from a 4 KB buffer
that it refills with `fread`, instead of `iostream`, and keeps the costs
in a fixed 100 × 100 matrix of `int` instead of a vector of `long long`
rows. Since `n≤100` and every cost is at most `10⁵`, the keys and the
answer, at most 9,900,000, fit in `int` too, and `10⁵ + 1` serves as
infinity: {1982_greedy_optimized.cpp}.

The optimized Rust solution parses the numbers from a 4 KB `BufReader`
that refills itself, instead of reading the whole input into a string,
and keeps the costs in one flat vector of `u32` instead of a vector of
`u64` rows. Since `n≤100` and every cost is at most `10⁵`, the keys and
the answer, at most 9,900,000, fit in `u32` too, and `10⁵ + 1` serves
as infinity: {1982_greedy_optimized.rs}.

### Measured gains

The following paired Accepted measurements describe time/memory tradeoffs, not a separate admission rule. Retained simple sources remain available. Negative reduction means an increased measured cost. Current admission follows the shared [rating criteria](../../RATING_CRITERIA.md); a 30% reduction is not an alternative to those criteria.

- `1982_greedy_optimized.cpp`: time reduction +0.00%; memory reduction
  +76.61%; base: `1982_greedy.cpp`.



- `1982_greedy_optimized.rs`: time reduction -106.67%; memory reduction
  +46.36%; base: `1982_greedy.rs`.

## Language notes

The retained Go base qualifies in the cached exact Go 1.14 comparison: five foreign submissions select the third, 9596857 (0.031 s, 1500 KB). The limits are 0.046 s and 1725 KB. Our 0.031 s / 1260 KB passes both; memory is compared because our use is at least 1024 KB. No duplicate optimized Go file is needed.

- [1982_greedy.go](1982_greedy.go).

All eight sources use dense Prim with integer costs and retain the matrix. In the five simple implementations, C++, Go and Java use signed 64-bit keys/totals, Rust uses u64, and Python uses exact integers. The optimized C++/Rust narrow types and optimized Python array rows are described above.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1982_greedy.cpp](1982_greedy.cpp) | G++ 13.2 x64 | greedy | O(n^2) | AC | 0.015 s | 496 KB | 11292336 |
| [1982_greedy.go](1982_greedy.go) | Go 1.14 x64 | greedy | O(n^2) | AC | 0.031 s | 1260 KB | 11292337 |
| [1982_greedy.java](1982_greedy.java) | Java 1.8 | greedy | O(n^2) | AC | 0.093 s | 552 KB | 11304431 |
| [1982_greedy.py](1982_greedy.py) | Python 3.12 x64 | greedy | O(n^2) | AC | 0.078 s | 1492 KB | 11292338 |
| [1982_greedy.rs](1982_greedy.rs) | Rust 1.75 x64 | greedy | O(n^2) | AC | 0.015 s | 440 KB | 11292340 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1982_greedy_optimized.cpp](1982_greedy_optimized.cpp) | G++ 13.2 x64 | greedy | O(n^2) | AC | 0.015 s | 116 KB | 11304427 |
| [1982_greedy_optimized.py](1982_greedy_optimized.py) | Python 3.12 x64 | greedy | O(n^2) | AC | 0.078 s | 536 KB | 11326676 |
| [1982_greedy_optimized.rs](1982_greedy_optimized.rs) | Rust 1.75 x64 | greedy | O(n^2) | AC | 0.031 s | 236 KB | 11304428 |
