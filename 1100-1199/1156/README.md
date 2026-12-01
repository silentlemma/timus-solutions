# 1156. Splitting 2N problems into two rounds with similar problems apart

[Timus 1156](https://acm.timus.ru/problem.aspx?space=1&num=1156) · difficulty 320 · graphs

Original problem by Evgeny Bryzgalov, from the Ural Team Programming Championship, Perm, April 2001, English round.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

`2N` problems, `1 ≤ N ≤ 50`, must be split into two rounds of `N` problems
each. `0 ≤ M ≤ 100` pairs of problems are similar and must not be in the same
round. Print the two rounds, or `IMPOSSIBLE`.

Time limit: 2 seconds. Memory limit: 64 MB.

## Input

Integers N,M with 1<=N<=50 and 0<=M<=100, then M pairs of similar
problem IDs. M=0 is allowed.

## Output

Two lines with the `N` problems of each round, or `IMPOSSIBLE`.

## Checking

Any valid split is accepted. The checker verifies that the two lines hold
`N` problems each and together all problems from 1 to `2N`, that no
similar pair shares a round, and that `IMPOSSIBLE` is printed only when no
split exists.

## Examples

### Example 1

Input:

```
2 3
1 3
2 1
4 3
```

Output:

```
1 4
2 3
```

## Solution

Join similar problems by edges. Within a connected component, the round
of one problem decides the rounds of all the others: neighbours alternate.
So every component must be two-coloured, and an odd cycle makes the
split impossible. A component with colour classes of sizes `a` and `b`
then gives either `a` or `b` problems to the first round, and problems
without any similar partner are components of size `(1, 0)`.

It remains to pick, for every component, which class goes to the first
round so that the first round has exactly `N` problems. This is a
subset-sum over the components: `reach[k]` holds the sizes the first `k`
components can give, and a walk back from `N` recovers the choice. There
are at most `2N = 100` components and sizes up to `N`, so the table is
tiny.

Let C<=2N be the component count. Adjacency, colours, members and
search stacks use O(N+M) words. Simple native reachability tables
keep (C+1)(N+1) cells for reconstruction; simple Python keeps up to
N+1 set entries for each of C+1 rows. Auxiliary storage is
O(N+M+CN), at most O(N²+M), not just the current row. Input retained
by Python/Rust adds I bytes. Optimized C++/Rust keep C+1 fixed-width
reachability words instead; Rust reserves arrays to the stated
100-vertex/200-directed-edge capacities. Bitmask Python keeps C+1
integers with at most 2N+1 bits each because it does not truncate
sums above N: O(CN) DP bits plus O(N+M) graph words. No recursive
search stack is used.

Pitfalls:

- colouring alone is not enough: the class sizes must also add up to `N`;
- a problem similar to itself makes the split impossible;
- a pair can be given twice;
- the rounds may be printed in any order of problems; here they are
  increasing.

The answers were checked by the checker on every test, and the
feasibility was compared with trying every choice of `N` problems on 200
random inputs with up to 14 problems.

## Optimized solutions

C++ and Rust store adjacency in flat arrays and colour each component with breadth-first search. Each row of the component subset-sum DP is one 64-bit word because a round has at most 50 problems. Shifting the preceding row by either colour-class size gives the next row. Keep those words to reconstruct the chosen class in each component by testing the preceding row. With at most 100 vertices and 200 directed edges, Rust stores labels and adjacency links in bytes. Rust enters through C main and transfers fixed byte buffers through the C runtime, finishing short writes.

The accepted Rust 1.75 x64 run takes 0.031 s versus 0.015 s for the base and uses 64 KB versus 244 KB.

The exact-source cache confirms Java and both Python sources by
ordinary time ranks below 1 MiB; teaching rows stay unstarred. Go
passes both small-cohort metrics. Both C++ versions pass ordinary
time ranks. Rust has no eligible rivals even after compiler fallback:
its numerical result is unknown, not a measured failure. A saved
qualitative review applies to the simple Rust source separately from
ranking evidence. Shared [rating criteria](../../RATING_CRITERIA.md)
govern current admission; qualifying bases need no identical copies.

## Language notes

These notes describe the simple implementations.

- All languages colour by depth-first search with an explicit stack and
  fill the same subset-sum table; Python keeps each row as a set.

Store the reachable group sizes as bitsets. Each connected component updates the bitset with two shifts, one for each colour class. Accepted submission 11324223 took 0.078 s and used 712 KB. The simple version took 0.078 s and used 892 KB.

## Solutions

The earlier qualitative approval of `1156_graphs.rs` has been individually revalidated against `1156_graphs.cpp` under the current documented constraints and checking rule. Both Accepted source hashes are unchanged, and the current repository suites passed for the candidate and reference. The renewed statement binding is recorded in the private review ledger. This is qualitative evidence for that source, not a numerical rank or approval of every distinct implementation.

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1156_graphs.cpp](1156_graphs.cpp) | G++ 13.2 x64 | graphs | O(N·(N + M)) | AC | 0.001 s | 224 KB | 11281228 |
| [1156_graphs.go](1156_graphs.go) | Go 1.14 x64 | graphs | O(N·(N + M)) | AC | 0.015 s | 1136 KB | 11281244 |
| [1156_graphs.java](1156_graphs.java) | Java 1.8 | graphs | O(N·(N + M)) | AC | 0.093 s | 616 KB | 11281275 |
| [1156_graphs.py](1156_graphs.py) | Python 3.12 x64 | graphs | O(N·(N + M)) | AC | 0.078 s | 892 KB | 11281259 |
| [1156_graphs.rs](1156_graphs.rs) | Rust 1.75 x64 | graphs | O(N·(N + M)) | AC | 0.015 s | 244 KB | 11281295 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1156_graphs_optimized.cpp](1156_graphs_optimized.cpp) | G++ 13.2 x64 | graphs | O(N + M), N ≤ 50 | AC | 0.015 s | 112 KB | 11310650 |
| [1156_graphs_optimized.rs](1156_graphs_optimized.rs) \* | Rust 1.75 x64 | graphs | O(N + M), N ≤ 50 | AC | 0.031 s | 64 KB | 11311218 |
| [1156_graphs_bitmask.py](1156_graphs_bitmask.py) | Python 3.12 x64 | graphs, bitmask | O(N + M + N²) | AC | 0.078 s | 712 KB | 11324223 |

\* The existing optimized Rust marker concerns an unknown numerical
target, not a verified missed threshold. No eligible Rust rivals are
available; 64 KB makes time the only applicable metric if a ranking
becomes available. An unknown result or the saved simple-source
algorithm review does not automatically add/remove a marker under
the shared policy. Do not infer a first place or a measured failure.
