# 1822. Hugo II's War

[Timus 1822](https://acm.timus.ru/problem.aspx?space=1&num=1822) · difficulty 686 · binary_search

Original problem by Kirill Butin, from the XII USU Open Personal Contest, March 19, 2011.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

The nobles of a kingdom form a tree under the king, noble 1. An order
with a number x travels down from the king. A noble without vassals
gathers troops at once, taking tᵢ days. A noble with vassals waits until
at least x% of the direct vassals are ready, then gathers troops
in tᵢ days. The king sets out once at least x% of the direct vassals
are ready. Find the largest x for which the king sets out within t days.

Time limit: 0.5 seconds. Memory limit: 64 MB.

## Input

n and t (1 ≤ n ≤ 10⁴, 0 ≤ t ≤ 10⁶), followed by n−1 rows for nobles 2 through n. Row i gives its parent pᵢ (1 ≤ pᵢ ≤ n) and its own gathering time tᵢ (0 ≤ tᵢ ≤ 100). The parent links form a tree rooted at 1; a parent label may exceed its child label. The king has no own gathering delay. The searched percentage is between 0 and 100.

## Output

The largest x, with absolute error at most 10⁻⁴.

## Checking

The judge asks for absolute error at most 10⁻⁴. Repository tests use float:1e-6: exactly one finite numeric token with |actual−expected| ≤ 10⁻⁶·max(1,|expected|); this combines absolute and relative tolerance and is a different local comparison. NaN, infinity and extra tokens are rejected. Whitespace may vary; decimal notation uses a point rather than a comma. Scientific notation is also accepted by the local numeric parser.

## Examples

### Example 1

Input:

```
7 4
1 1
1 2
1 5
2 1
2 2
2 5
```

Output:

```
66.66666667
```

## Solution

Write q=x/100. For a fixed fraction q=a/b, a node with c children waits for ceil(a·c/b) of them. If this count is zero it waits zero days; otherwise take that order statistic of the children's ready days and add its own delay. A postorder obtained by traversing from the king handles arbitrary parent labels. The king's own delay is zero. Increasing q never decreases a ready day, so the feasible root shares form a closed interval starting at zero.

The largest feasible share is among fractions m/c, 0≤m≤c, for positive child counts c, or is 1 when the king is alone. Collect each distinct count once, sort its fractions, and binary-search the last feasible one using exact integer quotas. Distinct positive degrees sum to at most n−1; hence there are at most 2(n−1) candidates, with duplicates allowed. C++/Go/Java/Rust compare fractions by cross products; teaching Python sorts by float value and retains exact numerator/denominator for checks. Denominators are at most 9999, so distinct fractions differ by at least 1/9999², well above `binary64` rounding gaps in [0, 1].

Implementations that sort all child times cost O(n log n) per feasibility check and O(n log² n) overall. C++ uses nth_element and Rust select_nth_unstable to select only the required statistic rather than fully sorting every list. Tree edges, traversal order, candidate fractions, ready-day arrays and child work lists use O(n) auxiliary storage. Both Python versions and both Rust versions additionally retain whole-input data, O(I) bytes; the other versions read incrementally. Normal bounded-format input has I=O(n). The root traversal is iterative, including a chain of 10000 nodes.

In the own example, at q=2/3, node 2 waits for two of its children with ready days 1, 2, 5 and adds its own day, becoming ready on day 3. The king waits for two of nodes with ready days 3, 2, 5, so leaves on day 3≤4. Above 2/3, node 2 must wait for all three and becomes ready on day 6; the king also needs all three and leaves on day 6>4. Thus x=200/3, printed as 66.66666667.

Round 100·a/b to eight decimal places with integer arithmetic, half upward. The absolute rounding error is at most 5·10⁻⁹, comfortably below the judge requirement. Products for comparing fractions are at most 9999²<2³¹; path delays are at most 999900, and scaled output arithmetic fits signed 64 bits. At zero share the king leaves immediately; a late subtree's zero cap below means no positive share, not that it finishes on time at zero. A king with no children allows 100%.

## Optimized solutions

The tree DP removes the binary-search loop. First accumulate path delays s[v] from the king, including v's own delay. Let F[v] be the largest supported share of a positive order under the global deadline; zero is a sentinel for no positive feasible share. If s[v]>t, set F[v]=0. An on-time leaf supports F[v]=1. For an internal on-time node with c children, sort their limits b₁≥…≥b_c. Then

`F[v] = max over 1 <= r <= c of min(b_r, r/c).`

Indeed q is supported by at least r children whenever q≤b_r, and waiting for at most r children requires q≤r/c. Conversely, a feasible q has enough children whose limits are at least q and therefore satisfies one of these rank bounds. The increasing r/c and decreasing b_r cross once. At the first rank r with r/c≥b_r, the maximum is max(b_r,(r−1)/c); the source compares these fractions by integer cross products. This explains the break-and-select code, including ties, rather than merely saying both bounds apply. Total sorting work is O(Σ c log c)⊆O(n log n), auxiliary tree/limit/work arrays O(n), plus retained input where applicable.

Python uses lists of child indices and numerator/denominator tuples, sorting the tuples by float value; its input records are a shared iterator consumed in pairs by zip(records, records). Go uses `int32` head/sibling linked child lists, path days and fraction fields, sorting fractions by exact cross products. Rust uses `u16` links/traversal indices (0 is the sentinel), `u32` days/fraction products and exact unstable sorting, while still retaining its input String. At n≤10000 every node index fits `u16` and every cross product fits `u32`/`int32`.

Java uses primitive head/sibling/day/order arrays and packed long fraction keys instead of per-fraction objects and a comparator. A key contains floor(2³²·a/b), then a 14-bit numerator and 14-bit denominator. Both fields fit because they are≤9999; distinct fractions differ by more than 2⁻³², so their high keys strictly preserve numerical order. Equal rational values may have different low fields, which does not change the recurrence. Packed values are positive and below 2⁶¹. A reusable long array holds sorted child limits.

Selected paired runs remain Python 0.125 s/4116 KB→0.109 s/3356 KB; Rust 0.015 s/1368 KB→0.062 s/552 KB; Go 0.031 s/3820 KB→0.031 s/1608 KB; Java 0.156 s/6636 KB→0.093 s/808 KB. Rust trades time for memory; Go's displayed times tie. The mathematical complexity improvement is not a claim that every judged run becomes faster. All teaching files remain.

## Language notes

The common [rating criteria](../../RATING_CRITERIA.md) apply: time only below 1024 KB, ordinary top 10 or top 15%, and the prescribed exact-compiler small-cohort reference/tick rule. C++ already has a qualifying teaching file, so there is no duplicate C++ tree-DP program.

Teaching Java stores children in contiguous start/kids ranges; its repeated feasibility checks allocate ready and child-time arrays. Compact Java uses flat head/sibling arrays and packed rational sorting. C++/Go/Java consume input incrementally; both Python and both Rust implementations retain whole-input bytes or tokens at peak. All approaches have linear tree storage.

Test 10 is only the king-alone 100% endpoint; the normal runner does not force a Russian locale. Teaching Java already uses Locale.US and formats integer parts with `%d.%08d`, where the point is a literal character, not floating-point decimal formatting. Compact Java explicitly joins the integer parts with a point. The former claim that this fixture exposed a Russian decimal comma was unsupported.

Go has no eligible foreign submission even after compiler-family fallback. Its numerical rank remains unknown; a separate individual source-bound algorithm review closes qualitative coverage. Keep the historical marker below: qualitative approval does not assign a numerical place or automatically change markers. No new Accepted source or measurement is claimed.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|---|
| [1822_binary_search.cpp](1822_binary_search.cpp) | G++ 13.2 x64 | binary_search | O(n log^2 n) | AC | 0.031 s | 552 KB | 11321968 |
| [1822_binary_search.go](1822_binary_search.go) | Go 1.14 x64 | binary_search | O(n log^2 n) | AC | 0.031 s | 3820 KB | 11322431 |
| [1822_binary_search.java](1822_binary_search.java) | Java 1.8 | binary_search | O(n log^2 n) | AC | 0.156 s | 6636 KB | 11321961 |
| [1822_binary_search.py](1822_binary_search.py) | Python 3.12 x64 | binary_search | O(n log^2 n) | AC | 0.125 s | 4116 KB | 11322432 |
| [1822_binary_search.rs](1822_binary_search.rs) | Rust 1.75 x64 | binary_search | O(n log^2 n) | AC | 0.015 s | 1368 KB | 11321962 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|---|
| [1822_trees_dp.py](1822_trees_dp.py) | Python 3.12 x64 | trees, dp | O(n log n) | AC | 0.109 s | 3356 KB | 11318642 |
| [1822_trees_dp.rs](1822_trees_dp.rs) | Rust 1.75 x64 | trees, dp | O(n log n) | AC | 0.062 s | 552 KB | 11318846 |
| [1822_trees_dp.go](1822_trees_dp.go) \* | Go 1.14 x64 | trees, dp | O(n log n) | AC | 0.031 s | 1608 KB | 11321995 |
| [1822_trees_dp.java](1822_trees_dp.java) | Java 1.8 | trees, dp | O(n log n) | AC | 0.093 s | 808 KB | 11321996 |

\* Accepted; historical Go marker retained because no eligible foreign entries establish a numerical rank. A separate individual algorithm review closes qualitative coverage.
