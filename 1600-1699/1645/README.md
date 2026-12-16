# 1645. Rank bounds from finish order

[Timus 1645](https://acm.timus.ru/problem.aspx?space=1&num=1645) · difficulty 200 · fenwick

Original problem by Eugene Kurpilyansky and Alexey Samsonov, from the USU Junior Contest, October 2008.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

Skiers 1 to n start one after another, 30 seconds apart, and the final
table ranks them by their own time. Only the order of finishing is
known. For each skier find the best and the worst place they could
take.

Time limit: 1.5 seconds. Memory limit: 64 MB.

## Input

The first line contains integer n, 1≤n≤2000. Skiers are numbered 1..n in starting order. The second line is a permutation of 1..n giving their finishing order.

## Output

Print n lines in starting-number order. Line i contains the smallest and largest possible rank of skier i, separated by a space. Each bound is considered separately; all skiers need not attain their bounds in one physical race.

## Checking

The local checker compares the 2n tokens in order. It ignores whitespace layout but requires identical integer spelling. Print one pair per line as requested.

## Examples

### Example 1

Input:

```
4
2 4 1 3
```

Output:

```
3 4
1 3
2 4
1 2
```

## Solution

Skier numbers give start order, with a 30-second gap. Relative to
skier `i`, a later starter finishing earlier is necessarily faster; an
earlier starter finishing later is necessarily slower. The other two
orders allow either comparison. Thus the best possible rank is
`1 + forced_faster`, and the worst is `n − forced_slower`.

These bounds are attainable simultaneously for all undecided opponents
relative to the chosen skier. For the best rank, cluster all earlier
finishes just before its finish, within less than 30 seconds total;
place all later finishes more than `30n` seconds after it. Every earlier
starter who finished earlier then took longer; every later starter who
finished later also took longer. For the worst rank, put all earlier
finishes more than `30n` seconds before it and cluster later finishes
just after it within less than 30 seconds. Every undecided opponent is
then faster. Preserve each group's given strict finish order, and add a
common large offset so all race durations are positive. Durations may
be chosen distinct. The construction is separate for each requested
skier/bound, as required; all skiers need not achieve their extrema in
one race.

Let `p=place[i]` and let `e` count skiers who both started and finished
before `i`. There are `p−1−e` forced faster skiers and `i−1−e` forced
slower ones. The answers are `p−e` and `n−i+e+1`.

Process skiers in start order. A Fenwick tree contains the finish
positions of precisely the earlier starters. Query the prefix through
`p−1` to obtain `e`, print the two ranks, then insert `p`. Querying
before insertion preserves this invariant. Induction proves all counts
and ranks. Time `O(n log n)`, storage `O(n)`. With `n≤2000`, counts and
indices fit ordinary machine integers. Finish order equal to start order
permits every rank; reverse order fixes each rank.

## Optimized solutions

Rust stores ranks and counts in 32-bit cells since none exceeds 2000. It uses a C entry point and streams numbers with getchar and putchar, avoiding the input string, token vector and accumulated output. This adds manual conversion and unsafe calls. Measured memory falls at the same recorded time.

## Language notes

All five languages use the same Fenwick tree invariant and O(n) storage.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1645_fenwick.cpp](1645_fenwick.cpp) | G++ 13.2 x64 | fenwick | O(n log n) | AC | 0.015 s | 184 KB | 11308415 |
| [1645_fenwick.go](1645_fenwick.go) | Go 1.14 x64 | fenwick | O(n log n) | AC | 0.031 s | 1176 KB | 11288492 |
| [1645_fenwick.java](1645_fenwick.java) | Java 1.8 | fenwick | O(n log n) | AC | 0.093 s | 652 KB | 11288494 |
| [1645_fenwick.py](1645_fenwick.py) | Python 3.12 x64 | fenwick | O(n log n) | AC | 0.093 s | 852 KB | 11288493 |
| [1645_fenwick.rs](1645_fenwick.rs) | Rust 1.75 x64 | fenwick | O(n log n) | AC | 0.046 s | 268 KB | 11308416 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1645_fenwick_optimized.rs](1645_fenwick_optimized.rs) | Rust 1.75 x64 | fenwick | O(N log N) time; O(N) space | AC | 0.046 s | 76 KB | 11325530 |
