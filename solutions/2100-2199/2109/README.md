# 2109. Common ancestor of a range of consecutive vertices

[Timus 2109](https://acm.timus.ru/problem.aspx?space=1&num=2109) · difficulty 533 · trees, dp

Original problem by Vladimir Leskov, from the Ural FU Junior Championship 2016.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

A tree has n vertices rooted at vertex 1. A route [L, R] walks from L to
L + 1, then to L + 2 and so on up to R, always along tree paths. For each
of q routes print the visited vertex closest to the root. The limits are
4 seconds and 300 MB.

## Input

The first line contains integer n,1 ≤ n ≤ 200000. Vertices are numbered 1..n; the root is 1. The next n-1 lines contain road endpoints u,v with 1 ≤ u,v ≤ n and u≠v; roads form an undirected tree, so every pair has exactly one path. Then integer q,0 ≤ q ≤ 1000000, and q route lines L,R with 1 ≤ L ≤ R ≤ n. Output answers in the ORIGINAL query order. For q=0 there are no answer lines.

## Output

The answer for each route, one per line.

## Checking

Local judging is exact: run_tests.same compares COMPLETE actual and expected texts after rstrip(). Only whole-output trailing whitespace is ignored. Leading whitespace, internal spaces, wrong answer order, missing lines or extra answers remain significant. Print q integer vertex IDs, one per line; when q=0 output is empty (trailing whitespace alone is ignored). No floating tolerance.

## Examples

### Example 1

Input:

```
9
1 8
8 2
2 6
6 4
2 5
1 3
3 9
9 7
3
4 6
2 3
6 7
```

Output:

```
2
1
1
```

### Example 2

Input:

```
10
1 2
2 3
2 4
1 5
5 6
6 7
5 8
8 9
8 10
3
3 6
6 9
7 10
```

Output:

```
1
5
5
```

## Solution

The walk covers exactly the minimal subtree that joins L, L + 1, …, R,
and the vertex of that subtree closest to the root is the lowest common
ancestor of the whole range. That ancestor is the shallowest of the
pairwise ancestors LCA(i, i + 1) for L ≤ i < R: every one of them lies
inside its subtree, and the path between two vertices on different
child branches has to pass through it.

So compute c(i) = LCA(i, i + 1) for all i once, offline, with Tarjan's
method: during a depth-first search a finished vertex is merged into its
parent, and when vertex v is entered the representative of an already
visited neighbour i ± 1 is their common ancestor. Among ancestors of one
vertex the shallowest has the smallest preorder number, so store the
preorder of c(i) and answer every route with a range-minimum query on a
sparse table, in O(1) each. L = R is answered by L itself.

The search is iterative, since the tree can be a path of 2 · 10⁵
vertices. The total time is O(n log n + q).

In the own first example,4→5→6 stays in the subtree of 2, while 2→3 and 6→7 pass through root 1: answers 2,1,1. In the own second,3..6 crosses the root. Routes 6..9 and 7..10 join the two branches below 5, so both answer 5 even though 5 is outside those label intervals.

Let H=1+floor(log 2(n)), I input bytes and Z output bytes. The sparse-table implementations take O(I+Z+n*H+q) time and O(n*H) graph/DFS/RMQ storage; singleton n=1 and q=0 are included. C++/Java base and optimized Go/Python stream queries and bounded output, so total auxiliary space stays O(n*H), independent of q. Simple Go and Rust read the whole input first: O(I+n*H) space. Simple Python retains split input tokens through its lazy map plus q output references and the joined answer text: O(I+n*H+q+Z) space. Canonical bounded tokens give O(n*H+q) for these retained-input/output versions. The distinct C++ segment-tree teaching source takes O(I+Z+(n+q)*H) time and O(n*H) space. Early q=0 skips DFS/RMQ in base C++/Python and both optimized ports; simple Go/Java/Rust still preprocess, without changing the upper bound. No implementation recursively traverses the tree.

The teaching C++ version finds depths and parents by breadth-first search. It builds a table of ancestors at distances 1, 2, 4, and so on. To find LCA(i, i + 1), first lift the deeper vertex to the same depth. If they meet, that vertex is the LCA. Otherwise lift both with the largest jumps that keep them distinct, then take their parent. Put each adjacent pair’s LCA in a segment tree ordered by depth. The query [L, R] takes the minimum over pairs starting at L through R − 1. If L = R, the answer is L. The time is O((n + q) log(n + 1)) and space is O(n log(n + 1)).

## Optimized solutions

Go and CPython retain the original iterative adjacent-city Tarjan/DSU preprocessing and sparse-table minimum of preorder positions. A visited subtree points to its nearest active ancestor on exit, so querying an already seen numeric neighbor obtains their LCA. Let a be the lowest common ancestor of the cities in [L, R]. For L < R, some adjacent pair has LCA a. If a is in the range, use a pair containing it. Otherwise the sequence of cities must cross from one child subtree of a to another. Every adjacent-pair LCA lies in the subtree of a, so a has the smallest preorder number and is the answer. The new ports store graph heads/edges, parent/representative/preorder, order and RMQ values in 32-bit arrays. A signed 32-bit event stack handles entry and exit. Preorder zero means unseen, and stored positions are converted back to zero-based for RMQ. Temporary graph/DFS arrays become unnecessary before RMQ allocation. Query tokens and answers use bounded buffers. For L = R, return L directly. With q = 0, skip DFS and RMQ construction. Go computes the table level with bits.Len. Python splits 65,536-byte chunks, carries an unfinished token forward, and flushes every 8192 answers. Its sparse table uses typed unsigned arrays. Edge indices reach at most 399,998, and event magnitudes at most 200,000. Time is O(n log n + q) and space is O(n log n). C++, Java and Rust reuse their admitted bases.

The accepted Python 3.12 x64 run takes 2.984 s versus 2.875 s for the base and uses 19 348 KB versus 222288 KB.

Shared [rating criteria](../../RATING_CRITERIA.md): ordinary top 10 OR top 15%, ties share a rank and the percent cutoff rounds up. With 1–10 EXACT-compiler rivals, reference 1/2/3 plus 15% and at least one timer tick REPLACES ranks. Our memory<1024 KB waives memory; otherwise both metrics must pass. Every row here is≥1024 KB, so BOTH apply. Exclude our author and foreign times below 0.015 s BEFORE cohort selection; floor only our own faster times. No separate first-place goal,30%-improvement rule or ID/date cutoff. Preserve all meaningful teaching sources and paired measurements, including slower distinct versions.

Current coverage: C++ sparse base time 8/50 and memory 2/50 passes BOTH top 10; its segment-tree teaching variant time 16/50 and memory 3/50 fails time and remains for clarity. Java has 8 EXACT 1.8 rivals: THIRD#7213549 at 2.230 s/112172 KB gives caps 2.5645 s/128997.80 KB; our 0.437 s/17600 KB passes BOTH via this override, not ordinary ranks. Rust has 1 EXACT 1.75 rival:#11117463 at 1.593 s/73292 KB gives caps 1.83195 s/84285.80 KB; our 0.359 s/77192 KB passes BOTH, so its stale simple-row star is removed. Go and Python have ZERO foreign rivals even after all-version fallback: numerical rankings are UNKNOWN. Individual source-bound algorithm reviews cover optimized Go and SIMPLE Python respectively, against the unchanged Accepted C++ sparse base. Existing optimized Go/Python markers remain as unknown-ranking annotations, not measured failures; the other Python variant does not inherit the simple source approval. No duplicate optimized files are needed for qualifying bases.

## Language notes

C++ base uses bounded 65536-byte input/output buffers. Java streams through BufferedInputStream plus an explicit 65536-byte input buffer, then BufferedOutputStream. Simple Go/Rust retain complete input; Python base also caches each preorder answer string, accumulates output references and finally joins them. Optimized Go uses uint 32 graph/table values, int 32 events,65536-byte input/output and bits.Len. Optimized Python uses array("I") and array("i"),65536-byte chunks with an unfinished-token carry and 8192-answer batches; canonical tokens have at most 7 digits and each answer at most 6 digits+newline. Array widths are checked on the pinned runtime. Temporary graph/DFS structures leave the optimized prepare functions before RMQ building, a logical lifetime statement rather than a promise about Go GC timing. At n=200000 the shrinking sparse rows contain 3337857 entries,13351428 bytes at 4 bytes each. Edge indices≤399998, event magnitudes≤200000 and stored RMQ positions≤199999 (1-based seen markers≤200000) fit the chosen 32-bit types; output≤7000000 bytes. EOF after the final number and partial input/output chunks are supported for valid streams.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [2109_trees_dp.cpp](2109_trees_dp.cpp) | G++ 13.2 x64 | trees, dp | O(I+Z+n*H+q) time; O(n*H) space | AC | 0.406 s | 26432 KB | 11294864 |
| [2109_trees_dp.go](2109_trees_dp.go) | Go 1.14 x64 | trees, dp | O(I+Z+n*H+q) time; O(I+n*H) space | AC | 0.296 s | 98064 KB | 11294866 |
| [2109_trees_dp.java](2109_trees_dp.java) | Java 1.8 | trees, dp | O(I+Z+n*H+q) time; O(n*H) space | AC | 0.437 s | 17600 KB | 11328341 |
| [2109_trees_dp.py](2109_trees_dp.py) | Python 3.12 x64 | trees, dp | O(I+Z+n*H+q) time; O(I+n*H+q+Z) space | AC | 2.875 s | 222288 KB | 11294869 |
| [2109_trees_dp.rs](2109_trees_dp.rs) | Rust 1.75 x64 | trees, dp | O(I+Z+n*H+q) time; O(I+n*H) space | AC | 0.359 s | 77192 KB | 11294872 |
| [2109_trees_segment_tree.cpp](2109_trees_segment_tree.cpp) | G++ 13.2 x64 | trees, segment_tree | O(I+Z+(n+q)*H) time; O(n*H) space | AC | 0.953 s | 29604 KB | 11315899 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [2109_trees_dp_optimized.go](2109_trees_dp_optimized.go) \* | Go 1.14 x64 | trees, dp | O(I+Z+n*H+q) time; O(n*H) space | AC | 0.25 s | 21888 KB | 11315683 |
| [2109_trees_dp_optimized.py](2109_trees_dp_optimized.py) \* | Python 3.12 x64 | trees, dp | O(I+Z+n*H+q) time; O(n*H) space | AC | 2.984 s | 19348 KB | 11315684 |

\* Go/Python have no eligible foreign rivals, so numerical rankings are unknown. Their existing optimized markers are retained; individual qualitative approvals cover optimized Go and simple Python, not a measured ranking failure.
