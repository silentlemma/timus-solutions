# 1326. Bottle Taps

[Timus 1326](https://acm.timus.ru/problem.aspx?space=1&num=1326) · difficulty 391 · bitmask

Original problem: idea by Evgeny Kobzev, prepared by Pavel Atnashev and Alexander Mironenko, from the Eighth Ural Team Student Programming Championship, Yekaterinburg, March 11–16, 2004.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

A collector misses N ≤ 20 bottle caps. Each can be bought alone for its
own price, and there are M ≤ 100 offers of sets of caps, each with one
price for the whole set. All prices are positive and at most 1000. Find
the least money that buys every cap of a given list.

Time limit: 3 seconds. Memory limit: 64 MB.

## Input

N, 1 ≤ N ≤ 20, and N individual prices; then M, 0 ≤ M ≤ 100,
and M bundle descriptions: price, number of caps and that many IDs.
Every ID is in 1..N and no ID repeats within a bundle. All prices are
positive and at most 1000. Finally K, 0 ≤ K ≤ N, and the wanted IDs;
extras are allowed when buying a bundle, and K=0 costs zero.

## Output

The least total price.

## Checking

Token comparison (`judging: tokens` in `tests/tests.json`): one minimum
total-cost integer, with surrounding whitespace ignored. Nothing
wanted gives 0; no purchase list needs to be printed.

## Examples

### Example 1

Input:

```
4
8
9
10
11
2
12 2 1 2
8 3 2 3 4
3 1 3 4
```

Output:

```
16
```

## Solution

Only the wanted caps matter, so they get the bits of a mask of at most
20 bits, and every offer, a single cap or a set, becomes a price and the
mask of the wanted caps it holds. Let cheapest[s] be the least money
that buys at least the caps of s. Some bought offer has to hold the
lowest cap of s, and after it only the caps of s outside that offer are
left:

cheapest[s] = min over offers o holding the lowest cap of s of
price(o) + cheapest[s without the caps of o].

The remaining set is a smaller number, so going through s in increasing
order works, and cheapest[full set] is the answer. An offer is never
needed twice: the rest no longer holds any of its caps.
`O(2^K · (N + M))` for K wanted caps.

Pitfalls:

- a set may be cheaper than buying even one of its caps alone, and it
  may hold caps that are not wanted (tests 03 and 04);
- the list of wanted caps can be empty, and the answer is then 0
  (test 02);
- there may be no sets at all (test 05).

An independent forward 0/1 offer-selection DP covers masks of all
N caps, processes every offer once and minimizes over supersets of
the wanted mask; it does not use lowest-missing-bit transitions or
dominance pruning. On 400 seeded small cases it agrees with complete
offer-subset enumeration and the actual Python main. Full fixed and
generated costs, including N=20 and M=100, are checked independently.

## Optimized solutions

Go and Rust intersect every offer with the wanted caps and discard an offer if another covers a superset for at most the same price. Identical offers retain one representative. Assign the low bits to caps with fewer remaining offers, because the lowest missing bit determines the transition list. Buying the wanted caps separately bounds every optimum by 20,000, so the dynamic programming table uses 16-bit costs.

The saved ordinary comparison admits C++ (time/memory 2/76) and Java
(1/13 for both) through top ten. Python is different: exact PyPy 3.10
Accepted #11284978 `0.296 s / 11124 KB` has three exact-version rivals.
The selected third reference sets limits `1.32940 s / 21238.20 KB`,
and both metrics pass. This small-cohort rule replaces rank tests;
rank 1/4 is descriptive, not its admission basis. Reuse meaningful
bases without identical copies; see [criteria](../../RATING_CRITERIA.md).

## Language notes

These notes describe the simple implementations.

Python's pruning compares actual wanted-cap masks, not cardinality.
After intersection with the wanted set, equal masks keep the cheapest
price. A remaining mask S is discarded only if a different mask T
contains S (`T & S == S`) and costs no more. Equal-sized different
sets cannot replace one another. In the own example, the 8-cost
individual cap 1 must survive beside the 8-cost two-wanted-cap bundle:
that bundle does not contain cap 1. Frequency ordering puts caps
contained in fewer original offers on low bits. The actual accepted
Python runtime is PyPy 3.10; its recorded time is 0.296 s, not a
portable prediction from an old CPython experiment.

Let L=N+M, K be wanted caps, I input bytes and B bounded I/O storage.
Simple C++/Go/Java/Rust construct masks and transition lists in
`O(LN+KL)` time, then use the `O(2^K L)` DP above. Python scans cap
lists for each frequency key (`O(KLN)`), builds projected masks
(`O(LN)`), removes dominated masks (`O(L²)`) and builds transitions;
its total bound is `O((K+1)NL+L²+2^K L)`, plus input-byte work.
Optimized Go/Rust's pairwise mask pruning and ordering are covered by
`O(L²+2^K L)` after reading; the exponential term also covers cap
ordering/remapping. No Python preprocessing is silently omitted.

The DP stores `2^K` costs, transition lists up to KL entries, original
offers and cap mappings. Streaming simple C++/Go/Java and optimized Go
use `O(2^K+KL+L+N+B)` auxiliary space. Rust versions retain input I.
Python additionally retains parsed input and original cap lists:
`O(I+LN+KL+2^K+B)`. Singles bound every optimum by 20000; even a
candidate price+DP is at most 21000, so optimized 16-bit sums are safe.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1326_bitmask.cpp](1326_bitmask.cpp) | G++ 13.2 x64 | bitmask | O(LN + 2^K L) | AC | 0.078 s | 3884 KB | 11284976 |
| [1326_bitmask.go](1326_bitmask.go) | Go 1.14 x64 | bitmask | O(LN + 2^K L) | AC | 0.125 s | 10076 KB | 11284977 |
| [1326_bitmask.java](1326_bitmask.java) | Java 1.8 | bitmask | O(LN + 2^K L) | AC | 0.218 s | 4428 KB | 11284979 |
| [1326_bitmask.py](1326_bitmask.py) | PyPy 3.10 x64 | bitmask | O((K+1)NL + L^2 + 2^K L) | AC | 0.296 s | 11124 KB | 11284978 |
| [1326_bitmask.rs](1326_bitmask.rs) | Rust 1.75 x64 | bitmask | O(LN + 2^K L) | AC | 0.078 s | 8308 KB | 11284980 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1326_bitmask_optimized.go](1326_bitmask_optimized.go) | Go 1.14 x64 | bitmask | O((N + M)^2 + 2^K·(N + M)) | AC | 0.062 s | 3140 KB | 11310415 |
| [1326_bitmask_optimized.rs](1326_bitmask_optimized.rs) | Rust 1.75 x64 | bitmask | O((N + M)^2 + 2^K·(N + M)) | AC | 0.078 s | 2188 KB | 11310414 |
