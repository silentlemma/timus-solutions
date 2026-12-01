# 2024. Selecting whole color groups

[Timus 2024](https://acm.timus.ru/problem.aspx?space=1&num=2024) · difficulty 339 · sorting, combinatorics

Original problem by Nikita Sivukhin, from the Ural Regional Team Programming Contest 2014.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

There are `n` distinct objects, identified by their positions in a
string. The lowercase letter at a position gives that object's color.
Select a subset using at most `k` distinct colors. Find its maximum
possible size and the number of different subsets of that size. Two
subsets differ when at least one object index belongs to only one of
them; selecting colors or ordering the chosen objects does not itself
create another subset.

Constraints: `1 ≤ n ≤ 100000`, `1 ≤ k ≤ 26`, colors `a` through `z`.
Time limit: 1 second. Memory limit: 64 MB. The count is an exact
integer, with no modulus.

## Input

The first line contains the color string of length `n`; `n` is not given
separately. The second line contains `k`.

## Output

Print two integers separated by a space: the maximum subset size and the
number of subsets attaining that size.

## Checking

Outputs are compared token by token.

## Examples

```
qxyqxz
1
```

```
2 2
```

```
zzxyxzy
2
```

```
5 2
```

## Solution

Count all 26 color frequencies and sort them in descending order,
including zeros. The maximum size is the sum of the first `k`
frequencies. Let `b` be the frequency in position `k` of that order.

If `b = 0`, fewer than `k` colors occur. All objects can be taken, and
there is exactly one such subset. Different choices of absent colors
must not be counted as different sets of object indices.

Otherwise let `g` be the number of frequencies strictly greater than
`b`, and let `t` be the number equal to `b`. Every optimal subset
contains all `g` larger groups and exactly `r = k-g` of the `t` tied
groups. Thus the answer count is `C(t,r)`.

Why are complete groups enough? If a chosen color has an omitted object,
adding that object increases the size without increasing the number of
colors. Such a subset cannot be optimal. If more colors may still be
used, adding any remaining positive group improves the size.
Consequently an optimum uses the `k` most frequent positive groups, or
every positive group if fewer than `k` exist.

For the boundary characterization, replacing a selected smaller group by
an unselected larger group strictly increases the size. Hence every
group above `b` is mandatory, every group below `b` is excluded, and
only choices among equal positive groups remain. Conversely, any `r`
boundary groups have the same total size. Distinct choices differ in
actual object indices because these groups are nonempty. Once colors are
fixed, all their objects must be included, so there are no further
choices within a group.

Compute the binomial coefficient with `q = min(r,t-r)`, starting from
`ways = 1` and applying `ways = ways * (t-i+1) / i` for `i = 1..q`. Each
division is exact because the intermediate result is `C(t,i)`. Use wide
integer multiplication, not factorials: the final maximum is `C(26,13) =
10400600`, but `26!` does not fit in 64 bits.

The first example has frequencies q=2, x=2, y=1, z=1. With one color, either the whole q group or the whole x group gives size 2, so there are two optimal subsets. The second has z=3, x=2, y=2: all z objects are mandatory and either x or y supplies the second group, giving size 5 in two ways.

For alphabet size `σ`, time is `O(n + σ log σ)` and frequency storage is
`O(σ)`. Here `σ = 26`, so time is `O(n)`. The submitted programs buffer
the input string, making total additional storage `O(n + σ)`, or `O(n)`
for this fixed alphabet. A cardinality-constrained knapsack over whole
groups is another approach, using `O(σk)` work after counting; it is
useful as an independent check.

Pitfalls:

- The restriction concerns the number of distinct colors, not the number
  of objects.
- Equal-colored objects still have distinct indices, but an optimal
  chosen group is whole.
- Count subsets, not permutations. Absent colors produce no extra choices.
- Resolve ties at the cutoff, including `k = 1` and `k = 26`.
- Do not use factorials or floating point for the exact count.

## Optimized solutions

C++ and Rust count frequencies while reading the word, so the word itself need not be stored. Sort the 26 counters and find the range equal to the cutoff. The same multiplicative binomial recurrence counts how many colors can be chosen from this tied range. Its largest intermediate product is at most 26·C(26, 13), which fits in 32 bits.

Java reuses its qualifying simple [2024_sorting_combinatorics.java](2024_sorting_combinatorics.java), #11328363 (0.093 s / 1224 KB), with saved ranks 1/61 in time and 4/61 in memory; both metrics meet the ordinary shared rule. Go uses [2024_combinatorics_parsing_optimized.go](2024_combinatorics_parsing_optimized.go), #11329328 (0.015 s / 1468 KB). Its one exact Go 1.14 rival #10788003 (0.015 s / 1540 KB) gives mandatory caps 0.031 s and 1771.00 KB: both pass. Simple Go #11292833 (0.046 s / 1772 KB) exceeds both caps and remains a teaching version. Python uses [2024_sorting_combinatorics_optimized.py](2024_sorting_combinatorics_optimized.py), #11328620 (0.078 s / 876 KB). Six exact CPython 3.12 rivals select the third, #11152194 (0.078 s / 1068 KB), giving time cap 0.093 s. Our memory below 1024 KB is waived; simple Python #11292836 (0.109 s / 776 KB) misses the time cap. Displayed family ranks are not an alternative to these small-cohort comparisons. All meaningful simple versions remain; qualifying files need no duplicate.

### Accepted source update

The entries below use the shared [rating criteria](../../RATING_CRITERIA.md) and exact-source Accepted evidence. Earlier performance discussions describe historical runs and snapshots, not a separate current admission rule. Meaningful simple versions and earlier distinct implementations remain available.

`2024_sorting_combinatorics_optimized.py`. Use the built-in string count for the relevant letter, keeping the original counting formula. The standalone program flushes both output streams before os._exit(0), avoiding interpreter teardown after the complete answer has been written. This changes process shutdown, not the mathematical algorithm; the simple version remains available.

Accepted #11328620 (Python 3.12 x64): **0.078 s / 876 KB**. Archived comparison: `2024_sorting_combinatorics.py` (Python 3.12 x64) — 0.109 s / 776 KB (#11292836).


`2024_combinatorics_parsing_optimized.go`. Handle selection of one letter by a maximum/tie scan and selection of the whole alphabet by the total length. Retain the general frequency ordering and exact binomial boundary count for every other limit. Specialize token conversion and numeric output to the types actually used, removing unused generic branches while retaining the algorithm and comments.

This exact source has its own Accepted and meets the shared [rating criteria](../../RATING_CRITERIA.md). Time and memory below come from the same run; repeated runs can differ because of judge timing. Existing simple and distinct optimized implementations are preserved.

Accepted #11329328 (Go 1.14 x64): **0.015 s / 1468 KB**.

## Language notes

These notes describe the simple implementations.

C++, Go and Rust use 64-bit integers for the binomial coefficient; Java
uses `long`. Python integers are exact. Frequency sums fit ordinary
integers. Java sorts ascending and takes the last `k` entries; the other
ports sort descending and take the first `k`. Go reads through
`fmt.Fscan` with a buffered reader, so a 100000-character token is
supported without the default Scanner token limit. CPython uses the same
linear scan.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [2024_sorting_combinatorics.cpp](2024_sorting_combinatorics.cpp) | G++ 13.2 x64 | sorting, combinatorics | O(n) | AC | 0.015 s | 668 KB | 11292830 |
| [2024_sorting_combinatorics.go](2024_sorting_combinatorics.go) | Go 1.14 x64 | sorting, combinatorics | O(n) | AC | 0.046 s | 1772 KB | 11292833 |
| [2024_sorting_combinatorics.java](2024_sorting_combinatorics.java) | Java 1.8 | sorting, combinatorics | O(n) | AC | 0.093 s | 1224 KB | 11328363 |
| [2024_sorting_combinatorics.py](2024_sorting_combinatorics.py) | Python 3.12 x64 | sorting, combinatorics | O(n) | AC | 0.109 s | 776 KB | 11292836 |
| [2024_sorting_combinatorics.rs](2024_sorting_combinatorics.rs) | Rust 1.75 x64 | sorting, combinatorics | O(n) | AC | 0.046 s | 472 KB | 11292855 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [2024_sorting_combinatorics_optimized.cpp](2024_sorting_combinatorics_optimized.cpp) | G++ 13.2 x64 | sorting, combinatorics | O(n) | AC | 0.015 s | 120 KB | 11310461 |
| [2024_sorting_combinatorics_optimized.rs](2024_sorting_combinatorics_optimized.rs) \* | Rust 1.75 x64 | sorting, combinatorics | O(n) | AC | 0.046 s | 212 KB | 11310463 |
| [2024_sorting_combinatorics_optimized.py](2024_sorting_combinatorics_optimized.py) | Python 3.12 x64 | sorting, combinatorics | O(n) | AC | 0.078 s | 876 KB | 11328620 |
| [2024_combinatorics_parsing_optimized.go](2024_combinatorics_parsing_optimized.go) | Go 1.14 x64 | combinatorics, parsing | O(n) | AC | 0.015 s | 1468 KB | 11329328 |

\* Accepted. Rust has a complete saved language table with no eligible rivals even after compiler fallback, so its numerical ranking is unknown, not a measured failure. The existing qualitative approval applies to optimized #11310463 against C++ #11310461, with unchanged source and English-statement bindings. It is a recorded model-assisted batch review with manual adjudication of flagged or invalid outputs, not a new independent individual proof. Keep the existing unknown-rating marker; the approval does not invent a numerical rank.
