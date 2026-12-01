# 2115. Sort a line with at most one swap

[Timus 2115](https://acm.timus.ru/problem.aspx?space=1&num=2115) · difficulty 228 · sorting

Original problem by Ivan Smirnov, from the University Academic School Olympiad in Informatics 2019.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

Given a sequence of `1≤n≤100000` heights `0≤a[i]≤10⁹`, determine
whether it is already nondecreasing or nonincreasing. Otherwise, find one
swap of two distinct positions that makes either order, or prove that
one swap is insufficient. Equal heights are allowed. Time limit: 1 second.
Memory limit: 256 MB.

## Input

The first line contains n. The second line contains the n heights in
their current order.

## Output

If already monotone in either direction, print `Nothing to do here`.
Otherwise print `Yes` and, on the next line, two distinct 1-based positions
whose swap makes either order. Any valid swap is allowed. If none exists,
print `No hope`.

## Checking

The custom checker splits output into case-sensitive whitespace-separated tokens. For `Nothing to do here` and `No hope`, the token sequence must match the required verdict. For `Yes`, it requires exactly three tokens:Yes and two decimal distinct 1-based indices in 1..n. It applies that swap and checks the complete result against either monotone order. Indices may be reversed and a different valid swap is accepted; the displayed example is only one answer. Input/expected verdicts are independently checked, rather than trusting an arbitrary reference swap.

## Examples

### Example 1

Input:

```
5
9 9 4 1 1
```

Output:

```
Nothing to do here
```

### Example 2

Input:

```
6
0 3 1 3 4 9
```

Output:

```
Yes
2 3
```

## Solution

The simple versions sort a copy to obtain the nondecreasing target;
its reverse is the nonincreasing target. If the input equals either,
it already needs no change. Otherwise, for each target collect mismatching
positions. A swap changes only two positions, so there must be exactly
two mismatches i,j and their values must cross-match the target:
`a[i]=target[j]` and `a[j]=target[i]`. These conditions are also sufficient,
because the other positions already agree. Trying both targets is complete.

With I input bytes, C++/Go/Python/Rust sorting versions take O(I+n*log(n+1)) time and O(n) array storage, plus any retained input. Java 8 primitive long[] sorting uses dual-pivot quicksort: use the conservative O(I+n²) worst-case bound, not a universal O(n log n) promise; balanced cases take O(n log n). The [Java 8 implementation note](https://docs.oracle.com/javase/8/docs/api/java/util/Arrays.html#sort-long:A-) does not state a universal worst-case guarantee. The pinned OpenJDK 8 u 504 bytecode was also checked: its long[] path recursively partitions without a heap/depth fallback. Its target arrays, possible merge workspace and recursion are covered by O(n) space. This qualification does not affect the linear Java source.

## Optimized solutions

The `two_pointers` files remove sorting and target copies. Consider
nondecreasing order first. Find the first inversion `a[p]>a[p+1]`, then
move p left across its equal-value run to get l. Find the last inversion
`a[q-1]>a[q]`, then move q right across its equal-value run to get r.
Swap l,r and validate the complete order. If this direction fails, restore
the input and do the same for nonincreasing order by comparing
`direction*a[i]`, with direction −1. Values stay in `[-10⁹,10⁹]`, within
signed 32-bit range. An initially monotone input returns the required
no-change phrase before considering a swap.

Why are these endpoints necessary? If swapping i<j fixes an increasing
order, the original values there are H>L. Every unchanged middle value
lies between L and H. The first inversion is at the right end of the
H-run starting at i; that run cannot extend before i, since the preceding
unchanged value would then exceed the final L. Thus extending left from
the first inversion recovers i. Symmetrically, the last inversion is at
the left end of the L-run ending at j; it cannot extend after j because
the final H would then exceed its successor. Extending right recovers j.
Therefore any possible swap must be the one tested. Full validation
proves sufficiency; failure in both directions proves impossibility.
Equal-run expansion is essential, for example for `1,2,2,1`.

There are only a constant number of full scans: `O(n)` time and `O(1)`
search state beyond the stored sequence. The sequence uses `O(n)` cells;
Go and Rust also retain the full input, and Python's line splitting can
temporarily retain a whole long line of tokens. Total input storage must
be counted, not called constant. C++ uses buffered byte parsing and one
32-bit vector; Java uses one int array; Python uses `array('i')` instead
of boxed integer lists. No sorted or reversed target is built.

Current paired Accepted observations remain unchanged: C++0.109→0.015 s and 2532→520 KB; Go 0.140→0.046 s and 5696→4052 KB; Java 0.140→0.125 s and 3644→848 KB; Rust 0.062→0.046 s and 3504→2140 KB; Python 0.140→0.203 s and 15740→8564 KB. These observations describe time/memory tradeoffs, not admission by a 30% reduction or by whichever metric improved. In particular, the linear Python source is slower in these runs; its smaller memory alone does NOT meet the current shared criterion.

Shared [rating criteria](../../RATING_CRITERIA.md):ordinary top 10 OR top 15%, tied ranks/upward-rounded percentages; EXACT-compiler 1–10 foreign rivals REPLACE ranks with reference 1/2/3,15% slack and at least one timer tick. Our memory<1024 KB waives memory, otherwise BOTH metrics. Exclude our author and foreign times below 0.015 s BEFORE cohort selection; floor only our faster times. No separate first-place,30%-improvement or ID/date requirement. C++linear 520 KBuses time only,1/74; Java linear 848 KBtime only,1/25. Go has ONE exact 1.14 rival#10538001 at 0.093 s/7724 KB:limits 0.109 s/8882.60 KB. Linear 0.046 s/4052 KBpasses BOTH; sorting 0.140 s/5696 KBfails time. This is an actual comparison, not no-rival formal coverage.

## Language notes

These are distinct algorithms:the `sorting` teaching versions and `two_pointers` linear versions remain side by side. The endpoint necessity/sufficiency proof above applies in both directions, including equal runs; successful sorting is checked over the WHOLE array, and a failed trial restores the input. All heights 0..10⁹and their direction-negated values fit signed 32 bits; Java StreamTokenizer inputs are at most 10⁹and exactly representable as double BEFORE casting to long. C++/Java linear parsers use 4096-byte buffers. Go/Rust linear versions retain all input, O(I+n) live storage; Python linear uses array('i') but may temporarily retain one full split line, O(W+n), W=maximum line bytes. The simple Python/Rust versions also retain full input, O(I+n); C++/Go/Java sorting keep O(n) arrays and bounded input buffering. All linear versions take O(I+n) time. Extra scan state is O(1), while total stored input/array space is explicitly counted. For own examples, repeated descending 9,9,4,1,1 already needs no swap;0,3,1,3,4,9 is fixed by 2↔3, producing 0,1,3,3,4,9.

Rust has no current 1.75 rivals, but FIVE old 1.25/1.45/1.58 rivals. Explicit all-version fallback uses ordinary ranks, not exact small-cohort caps:linear 3/6 time and 2/6 memory pass BOTH; sorting 5/6 and 5/6 also passes. Python current family has 31 rivals including 13 exactCPython 3.12:linear time 25/32 FAILS while memory 1/32 passes, so its below-target star stays. Qualifying sorting Python time 3/32 and memory 5/32 passes BOTH and supplies fast-set coverage without a duplicate file. Simple C++sorting 43/74 time 42/74 memory remains teaching. Java sorting 1/25 time 2/25 memory passes BOTH. No qualitative/manual approval is needed. All ten current files have their own verified Accepted evidence; no source bytes or metric pairs are changed here.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [2115_sorting.cpp](2115_sorting.cpp) | G++ 13.2 x64 | sorting | O(I+n*log(n+1)) | AC | 0.109 s | 2532 KB | 11308132 |
| [2115_sorting.go](2115_sorting.go) | Go 1.14 x64 | sorting | O(I+n*log(n+1)) | AC | 0.140 s | 5696 KB | 11294785 |
| [2115_sorting.java](2115_sorting.java) | Java 1.8 | sorting | O(I+n²) | AC | 0.140 s | 3644 KB | 11308139 |
| [2115_sorting.py](2115_sorting.py) | Python 3.12 x64 | sorting | O(I+n*log(n+1)) | AC | 0.140 s | 15740 KB | 11294788 |
| [2115_sorting.rs](2115_sorting.rs) | Rust 1.75 x64 | sorting | O(I+n*log(n+1)) | AC | 0.062 s | 3504 KB | 11308149 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [2115_two_pointers.cpp](2115_two_pointers.cpp) | G++ 13.2 x64 | two_pointers | O(I+n) | AC | 0.015 s | 520 KB | 11308152 |
| [2115_two_pointers.go](2115_two_pointers.go) | Go 1.14 x64 | two_pointers | O(I+n) | AC | 0.046 s | 4052 KB | 11307992 |
| [2115_two_pointers.java](2115_two_pointers.java) | Java 1.8 | two_pointers | O(I+n) | AC | 0.125 s | 848 KB | 11307994 |
| [2115_two_pointers.py](2115_two_pointers.py) \* | Python 3.12 x64 | two_pointers | O(I+n) | AC | 0.203 s | 8564 KB | 11308151 |
| [2115_two_pointers.rs](2115_two_pointers.rs) | Rust 1.75 x64 | two_pointers | O(I+n) | AC | 0.046 s | 2140 KB | 11307999 |

\* Accepted; the rating target is not yet met. This version may be optimized further.
