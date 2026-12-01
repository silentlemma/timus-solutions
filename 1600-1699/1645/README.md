# 1645. Ski Race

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

## Checking

The repository uses `judging: tokens`: exactly `2n` integer tokens, the best/worst pair for each skier in starting order. Whitespace layout is ignored, so the local runner does not enforce the n lines requested above. Integer spelling must match: extra/missing tokens, swapped bounds/rows, leading zeros or decimal-point notation fail. Historical verification of the earlier formatter refresh follows; its 13-input suite size is not the size of the expanded current suite.

Compare the two integer tokens for each skier in start order.
The rank formulas were checked using 10078 exact physical race-time
constructions: best and worst for every target in all permutations
through six skiers, with positive distinct durations and the required
finish order. This validates attainability as well as necessary pairwise
comparisons. Separately, both actual newly formatted C++/Rust programs
passed 996 extra inputs against direct pair counts: all 873 permutations
through six skiers, 120 random races and three maximum-size races. Each
also passed 13 repository inputs in Docker and has its own exact-source
Accepted. The physical witnesses are mathematical checks, not 10078
executions of each native program.

## Optimized solutions

`1645_fenwick_optimized.rs`. Keep the finishing-position Fenwick tree and the same lower/upper place formulas. Read the permutation directly into u32 positions, store u32 counts, and emit each pair immediately. Remove the retained parsed input vector and full output string. O(N log N) time and O(N) space; counts never exceed N.

Compared with `1645_fenwick.rs`: time 0.046 s → 0.046 s; memory 268 KB → 76 KB.

## Language notes

All five languages retain the same Fenwick invariant. C++/Go keep position/tree arrays and stream output with stdio or bufio; Java has two int arrays and a StringBuilder for the output. Python retains split input tokens, boxed position/tree lists and output lines; teaching Rust retains the full input String, parsed usize vector, two arrays and output String. Storage is O(n) words plus input O(I) and any retained output B. The Rust alternative reads through C getchar directly into two u32 vectors, `8(n+1)` bytes of element payload, then emits each pair with C putchar and a 20-byte digit array. Its counts/positions≤2000 fit u32; no parsed input vector or full output String remains, though C buffers still exist. Total work can be stated as O(I+n·log(n+1)+B), covering the n=1 case.

The earlier C++/Rust formatter refresh had its own Accepted results; formatting alone is not called an algorithmic optimization. The saved 2 November 2026 policy snapshot and then-discussed simpler pair-scan candidates are historical, not evidence of current first places or active pending submissions. The current cached audit confirms qualifying bases for all five families, plus the distinct optimized Rust. No identical fast copies are needed. Use the shared [rating criteria](../../RATING_CRITERIA.md): the same policy for every family, time only strictly below 1024 KB and the documented small-cohort/reference/tick rules. Neither first place in every metric nor an empty competitor sample supplies a separate admission rule. All six source files, meaningful comments and paired Accepted/compiler/time/memory measurements remain unchanged.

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
