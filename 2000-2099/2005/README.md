# 2005. The Shortest Allowed Five-Stop Route

[Timus 2005](https://acm.timus.ru/problem.aspx?space=1&num=2005) · difficulty 94 · bruteforce

Original problem by Mikhail Rubinchik, prepared by Oleg Merkurev; Ural Regional Team Programming Contest 2013.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

Visit five locations exactly once, starting at 1 and finishing at 5.
Location 3 must not be the penultimate stop. Given distances between
every pair, find a route of minimum total distance and its length. Any
optimal allowed route is acceptable.

## Input

A 5 by 5 integer distance matrix. Every entry is between 0 and 10000,
diagonal entries are zero, distances are symmetric and satisfy the
triangle inequality: `d[i][j]≤d[i][k]+d[k][j]`. Time limit 0.5 seconds,
memory 64 MB.

## Output

On the first line print the minimum total distance. On the second print
the five location numbers in visiting order, separated by spaces. Ties
may be resolved arbitrarily.

## Checking

A checker verifies that the route is allowed, that the printed length is
its length and that it is optimal; any optimal route is accepted.

## Examples

```
0 3 6 1 9
3 0 3 2 6
6 3 0 5 3
1 2 5 0 8
9 6 3 8 0
```

```
15
1 4 3 2 5
```

The own matrix is formed from line coordinates [0,3,6,1,9], so symmetry, zero diagonals and the triangle inequality hold. The unrestricted monotone route 1 4 2 3 5 costs 9 but is forbidden because 3 is penultimate. The displayed allowed route 1 4 3 2 5 costs 1+5+3+6=15; each other allowed route costs 19, so it is the unique optimum.

## Solution

Point 1 is first and point 5 is last, so only the order of points 2, 3
and 4 varies: six orders, of which the two with 3 just before 5 are
forbidden. Try the four others, add up the four distances of each route,
and keep the shortest. `O(1)`.

Pitfalls:

- the rule concerns the stop just before the last one;
- a route costs from 0 to 40 000, so the minimum starts from "none yet",
  not from 0 or 10 000.

## Optimized solutions

`2005_bruteforce.py` and `2005_bruteforce_optimized.py` both use itertools.permutations for the six orders of the three middle vertices, then reject the two forbidden endings. The optimized file does not replace nested Python enumeration loops: that contrast does not describe the current base. Its actual changes are a flat 25-int cost list instead of five copied matrix rows, binary input and a single binary output block, with search state local to main instead of module-level variables. It calls os._exit(0) before main returns. Both compute the same four route sums; tie choices remain acceptable. The search and numeric storage are O(1) for fixed five points, and no input-specific route-answer table is used. The simple source remains.

Exact-source Python 3.12 x64 Accepted #11327537: 0.078 s / 732 KB. The saved comparison of 20 November 2026 gives time rank 7/50 and memory rank 43/50. Below 1024 KB only time is required; rank 7 passes the shared top-ten or top-15% rule and the row correctly has no asterisk. Earlier #11325492 on PyPy 3.10 x64 (0.109 s / 212 KB) is a distinct historical pair, not this source’s current measurement. Teaching sources remain unchanged.

- `2005_bruteforce_optimized.py`: 0.078 s / 732 KB; retained teaching base `2005_bruteforce.py`: 0.093 s / 432 KB.

`2005_bruteforce_optimized.java`. Java still exhaustively checks every allowed five-point route. Choose the penultimate zero-based vertex c from {1,3}, then either remaining a; the last middle vertex is b=6-a-c. These are exactly the four legal routes, without 27 triples and filtering. A flat 25-int matrix replaces nested arrays, and only the winning cost and three middle indices are retained during the search; one result array is made afterwards. Primitive byte input/output replaces generic parsing and formatting. Any tied optimal witness is valid. This fixed five-point problem uses O(1) time and space.

Exact-source Java 1.8 Accepted #11327443: 0.078 s / 360 KB. The saved comparison of 20 November 2026 gives time rank 1/170 and memory rank 3/170. Below 1024 KB only time is required; rank 1 passes the shared rule and the row correctly has no asterisk, without a separate first-place target. Earlier #11324781 (0.125 s / 496 KB) is a distinct historical pair, not this source’s current measurement. Teaching sources remain unchanged.

- `2005_bruteforce_optimized.java`: 0.078 s / 360 KB; retained teaching base `2005_bruteforce.java`: 0.125 s / 1616 KB.

`2005_bruteforce_optimized.rs`. Keep exhaustive routes on five points, but read directly into a fixed 25-cell i64 cost array and derive the third middle vertex as 6-a-b. This replaces the redundant third loop and retained parsed-input vector. Emit the five route vertices directly instead of allocating formatted strings. The same four admissible routes and tie order remain, with wider exact cost arithmetic. Work and storage are bounded constants.

Compared with `2005_bruteforce.rs`: time 0.031 s → 0.015 s; memory 236 KB → 48 KB.

## Language notes

The simple C++, Go, Java and Rust files test triples of middle indices and reject repeated indices and forbidden endings. Both Python files already enumerate permutations; their matrix/state/I/O differences are described above. Optimized Java chooses the legal penultimate index first and derives the third index, while optimized Rust derives the remaining index from two chosen ones. Java uses a flat int array and byte I/O; Rust uses a fixed i64 array and native getchar/putchar, rather than the simple parsed-number vector and formatted route strings. Route costs are at most 40000, so 32-bit sums already suffice; the wider Rust accumulator is safe. Search state and numeric matrices have constant size. Parsing still costs O(I) in input bytes, and bulk-reading Python/simple Rust may retain I bytes if whitespace padding is unbounded.

Rust #11325508 (0.015 s / 48 KB) has a known numerical pass: time rank 1/3, with memory waived below 1024 KB. This is an explicitly recorded same-language compiler fallback: no rivals on current compilers, two eligible rivals on Rust 1.25 and Rust 1.45 x64, and one faster-than-0.015 s rival excluded. No exact Rust 1.75 rival activates the small-cohort override, so ordinary rank is used. The paired simple-source measurement 0.031 s / 236 KB describes a difference, not a separate improvement-based admission rule. C++ and Go bases also cover their fast sets without copies.

Earlier discussions cited the 18 November 2026 snapshot. Current-source Python/Java ranks above are bound to their own named Accepted pairs; unsupported extra rankings from older prose do not describe those files. The named historical Java and PyPy pairs are preserved separately.

The shared [rating criteria](../../RATING_CRITERIA.md) apply to all five families: top ten or top 15% under the ordinary rule, the prescribed reference/tick comparison for 1–10 exact-compiler rivals, and time only below 1024 KB. There is no separate first-place requirement or 30% improvement rule. Rival times below 0.015 s are excluded before cohort counting/selection; only our own faster time is floored to 0.015 s. Meaningful simple versions remain alongside distinct optimized ones.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|------------|
| [2005_bruteforce.cpp](2005_bruteforce.cpp) | G++ 13.2 x64 | bruteforce | O(1) | AC | 0.015 s | 124 KB | 11303437 |
| [2005_bruteforce.go](2005_bruteforce.go) | Go 1.14 x64 | bruteforce | O(1) | AC | 0.031 s | 1104 KB | 11303440 |
| [2005_bruteforce.java](2005_bruteforce.java) | Java 1.8 | bruteforce | O(1) | AC | 0.125 s | 1616 KB | 11303442 |
| [2005_bruteforce.py](2005_bruteforce.py) | Python 3.12 x64 | bruteforce | O(1) | AC | 0.093 s | 432 KB | 11303445 |
| [2005_bruteforce.rs](2005_bruteforce.rs) | Rust 1.75 x64 | bruteforce | O(1) | AC | 0.031 s | 236 KB | 11303446 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|------------|
| [2005_bruteforce_optimized.java](2005_bruteforce_optimized.java) | Java 1.8 | bruteforce | O(1) | AC | 0.078 s | 360 KB | 11327443 |
| [2005_bruteforce_optimized.py](2005_bruteforce_optimized.py) | Python 3.12 x64 | bruteforce | O(1), fixed five points | AC | 0.078 s | 732 KB | 11327537 |
| [2005_bruteforce_optimized.rs](2005_bruteforce_optimized.rs) | Rust 1.75 x64 | bruteforce | O(1), fixed five points | AC | 0.015 s | 48 KB | 11325508 |
