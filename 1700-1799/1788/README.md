# 1788. Choosing pairs to minimize weighted unmatched costs

[Timus 1788](https://acm.timus.ru/problem.aspx?space=1&num=1788) · difficulty 162 · greedy

Original problem by Sofia Tekhazheva (prepared by Denis Dublennykh), from the Ural Regional Team Programming Contest 2010.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

Two groups contain n elements with positive coefficients g_i and m elements with positive coefficients b_j. Choose any one-to-one partial matching between the groups; let k be its number of pairs. Matched elements cost zero. Each unmatched first-group element costs g_i, and each unmatched second-group element costs k·b_j. Find the minimum total cost over all valid choices, including k=0.

Time limit: 1.0 second. Memory limit: 64 MB.

## Input

The first line contains integers n, m (1≤n, m≤100). The second contains exactly n integers g₁..gₙ, the third exactly m integers b₁..bₘ. Every coefficient is a positive integer from 1 through 1000.

## Output

One integer: the minimum total cost.

## Checking

Exactly one canonical nonnegative integer token: the unique minimum total. Whitespace is ignored; wrong values/spellings, fractions and extra/missing tokens fail. No numerical tolerance applies.

## Examples

### Example 1

Input:

```
3 5
2 80 1
10 8 12 9 11
```

Output:

```
41
```

## Solution

Fix k, with 0≤k≤min(n,m). If a selected first-group coefficient is smaller than an unselected one, exchange them: the unmatched cost cannot increase. The same exchange in the second group saves k times the coefficient difference. Thus select the k largest coefficients in each group; when k=0 the second-group selection is empty and its cost is zero. Any bijection between the selected groups is legal and has the same cost.

Sort both groups ascending. For every k evaluate the sum of the n−k smallest g values plus k times the sum of the m−k smallest b values, then take the minimum. The readable versions and compact C++/Java rescan those prefixes, for sorting plus O(min(n,m)·(n+m)) summation, bounded by O((n+m)²). Live arrays require O(n+m); Python also creates temporary slices and retains its token input, while readable Rust retains the input String. Rescanning does not create quadratically many live elements.

Every candidate is at most 1000·(100−k)·(k+1)≤2550000, attained when both groups have100 coefficients equal to1000 and k is49 or50. The optimum is at most99000: for n≤99 choose k=0; for n=100 choose k=m and leave at most99 first-group elements unmatched. The maximum optimum occurs at n=100,m=1 with all first-group coefficients1000. Both bounds fit signed32bits; wider C++/Rust counters remain safe.

The own unsorted example has costs83,41,55,51 for k=0,1,2,3, so exactly one pair is best. Independent tests enumerate actual partial matchings and use unsorted selection dynamic programming, rather than assuming the exchange conclusion.

## Optimized solutions

C++ keeps sorting and repeated prefix summation, replacing iostream input/output with scanf/printf. Java keeps the same summation loops but replaces Scanner with a refillable four-KiB parser. Rust keeps both sorted groups and maintains their remaining sums: initially k=0, then subtract the next largest coefficient of each group before evaluating the next k. This makes each candidate O(1) after sorting, for O(n log n+m log m) total time and O(n+m) arrays. Its C-runtime getchar/putchar and fixed decimal scratch avoid a decoded input String and formatted output allocation.

C++ and Rust have equal recorded time and lower memory than their readable bases; Java improves both paired metrics. Rust also improves the asymptotic summation bound. These observations do not guarantee a repeatable timer tick. All five readable sources and meaningful comments remain; exact receipt pairs appear only in tables.

## Language notes

All five families have qualifying exact-source implementations under the shared [rating criteria](../../RATING_CRITERIA.md). A readable qualifying Go/Python needs no duplicate optimized file. The readable Java remains pedagogical even though its compact counterpart supplies fast coverage. Memory is omitted only strictly below1024KB; at or above the boundary both metrics are required. The documented same-language fallback applies when there is no current-compiler rival; historical rank values do not override the current tables.

`tests/test_selection.py` independently enumerates actual partial matchings for small groups, then uses unsorted selection dynamic programming to verify all stored expected costs. The latter chooses which coefficients remain unmatched without invoking the sorted exchange formula. All generated cases also run through every compiler-version solution. Arrays are built from input; no pregenerated sequence is used.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1788_greedy.cpp](1788_greedy.cpp) | G++ 13.2 x64 | greedy | O((n + m)^2) | AC | 0.015 s | 404 KB | 11304222 |
| [1788_greedy.go](1788_greedy.go) | Go 1.14 x64 | greedy | O((n + m)^2) | AC | 0.031 s | 1100 KB | 11289825 |
| [1788_greedy.java](1788_greedy.java) | Java 1.8 | greedy | O((n + m)^2) | AC | 0.125 s | 1852 KB | 11304227 |
| [1788_greedy.py](1788_greedy.py) | Python 3.12 x64 | greedy | O((n + m)^2) | AC | 0.093 s | 448 KB | 11304230 |
| [1788_greedy.rs](1788_greedy.rs) | Rust 1.75 x64 | greedy | O((n + m)^2) | AC | 0.046 s | 232 KB | 11304233 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1788_greedy_optimized.cpp](1788_greedy_optimized.cpp) | G++ 13.2 x64 | greedy | O((n + m)^2) | AC | 0.015 s | 172 KB | 11307198 |
| [1788_greedy_optimized.java](1788_greedy_optimized.java) | Java 1.8 | greedy | O((n + m)^2) | AC | 0.093 s | 396 KB | 11307199 |
| [1788_greedy_optimized.rs](1788_greedy_optimized.rs) | Rust 1.75 x64 | greedy | O(n log n+m log m) | AC | 0.046 s | 72 KB | 11325110 |
