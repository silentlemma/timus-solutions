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
its length and that it is optimal; any optimal route is accepted. It also
requires two lines: one integer for the cost and five for the route. Ordinary
surrounding whitespace and either LF or CRLF line endings are accepted.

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

Both Python versions enumerate six permutations and reject the two forbidden endings. The optimized one uses a flat 25-integer cost list instead of copied matrix rows, keeps search state local to main and emits one binary block through os.write before os._exit(0). It does not replace nested enumeration loops in the current Python base.

Java chooses the penultimate zero-based vertex c from {1,3}, then one remaining a and derives b=6−a−c. These are exactly the four legal routes. It uses a flat matrix, byte I/O and only the best cost and three middle indices during the search. Rust derives the remaining middle vertex from two chosen indices, reads a fixed 25-cell i64 array and emits route digits directly through C I/O. Any tied optimal route is valid.

Search work and numerical state are O(1) for five points. These are exhaustive constructions, not precomputed answers for particular matrices. The tables contain the source-matched runtime and measurements; readable C++ and Go already provide qualifying coverage without duplicated files.

## Language notes

The simple C++, Go, Java and Rust files test triples of middle indices and reject repeated indices and forbidden endings. Both Python files already enumerate permutations; their matrix/state/I/O differences are described above. Optimized Java chooses the legal penultimate index first and derives the third index, while optimized Rust derives the remaining index from two chosen ones. Java uses a flat int array and byte I/O; Rust uses a fixed i64 array and native getchar/putchar, rather than the simple parsed-number vector and formatted route strings. Route costs are at most 40000, so 32-bit sums already suffice; the wider Rust accumulator is safe. Search state and numeric matrices have constant size. Parsing still costs O(I) in input bytes, and bulk-reading Python/simple Rust may retain I bytes if whitespace padding is unbounded.

The shared [rating criteria](../../RATING_CRITERIA.md) apply to all five families: top ten or top 15% under the ordinary rule, the prescribed reference/tick comparison for 1–10 exact-compiler rivals, and time only below 1024 KB. Rival times below 0.015 s are excluded before cohort counting/selection; only our own faster time is floored to 0.015 s. Meaningful simple versions remain alongside distinct optimized ones.

The paired Python receipts record lower time at higher memory. These observations do not establish a general repeatable speedup.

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
| [2005_bruteforce_optimized.py](2005_bruteforce_optimized.py) | Python 3.12 x64 | bruteforce | O(1), fixed five points | AC | 0.062 s | 764 KB | 11336034 |
| [2005_bruteforce_optimized.rs](2005_bruteforce_optimized.rs) | Rust 1.75 x64 | bruteforce | O(1), fixed five points | AC | 0.015 s | 48 KB | 11325508 |
