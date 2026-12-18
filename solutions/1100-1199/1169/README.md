# 1169. A connected network with exactly K critical pairs of computers

[Timus 1169](https://acm.timus.ru/problem.aspx?space=1&num=1169) · difficulty 725 · constructive

Original problem by Mugurel Ionut Andreica, from the Romanian Open Contest, December 2001.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

**Current source verification.** The current solution tables below now use source-verified Accepted receipts for the revised files. Earlier review notes mentioning pending submissions or historical table pairs describe the checkpoint before resubmission; those pending-Accepted statements are superseded by this verification. Time and memory in each current row come from its single listed submission. Separate simple versions are retained for clarity and are not optimization targets.

## Task

Connect `1 ≤ N ≤ 100` computers by two-way connections into one network.
A pair of computers is critical if removing some single connection cuts
them apart. Build a network with exactly `K` critical pairs, or report
that none exists.

Time limit: 1 second. Memory limit: 64 MB.

## Input

Integers N and K, 1<=N<=100 and 0<=K<=N(N-1)/2. Computers
are labelled 1 through N; any two distinct labels may be joined
by at most one undirected connection.

## Output

Any valid list of connections, one endpoint pair per line with
labels in 1..N, no loops or duplicates, or -1 if impossible. There
is no edge-count header. N=1,K=0 permits an empty list.

## Checking

Any network is accepted if its connections are distinct, join distinct
computers, connect all of them and give exactly `K` critical pairs; the
checker finds the bridges and counts the pairs itself. `-1` must match
the stored answer.

## Examples

### Example 1

Input:

```
6 9
```

Output:

```
1 2
2 3
3 1
3 4
4 5
5 6
6 4
```

## Acceptance update

Refreshed files: [1169_constructive.py](1169_constructive.py), [1169_constructive.rs](1169_constructive.rs), [1169_dp.java](1169_dp.java). Their new exact-source Accepted results are listed in the solution tables. Earlier comparison measurements and rankings for these files refer to preceding source snapshots and are retained as historical evidence. The cached audit confirms qualifying coverage in every available language. Teaching versions are retained for clarity; a source that also serves as the fast version must meet the performance criterion.

## Solution

Removing the bridges of a connected network splits it into
2-edge-connected parts, and two computers form a non-critical pair
exactly when they are in the same part. A part has either one computer or
at least three (two computers need two connections between them), and any
such sizes can be realised: make each part of size `s ≥ 3` a cycle and
join the parts in a chain by single connections, which are the bridges.
So the question is whether `N` splits into sizes from `{1, 3, 4, …}` with
`Σ s·(s − 1)/2 = N·(N − 1)/2 − K`.

That is a small knapsack: `reach[m][t]` says whether `m` computers can be
split with `t` non-critical pairs. Adding a part of size `s` moves
`reach[m − s][t]` to `reach[m][t + s(s − 1)/2]`. Walking back from
`reach[N][target]` recovers the sizes. `O(N²·N²)` bit steps at worst,
about 20 million, or far fewer with bitsets.

Let B=N(N-1)/2 and T=B-K. Native boolean teaching tables retain
(N+1)(B+1) cells, O(NB)=O(N³) space and O(N²B)=O(N⁴) scalar
updates. Python stores N+1 integers of at most B+1 bits: O(NB)
bits plus object/index storage. C++ reserves 4951 bits per row
regardless of actual B. A bitset shift/OR is not one bit step:
it scans up to ceil((B+1)/w) machine words, giving
O(N² ceil((B+1)/w)) word work for appropriately sized rows
(the C++ rows use 4951 in place of B+1). One-dimensional Go/Java/
Rust DP uses O(N(T+1)) time, O(T+1) cells, plus O(N) reconstruction
and output edges. Full-input readers also retain I input bytes.

For both memoized Python searches, a failed state is
(remaining vertices, remaining pairs, maximum cycle size). There
are O(N²(T+1)) possible states, each trying at most N cycle sizes.
With expected O(1) set access and unit-cost arithmetic on these
bounded counts, time is O(N³(T+1))<=O(N⁵) and cached-state space
O(N²(T+1))<=O(N⁴) records. Recursion, chosen sizes and constructed
edges add O(N); full input adds I bytes. The bound is not a
constant-bit-cost claim for arbitrary-precision isqrt as N grows.
Here N<=100 means 1+8T<=39601, so inverse-triangular inputs are
small; no runtime lookup table is built.

Pitfalls:

- a part of two computers does not exist, so for example one triangle
  plus a tree is possible but one non-critical pair is not;
- `N = 1` needs no connections, and the only possible `K` is 0;
- a tree makes every pair critical, a single cycle makes none.

All verdicts were compared with a separately written solution for every
`K` with `N ≤ 12` and for 300 random pairs up to `N = 100`, and every
printed network passed the checker.

## Language notes

- C++ keeps each `reach[m]` as a bitset and Python as a big integer, so a
  part is added with one shift; Go, Java and Rust use plain boolean
  tables.

## Optimized solutions

Go uses a one-dimensional unbounded knapsack. For each number of non-critical pairs it minimizes the number of vertices in cycles. Remaining vertices become singletons, and stored cycle sizes reconstruct a solution. Submission 11317280 took 0.031 s and used 1104 KB, versus 0.062 s and 1680 KB for the base.

Rust uses a one-dimensional unbounded knapsack. For each number of non-critical pairs it minimizes the number of vertices in cycles. Remaining vertices become singletons, and stored cycle sizes reconstruct a solution. Submission 11317285 took 0.015 s and used 200 KB, versus 0.031 s and 616 KB for the base.

Java uses a one-dimensional unbounded knapsack. For each number of non-critical pairs it minimizes the number of vertices in cycles. Remaining vertices become singletons, and stored cycle sizes reconstruct a solution. Submission 11317286 took 0.109 s and used 492 KB, versus 0.343 s and 2136 KB for the base.

Python searches cycle sizes in descending order and memoizes failed states by remaining vertices, remaining pairs and largest cycle size. Submission 11317371 took 0.093 s and used 692 KB, compared with 0.109 s and 592 KB for the simple version. In the saved ranking, this submission placed second for time and first for memory.

**Timus submissions for the simple versions**

G++ 13.2 x64 №11321735 · Go 1.14 x64 №11322174 · Java 1.8 №11322176 · Python 3.12 x64 №11328267 · Rust 1.75 x64 №11322180.

### Accepted source update

The entries below use the shared [rating criteria](../../RATING_CRITERIA.md) and exact-source Accepted evidence. Earlier performance discussions describe historical runs and snapshots, not a separate current admission rule. Meaningful simple versions and earlier distinct implementations remain available.

`1169_backtracking_parsing_optimized.py` and its supplied
predecessor both compute triangular costs and inverse isqrt bounds
on demand; neither builds a length-N setup list. The newer source
inlines the pair formula and adds the capacity test for a maximum
cycle size u: with remaining=r, full=r//u, tail=r%u, no partition
can exceed full*u(u-1)/2+tail(tail-1)/2 noncritical pairs. Convexity
puts as many vertices as possible into size-u blocks; allowing a
two-vertex tail only loosens this upper bound. It also rejects u<3.
Failed-state memoization and graph reconstruction remain. The
standalone program flushes both output streams before os._exit(0),
skipping interpreter teardown after writing the complete answer.

Accepted #11329235 (Python 3.12 x64): **0.078 s / 988 KB**. Archived comparison: `1169_backtracking.py` (Python 3.12 x64) — 0.093 s / 692 KB (#11317371).

The current newer Python revision corrects the inverse-bound
comments and names the unchanged discriminant factor 8.
Accepted #11329235 (0.078 s / 988 KB) and the table describe the
preceding bytes; this comment/constant-only revision awaits fresh
exact-source Accepted. All teaching versions and the mathematical
search are preserved.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|---|
| [1169_constructive.cpp](1169_constructive.cpp) | G++ 13.2 x64 | constructive | O(N⁴) bit steps | AC | 0.015 s | 236 KB | 11321735 |
| [1169_constructive.go](1169_constructive.go) | Go 1.14 x64 | constructive | O(N⁴) bit steps | AC | 0.062 s | 1680 KB | 11322174 |
| [1169_constructive.java](1169_constructive.java) | Java 1.8 | constructive | O(N⁴) bit steps | AC | 0.343 s | 2136 KB | 11322176 |
| [1169_constructive.py](1169_constructive.py) | Python 3.12 x64 | constructive | O(N⁴) bit steps | AC | 0.078 s | 608 KB | 11330222 |
| [1169_constructive.rs](1169_constructive.rs) | Rust 1.75 x64 | constructive | O(N⁴) bit steps | AC | 0.046 s | 632 KB | 11330223 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|---|
| [1169_dp.go](1169_dp.go) | Go 1.14 x64 | dp | O(N(T+1)) | AC | 0.031 s | 1104 KB | 11317280 |
| [1169_dp.rs](1169_dp.rs) | Rust 1.75 x64 | dp | O(N(T+1)) | AC | 0.015 s | 200 KB | 11317285 |
| [1169_dp.java](1169_dp.java) | Java 1.8 | dp | O(N(T+1)) | AC | 0.109 s | 512 KB | 11330224 |
| [1169_backtracking.py](1169_backtracking.py) | Python 3.12 x64 | backtracking | expected O(N³(T+1)) word work | AC | 0.093 s | 692 KB | 11317371 |
| [1169_backtracking_parsing_optimized.py](1169_backtracking_parsing_optimized.py) | Python 3.12 x64 | backtracking, parsing | expected O(N³(T+1)) word work | AC | 0.078 s | 976 KB | 11331093 |
