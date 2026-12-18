# 1500. Pass Licenses

[Timus 1500](https://acm.timus.ru/problem.aspx?space=1&num=1500) · difficulty 641 · bitmask

Original problem by Magaz Asanov, Alexander Mironenko, Anton Botov and Evgeny Krokhalev, from the Yekaterinburg quarterfinal of the 31st ACM ICPC, 2006.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

A city has N crossings (2 ≤ N ≤ 30) joined by M road segments, each of
one of K categories (1 ≤ K ≤ 20); two crossings may be joined by roads
of several categories. A permit for a category allows driving on all
its roads. Find the fewest permits that allow a way from crossing 0 to
crossing 1, and list their categories.

Time limit: 2.5 seconds. Memory limit: 64 MB.

## Input

The first line contains integers K, N and M. Each of the next M lines gives integers u, v and c for an undirected road: 0 <= u,v < N and 0 <= c < K. For a given unordered pair and category there is at most one road; different categories may join the same pair. The full set of categories is guaranteed to connect crossing 0 to crossing 1, so a feasible permit set always exists.

## Output

The number of permits, then the categories. Any smallest set is
accepted.

## Checking

The custom checker requires the reference minimum count and exactly that many distinct category integers in 0..K-1. It then traverses the undirected roads whose categories were selected and requires crossing 1 to be reachable from 0. Any minimum feasible category set is accepted, regardless of reference ordering; extra, duplicate or out-of-range categories are rejected.

## Examples

### Example 1

Input:

```
4 5 6
0 2 0
0 2 1
2 1 3
0 3 2
3 4 2
4 1 2
```

Output:

```
1
2
```

## Solution

Enumerate category sets by increasing cardinality and test whether their permitted roads connect 0 to 1. The first feasible set is minimum because all smaller cardinalities were exhausted.

The test for one set must be fast. For every crossing u and category c
keep the bit mask of crossings joined to u by a road of category c. The
neighbours of u under a whole set are the union of these masks; it is
precomputed for every subset of the low ten categories and of the high
ten, so two lookups give it. A search from crossing 0 then grows the
mask of reached crossings and stops as soon as crossing 1 is in it.
`O(I + N(K+T) + 2^K(N+K))`.

Include enumeration and storage, not just connectivity checks. Let I be input bytes, a=min(K,10), b=K-a and T=2^a+2^b. The simple tables take O(NT+NK) words and O(NT+NK) preprocessing after input. The C++/Go/Java/Rust simple files scan all 2^K masks for each requested cardinality, costing O(K·2^K) word operations; simple Python builds masks from combinations, also up to O(K·2^K) total scalar work. Each actual connectivity test visits at most N vertices. Thus a safe total is O(I+N(K+T)+2^K(N+K)), with O(N(K+T)+K) algorithm state; whole-input readers add O(I) storage, and simple Python also retains O(M) parsed road integers/references. Vertex/category masks fit one machine word under N<=30,K<=20.

The optimized Rust, Java and Python files, like optimized Go, use four five-bit groups (128 table entries per vertex) and first test which categories are mandatory. If Q categories remain optional, enumeration needs at most 2^Q connectivity tests, with a conservative O(K·2^Q) combination/recursion overhead, plus O(KN) mandatory tests. Java uses a flat int table and byte input; Rust uses fixed 30-row uint32 tables and bit-oriented recursive choice; Python uses nested group lists, line input and itertools combinations of optional bit values. The C++ optimized file uses the same small group tables but no mandatory-category reduction; its fixed-popcount successor visits masks directly. Small tables reduce space, not exponential worst-case search; their algorithm state is O(128N+K), with C++/Go/Rust reserving the supported 30-row capacity. Input storage is counted separately.

Pitfalls:

- the shortest route is not always the cheapest: a long route on one
  category beats a short one on two (test 04);
- a pair of crossings can have roads of several categories, and any of
  them is enough (tests 01, 03);
- when the answer needs all 20 categories almost every set is tried, so
  the test per set must be a few table lookups (gen2).

## Language notes

- Python runs under PyPy: the chain that needs all 20 categories takes
  about 1.25 s with CPython and about 0.14 s with PyPy.

## Optimized solutions

The optimized C++ version splits the road categories into four groups of five. A table gives the neighbors of each crossing for any subset within a group. Four lookups give the combined neighbors. Category masks are enumerated by increasing population count, stopping at the first one that connects home and work. The metrics come from submission 11317075.

Go precomputes neighbors for four groups of categories and identifies categories whose removal disconnects the endpoints. It then enumerates only combinations of optional categories.

Rust submission 11318111 took 0.031 s and used 472 KB. The simple version took 0.171 s and used 664 KB.

A category is mandatory if removing it from the full set disconnects the endpoints. With those categories fixed, enumeration by the number of optional categories still finds the minimum.

Java submission 11318116 took 0.109 s and used 428 KB. The simple version took 0.312 s and used 6096 KB.

PyPy submission 11318122 took 0.25 s and used 3572 KB. The simple version took 0.75 s and used 4452 KB.

**Timus submissions for the optimized versions**

`1500_bitmask_optimized.go` (Go 1.14 x64) №11317225.

**Timus submissions for the simple versions**

G++ 13.2 x64 №11322153 · Go 1.14 x64 №11322156 · Java 1.8 №11322157 · Rust 1.75 x64 №11322158 · PyPy 3.10 x64 №11322159.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|---|
| [1500_bitmask.cpp](1500_bitmask.cpp) | G++ 13.2 x64 | bitmask | O(I + N(K+T) + 2^K(N+K)) | AC | 0.125 s | 560 KB | 11322153 |
| [1500_bitmask.go](1500_bitmask.go) | Go 1.14 x64 | bitmask | O(I + N(K+T) + 2^K(N+K)) | AC | 0.187 s | 1616 KB | 11322156 |
| [1500_bitmask.java](1500_bitmask.java) | Java 1.8 | bitmask | O(I + N(K+T) + 2^K(N+K)) | AC | 0.312 s | 6096 KB | 11322157 |
| [1500_bitmask.py](1500_bitmask.py) | PyPy 3.10 x64 | bitmask | O(I + N(K+T) + 2^K(N+K)) | AC | 0.75 s | 4452 KB | 11322159 |
| [1500_bitmask.rs](1500_bitmask.rs) | Rust 1.75 x64 | bitmask | O(I + N(K+T) + 2^K(N+K)) | AC | 0.171 s | 664 KB | 11322158 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|---|
| [1500_bitmask_optimized.cpp](1500_bitmask_optimized.cpp) | G++ 13.2 x64 | bitmask | O(I + KN + 128N + 2^Q(N+K)); Q=K for C++ | AC | 0.062 s | 128 KB | 11317075 |
| [1500_bitmask_optimized.go](1500_bitmask_optimized.go) | Go 1.14 x64 | bitmask | O(I + KN + 128N + 2^Q(N+K)); Q=K for C++ | AC | 0.031 s | 1388 KB | 11317225 |
| [1500_bitmask_optimized.rs](1500_bitmask_optimized.rs) | Rust 1.75 x64 | bitmask | O(I + KN + 128N + 2^Q(N+K)); Q=K for C++ | AC | 0.031 s | 472 KB | 11318111 |
| [1500_bitmask_optimized.java](1500_bitmask_optimized.java) | Java 1.8 | bitmask | O(I + KN + 128N + 2^Q(N+K)); Q=K for C++ | AC | 0.109 s | 428 KB | 11318116 |
| [1500_bitmask_optimized.py](1500_bitmask_optimized.py) | PyPy 3.10 x64 | bitmask | O(I + KN + 128N + 2^Q(N+K)); Q=K for C++ | AC | 0.25 s | 3572 KB | 11318122 |
