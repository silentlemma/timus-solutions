# 1273. Sleepers

[Timus 1273](https://acm.timus.ru/problem.aspx?space=1&num=1273) · difficulty 464 · dp

Original problem by Magaz Asanov (prepared by Leonid Volkov), from the Ural State University Championship, October 25, 2003.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

There are K segments, 0≤K≤100, each from (0, Y1) to (1, Y2) on the two rails x=0 and x=1. Coordinates are integers in−1000..1000. No left endpoint repeats, and no right endpoint repeats. Remove as few segments as possible so the remaining segments do not cross.

Time limit: 1 second. Memory limit: 64 MB.

## Input

First K, 0≤K≤100, then K lines Y1 Y2 with |Y1|,|Y2|≤1000. Each coordinate on the left rail is distinct; each on the right rail is distinct. Input order is arbitrary.

## Output

The least number of sleepers to remove.

## Checking

`tests/tests.json` uses exact `tokens`: one decimal integer from 0 to K, the minimum number removed. Surrounding whitespace/newlines are ignored; extra tokens or a different numeral spelling fail. Print K−LIS length, not the number kept. A kept subsequence may skip positions after sorting; it is not required to be contiguous.

## Examples

### Example 1

Input:

```
6
4 3
-5 1
8 6
-1 2
-3 4
2 5
```

Output:

```
2
```

## Solution

Since ends never coincide, two sleepers cross exactly when their left
ends and right ends come in opposite orders. Sort the sleepers by the
left end; then a set without crossings is a set whose right ends
increase, and the most sleepers to keep is the longest increasing
subsequence of the right ends. The answer is K minus its length, found
by the quadratic DP over the last kept sleeper. `O(K²)`.

Pitfalls:

- the input is not sorted by either end (test 06);
- K may be 0 (test 02);
- coordinates may be negative.

The answers were compared with trying every subset of sleepers on 119
random cases of up to 12 sleepers.

Let I be input bytes and B bounded I/O storage. Simple C++/Go/Java store K endpoint pairs and K DP lengths: O(K+B), including sorting workspace (Java object-array sorting can use O(K) temporary references). Python retains whole split input and pairs/DP/sorting workspace, Rust whole input String and vectors/stable-sort workspace: O(I+K). Quadratic time is DP work; reading adds linear byte work. Fast Java allocates K packed ints and K tails plus 256-byte input, O(K+B). Both fast Python files retain whole input and K pairs/tails, O(I+K). Fast C++/Go/Rust reserve W=100 pair/packed entries and W tails even for K=0, plus bounded buffers and sorting stack: O(W+B), not arrays that shrink to K.

## Optimized solutions

After sorting by left endpoints, replace quadratic DP by LIS tails: tails[i] is the least possible right endpoint of a strictly increasing subsequence of length i+1. Replace the first tail not smaller than the next right coordinate, or extend if none exists. Smaller tails preserve all continuations, so the occupied length is optimal. Return K minus that length; gaps between kept sorted positions are allowed. Sorting/search work is O(K log(K+1)), conceptual tails O(K); actual fixed-capacity storage is listed below. K=0 returns 0.

The accepted Rust 1.75 x 64 run takes 0.031 s versus 0.015 s for the base and uses 56 KB versus 232 KB.

### Accepted source update

The entries below use the shared [rating criteria](../../RATING_CRITERIA.md) and exact-source Accepted evidence. Earlier performance discussions describe historical runs and snapshots, not a separate current admission rule. Meaningful simple versions and earlier distinct implementations remain available.

`1273_dp_binary_search_optimized.py`. Find the insertion point of each LIS tail with bisect_left; the strict increasing-subsequence invariant and O(n log n) time are unchanged. The standalone program flushes both output streams before os._exit(0), avoiding interpreter teardown after the complete answer has been written. This changes process shutdown, not the mathematical algorithm; the simple version remains available.

Accepted #11328532 (Python 3.12 x 64): **0.078 s / 712 KB**. Archived comparison: `1273_dp.py` (Python 3.12 x 64) — 0.093 s / 392 KB (#11284283).

## Language notes

The simple files retain quadratic DP in every language. The new Go and Java versions pack two shifted coordinates into one integer: each is in 0..2000 and fits 11 bits. Sorting packed values orders the left endpoints; the right endpoint is recovered with a mask. C++ and Rust use fixed arrays bounded by K ≤ 100; Python uses bisect_left. Go uses standard handles and Rust uses bounded C-runtime I/O with a C entry point.

The current simple Go revision has Accepted #11331031, 0.031 s / 1120 KB, versus the historical #11284281 at 0.015 s / 1140 KB. This run is slower, so it is not approved as a non-regression. The unchanged optimized Go source and C++ reference remain bound to #11314678 and #11314674; optimized Go still has its exact-source 0.015 s / 260 KB result and qualitative approval for the peerless language position. The simple DP remains as a teaching version.

All six comment-only revisions now have fresh exact-source Accepted from the 160-file batch, reflected in the tables. Executable code and other meaningful comments are preserved. The five other fast source files are unchanged and retain their exact Accepted receipts.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1273_dp.cpp](1273_dp.cpp) | G++ 13.2 x64 | dp | O(K²) | AC | 0.015 s | 180 KB | 11331151 |
| [1273_dp.go](1273_dp.go) | Go 1.14 x64 | dp | O(K²) | AC | 0.031 s | 1120 KB | 11331031 |
| [1273_dp.java](1273_dp.java) | Java 1.8 | dp | O(K²) | AC | 0.156 s | 2776 KB | 11331054 |
| [1273_dp.py](1273_dp.py) | Python 3.12 x64 | dp | O(K²) | AC | 0.093 s | 484 KB | 11331084 |
| [1273_dp.rs](1273_dp.rs) | Rust 1.75 x64 | dp | O(K²) | AC | 0.031 s | 220 KB | 11331128 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1273_binary_search_sorting.cpp](1273_binary_search_sorting.cpp) | G++ 13.2 x64 | binary_search, sorting | O(K log K) | AC | 0.001 s | 116 KB | 11314674 |
| [1273_binary_search_sorting.go](1273_binary_search_sorting.go) \* | Go 1.14 x64 | binary_search, sorting | O(K log K) | AC | 0.015 s | 260 KB | 11314678 |
| [1273_binary_search_sorting.java](1273_binary_search_sorting.java) | Java 1.8 | binary_search, sorting | O(K log K) | AC | 0.109 s | 392 KB | 11314681 |
| [1273_binary_search_sorting.py](1273_binary_search_sorting.py) | Python 3.12 x64 | binary_search, sorting | O(K log K) | AC | 0.093 s | 384 KB | 11314686 |
| [1273_binary_search_sorting.rs](1273_binary_search_sorting.rs) | Rust 1.75 x64 | binary_search, sorting | O(K log K) | AC | 0.031 s | 56 KB | 11314875 |
| [1273_dp_binary_search_optimized.py](1273_dp_binary_search_optimized.py) | Python 3.12 x64 | dp, binary_search | O(K log K) time; O(K) space | AC | 0.078 s | 716 KB | 11331085 |

\* Inherited Go marker: the saved numerical reference is unknown. A separate prior qualitative review exists; this marker does not establish a numerical threshold failure.
