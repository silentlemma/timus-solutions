# 1078. The longest chain of segments nested one inside the next

[Timus 1078](https://acm.timus.ru/problem.aspx?space=1&num=1078) · difficulty 356 · dp

Original problem by Emil Kelevedzhiev, from the Informatics Tournament of the Winter Mathematical Festival, Varna 2001.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

`N` segments on a line (`0 < N < 500`) have integer ends in
`[−10000, 10000]`. A segment is inside another if it lies within it and
neither of its ends coincides with an end of the other. Find the longest
sequence of segments in which each one is inside the next, and print its
length and the numbers of its segments from the shortest to the longest.

Time limit: 1 second. Memory limit: 64 MB.

## Input

`N`, then `N` lines with the left and right ends of a segment. Segments are numbered 1 through N in input order.

## Output

The length of the sequence, then the numbers of its segments.

## Checking

Any longest sequence is accepted. The checker verifies that it has the
greatest possible length and that each listed segment is strictly inside
the next one.

## Examples

### Example 1

Input:

```
4
-2 2
-1 1
-3 3
4 5
```

Output:

```
3
2 1 3
```

## Solution

"Inside" means `L₂ < L₁` and `R₁ < R₂`, so a segment inside another is
strictly shorter. Sorted by length, the segments form a topological order
of the nesting relation, and a longest path in this order is a simple
dynamic programming: `best[i] = 1 + max best[j]` over the shorter segments
`j` that lie inside `i`, with `prev[i]` remembering the choice. The
answer ends at the segment with the largest `best`, and following `prev`
lists the chain from the outside in, so it is printed reversed.
`O(N^2)`.

The quadratic DP stores O(N) endpoints, order indices, best lengths,
predecessors and reconstructed chain, not an N-by-N table. Sorting
workspace and the temporary Python order slice are at most O(N). The
sorting/subsequence alternatives also use O(N) keys, tails and parents.
Retained input/output text adds its own byte lengths where applicable.

Pitfalls:

- common ends do not count: `[0, 1]` is not inside `[0, 3]`, and equal
  segments are not inside each other;
- a segment of zero length can be inside another, and nothing can be
  inside it;
- the order must go from the shortest segment to the longest;
- if a segment is given with its ends in the other order, the solutions
  swap them, which describes the same segment.

The checker finds the longest length by a memoised search over all
segments and checks the listed chain.

## Optimized solutions

`1078_binary_search_sorting.java`. This alternative replaces quadratic containment DP with sorting and a strict decreasing-right-endpoint subsequence. Normalize endpoints, pack left, right and the original ID into a long, then sort primitive keys. Right endpoints increase within equal-left groups, preventing such a group from extending a strictly decreasing chain. Binary-search tails and retain parent IDs to reconstruct the innermost-to-outermost chain. N<=500 fits nine ID bits; coordinates are in [-10000,10000]. O(N log N) time, O(N) storage, with 4096-byte input/output. Its binary_search_sorting name distinguishes the algorithm from the retained readable and optimized DP versions.

Exact-source Java 1.8 Accepted #11327521: 0.109 s / 428 KB. Saved 2026-11-20 compiler-cohort ranks, time then memory: 6/44; 1/44. Strict admission uses time only below 1024 KB: top ten or top 15%, ties share rank and percentage cutoff rounds up. The current cached audit confirms time-only admission and the unstarred Java sorting/subsequence row; there is no separate first-place target. The preserved previous variant has its own paired receipt #11324973 (Java 1.8): 0.156 s / 2768 KB; do not mix measurements or runtimes. All teaching sources remain unchanged.

- `1078_binary_search_sorting.java`: 0.109 s / 428 KB; retained teaching base `1078_dp.java` (Java 1.8): 0.14 s / 4608 KB.

Go sorts by decreasing left endpoint and finds a strictly increasing subsequence of right endpoints. Equal left endpoints are ordered by decreasing right endpoint, so they cannot both be selected. Rust reverses both comparisons and finds a strictly decreasing subsequence instead. Each version binary-searches its array of best endpoints and records a predecessor to reconstruct the chain. Rust uses fixed arrays with 16-bit endpoints and indices, which fit the input bounds, plus byte buffers for input and output.

The current cached audit confirms C++/Python/Rust bases by time rank
only below 1 MiB. The teaching Java base and earlier optimized Java DP
fail their required comparison, but the distinct Java sorting/subsequence
source qualifies by time only. Optimized Go qualifies against its exact-
compiler small-cohort time reference. Apply the shared
[rating criteria](../../RATING_CRITERIA.md), reuse qualifying bases
without duplicate files and keep all teaching rows unstarred.

`1078_dp_optimized.java`. Java retains the algorithm and its data structures described for the simple version. A fixed byte buffer and FastInput replace Scanner and its regular-expression and locale machinery. Integer tokens are parsed directly; strings still use UTF-8 decoding when requested, and decimal tokens retain explicit numeric conversion. Lookahead keeps a token only when needed. The output algorithm is unchanged. This removes general-purpose parsing overhead; the table describes algorithmic work, with input scanning linear in the number of bytes and a bounded input buffer.

Compared with `1078_dp.java`: time 0.140 s → 0.156 s; memory 4608 KB → 2 768 KB.

## Language notes

These notes describe the simple implementations.

- Python reads the ends with stepped slices and builds `left` and
  `right` with `min` and `max`.
- Rust picks the last segment with `max_by_key`.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1078_dp.cpp](1078_dp.cpp) | G++ 13.2 x64 | dp | O(N^2) | AC | 0.015 s | 204 KB | 11278988 |
| [1078_dp.go](1078_dp.go) | Go 1.14 x64 | dp | O(N^2) | AC | 0.031 s | 3448 KB | 11278990 |
| [1078_dp.java](1078_dp.java) | Java 1.8 | dp | O(N^2) | AC | 0.140 s | 4608 KB | 11278994 |
| [1078_dp.py](1078_dp.py) | Python 3.12 x64 | dp | O(N^2) | AC | 0.093 s | 888 KB | 11278993 |
| [1078_dp.rs](1078_dp.rs) | Rust 1.75 x64 | dp | O(N^2) | AC | 0.031 s | 292 KB | 11278995 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1078_binary_search_sorting.go](1078_binary_search_sorting.go) | Go 1.14 x64 | binary_search, sorting | O(N log N) | AC | 0.015 s | 964 KB | 11310522 |
| [1078_dp_binary_search.rs](1078_dp_binary_search.rs) | Rust 1.75 x64 | dp, binary_search | O(N log N) | AC | 0.015 s | 196 KB | 11311144 |
| [1078_dp_optimized.java](1078_dp_optimized.java) \* | Java 1.8 | dp | O(N^2) | AC | 0.156 s | 2768 KB | 11324973 |
| [1078_binary_search_sorting.java](1078_binary_search_sorting.java) | Java 1.8 | binary_search, sorting | O(N log N) time; O(N) storage | AC | 0.109 s | 428 KB | 11327521 |

\* Accepted; the rating target is not yet met. This version may be optimized further.
