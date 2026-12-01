# 1788. On the Benefits of Umbrellas

[Timus 1788](https://acm.timus.ru/problem.aspx?space=1&num=1788) · difficulty 162 · greedy

Original problem by Sofia Tekhazheva (prepared by Denis Dublennykh), from the Ural Regional Team Programming Contest 2010.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

n girls without umbrellas and m boys with umbrellas leave a party in
the rain. Each boy may walk one girl under his umbrella. A girl who
gets wet is upset by gᵢ. A boy who walks nobody is upset by bⱼ·k, where
k is the number of boys who do walk a girl. Paired girls and boys are
not upset. Find the smallest total upset.

Time limit: 1.0 second. Memory limit: 64 MB.

## Input

The first line contains integers n, m (1≤n, m≤100). The second contains exactly n integers g₁..gₙ, the third exactly m integers b₁..bₘ. Every coefficient is a positive integer from 1 through 1000.

## Output

The smallest total upset.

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

Fix k pairs, 0≤k≤min(n, m). If a smaller-g girl is sheltered while a larger-g girl is wet, swapping them cannot increase cost. The same exchange shelters a boy with larger b instead of one with smaller b, since every unpaired boy pays k·b. Thus shelter the k largest coefficients in each group. At k=0 the choice of boys is immaterial and their cost is zero. Any bijection between the selected groups gives the same cost; no particular matching must be printed.

Sort both groups ascending. For each k, add the n−k smallest g values and k times the sum of the m−k smallest b values, then minimize. The bases and optimized C++/Java rescan these prefixes: sorting plus O(min(n, m)·(n+m)) summation, bounded by O((n+m)²). Retained arrays use O(n+m); Python also creates temporary slices and retains integer/token input, and Rust base retains its whole input String, adding O(I) physical input. Rescanning does not allocate a quadratic number of simultaneously live elements.

Every candidate is at most 1000·(100−k)·(k+1)≤2550000, attained at n=m=100, all coefficients 1000 and k=49 or 50. The optimum is at most 99000: if n≤99 choose k=0; if n=100 choose k=m and leave at most 99 girls. It is attained with 100 girls of coefficient 1000 and one boy. Both bounds fit signed 32; larger C++/Rust integer types are also safe.

Our unsorted example has costs 83, 41, 55, 51 for k=0, 1, 2, 3. One pair is best, not the maximum number of pairs. Independent checks enumerate actual partial matchings in small groups and use an unsorted subset-choice dynamic program for larger groups, rather than assuming the greedy exchange conclusion.

## Optimized solutions

All five teaching sources and their comments remain. C++ keeps sorting and repeated prefix sums but uses scanf/printf: Accepted #11307198 is 0.015 s /172 KB versus #11304222 at 0.015 s /404 KB (57.43% less memory). Java keeps those sums and uses a 4096-byte refill parser instead of Scanner: #11307199 is 0.093 s /396 KB versus #11304227 at 0.125 s /1852 KB (25.60% less time, 78.62% less memory). These percentages describe measurements, not admission conditions.

Rust retains the same sorted groups but maintains both unpaired sums. Initially k=0 and best=sum(g). For k=1..min(n, m), subtract girls[n−k] and boys[m−k], then evaluate left_girls+k·left_boys. This removes exactly the next largest coefficient and covers every valid k with O(1) work per candidate. Total O(n log n+m log m+n+m) time, O(n+m) arrays. C getchar/putchar and 20-byte decimal scratch avoid retaining a decoded input String or constructing formatted output. Exact Accepted #11325110 is 0.046 s /72 KB versus base #11304233 at 0.046 s /232 KB; equal displayed time is not proof of acceleration. Numeric ranking, not percentage memory saving, admits it.

## Language notes

Use the shared [criteria](../../RATING_CRITERIA.md): top 10 OR top 15% for every family; time alone below 1024 KB. For 1–10 exact-compiler foreign submissions, use the prescribed sparse reference and the larger relative/one-tick time allowance. Foreign times below 0.015 s are EXCLUDED, not raised to 0.015. No separate first-place or 30% improvement admission remains.

Cached C++ has 62 peers, both versions time 1/63 pass. Java has 44: optimized time 2/45 passes, teaching base time 31/45 and memory 34/45 fail. Python has 25 current-family peers(13 CPython, 12 PyPy): its single readable source time 9/26 passes top 10, so no duplicate optimized file is required. Go has ONE exact peer #9221298 at 0.031 s /1060 KB; effective limits 0.046 s /1219 KB admit 0.031 s /1100 KB in BOTH metrics, even with memory rank 2/2.

Rust has no current-compiler foreign result, but fallback across the same language has three entries: Rust 1.25, 1.45, 1.58. Both current sources time 4/4 pass the rank rule, with memory ignored below 1024 KB. Sparse exact-compiler relative comparison does not apply to that historical fallback. Admission is numeric, not unknown or a manual exception; neither a memory-reduction threshold nor first place is needed. All ranks are cached observations, while Accepted IDs/time/memory stay paired.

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
