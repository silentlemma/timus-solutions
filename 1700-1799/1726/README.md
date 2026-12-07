# 1726. Visits

[Timus 1726](https://acm.timus.ru/problem.aspx?space=1&num=1726) · difficulty 120 · sorting

Original problem by Denis Dublennykh, from the Ural Regional Team Programming Contest 2009.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

Time limit: 1.0 second. Memory limit: 64 MB.

The n members of a committee live at street crossings of a grid city
and walk to each other along the streets by shortest paths. Everyone
visits everyone equally often. Find the average walking distance,
rounded down.

## Input

The first line is integer n, 2≤n≤100000. Each of the next n lines contains two integer coordinates x,y with 1≤x,y≤1000000. Indices identify distinct members, not necessarily distinct houses: repeated x, y or complete coordinate pairs are allowed.

## Output

The average distance between two members' houses, rounded down.

## Checking

The manifest compares tokens exactly: one nonnegative decimal integer for the floor of the average, without floating-point tolerance. Surrounding whitespace and a final newline are ignored; extra tokens or a different spelling such as a plus sign, leading zero or decimal fraction fail. Sum both coordinate contributions before dividing by n(n−1)/2. The expectation is over distinct members; using ordered visits doubles both sum and denominator and gives the same mean.

## Examples

### Example 1

Input:

```
4
1 1
1 1
4 1
1 5
```

Output:

```
3
```

## Solution

A shortest walk along the streets has length |dx| + |dy|, so the sum
over all pairs splits into the sum of |x_i − x_j| and the sum of
|y_i − y_j|. Sort the x values: the i-th one (from 0) is at least each
of the i before it, so it adds i·x_i minus their sum, which a running
total keeps. The same goes for y. The average over the n(n − 1)/2
pairs is that sum divided by the number of pairs, rounded down.
`O(n log n)`.

Our example has six pair distances 0,3,4,3,4,7: total 21, floor(21/6)=3. Two members share a house, so sorted coordinates are nondecreasing, not necessarily strictly increasing.

Pitfalls:

- the sum reaches about 5·10¹⁵ when half of the houses stand in each of
  two far corners, so it needs 64 bits;
- comparing all pairs directly takes about 5·10⁹ steps, far too many.

For duplicates, i·a[i]−prefix is still nonnegative, possibly zero. The exact maximum sum is 2·floor(n²/4)·999999≤4999995000000000, below signed 64-bit range; n(n−1)/2≤4999950000 also needs 64 bits before multiplication. A single coordinate fits 32 bits; the maximum average is 1999998. Python weighted terms may be negative individually, but use arbitrary-precision integers and cancel in the final sum.

All implementations retain O(n) coordinate data. C++/Go/Rust teaching store two 64-bit arrays, about16n payload bytes, plus sorting stack; Python teaching retains split input tokens, two integer lists and a sorted copy. Rust teaching retains its entire input String, giving O(I+n) total storage with physical input size I. Python whole-input peak is likewise O(I+n), with object overhead. Python sorting can use O(n) temporary pointer storage. Java keeps two long arrays; Java 8 primitive dual-pivot sorting has typical O(n log n) time but a conservative O(n²) worst case, and may use O(n) workspace for merging detected runs. The Java table now distinguishes typical and worst case. Other table O(n log n) bounds include their sort; parsing adds O(I). None of these payload bounds predicts judge RSS.

Compact C++ preallocates two100000-element int arrays (800000-byte payload even for n=2), plus4096 input bytes and sorting stack. Compact Go still stores two int64 arrays (16n bytes), with a65536-byte reader; its measured saving is not a coordinate-width change. Compact Rust variants store two32-bit vectors (8n bytes) plus4096 input bytes; native parsing also has256 output bytes. Compact Python retains two array('i') coordinate arrays (8n bytes on the pinned environment), but sorted(array) materializes a list of boxed integers and sorting scratch, so it still needs O(n) extra memory. Its readlines65536 size hint returns whole lines, not an exact hard byte cap; parsing retains a batch of lines/tokens/integers and slice temporaries. The batch is released before sorting. map(mul) and sum iterate in CPython C code while still creating/operating on Python integer objects; this is not machine-integer vectorization.

## Optimized solutions

Optimized C++ stores coordinates in static int arrays rather than long long vectors; the stated coordinate bound fits int, while distance sums remain long long. It parses up to 2n coordinates from 4 KiB fread blocks. The readable version performs one scanf call per coordinate pair, rather than one call per individual coordinate.

Optimized Go reads n and then 2n coordinates, at most 200000 coordinates, with a manual decimal parser over a 64 KiB buffered reader instead of fmt.Fscan. It keeps the same sorting and weighted-sum formula, avoiding general-purpose formatted parsing.

The optimized Python solution reads the lines in batches of about 64 KB
into arrays of 32-bit integers, which hold the coordinates since they
are at most 10⁶, instead of keeping every token of the input as a byte
string and two lists of Python integers. It also computes each sum
without a Python loop: in sorted order the `i`-th of `n` values (from 0)
is at least the `i` before it and at most the `n − 1 − i` after it, so
it enters the sum with weight `2i − (n − 1)`, and `sum(map(mul, …))`
over the sorted values and a `range` of weights runs entirely in C:
{optimized Python implementation}.

The optimized Rust solution parses the numbers by hand from 4 KB blocks
instead of reading the whole input into a string, and keeps the
coordinates as `u32`, which holds them since they are at most 10⁶,
instead of `i64`; the sums are taken in `u64`:
{optimized Rust implementation}.

optimized Rust implementation. Store bounded coordinates in 32-bit integers and retain 64-bit accumulated distance sums. The sorted-coordinate distance formula is unchanged. Use native bounded input and complete native output writes, with binary Windows descriptors and a C entry. NativeNumbers skips ASCII whitespace, ignores line boundaries and yields integer tokens directly from bounded byte blocks; it retains no complete lines. Convert complete digit runs within the current input block, keeping the cursor local until a token or block boundary. Negative accumulation handles the full signed minimum and removes a sign branch or byte-reader call per digit; EOF and optional signs are preserved.

## Language notes

Use the shared [rating criteria](../../RATING_CRITERIA.md) and source-matched evidence in the solution tables. One qualifying implementation covers a language; readable teaching versions and distinct optional alternatives remain. Reference comparisons and the memory waiver follow the shared policy.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1726_sorting.cpp](1726_sorting.cpp) | G++ 13.2 x64 | sorting | O(n log n) | AC | 0.125 s | 1748 KB | 11333867 |
| [1726_sorting.go](1726_sorting.go) | Go 1.14 x64 | sorting | O(n log n) | AC | 0.156 s | 4444 KB | 11333029 |
| [1726_sorting.java](1726_sorting.java) | Java 1.8 | sorting | O(n log n) typical; O(n²) worst | AC | 0.156 s | 2092 KB | 11333870 |
| [1726_sorting.py](1726_sorting.py) | Python 3.12 x64 | sorting | O(n log n) | AC | 0.187 s | 20984 KB | 11333476 |
| [1726_sorting.rs](1726_sorting.rs) | Rust 1.75 x64 | sorting | O(n log n) | AC | 0.015 s | 4724 KB | 11333944 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1726_sorting_optimized.cpp](1726_sorting_optimized.cpp) | G++ 13.2 x64 | sorting | O(n log n) | AC | 0.031 s | 876 KB | 11333868 |
| [1726_sorting_optimized.go](1726_sorting_optimized.go) | Go 1.14 x64 | sorting | O(n log n) | AC | 0.046 s | 2724 KB | 11333030 |
| [1726_sorting_optimized.py](1726_sorting_optimized.py) | Python 3.12 x64 | sorting | O(n log n) | AC | 0.187 s | 6100 KB | 11304360 |
| [1726_sorting_optimized.rs](1726_sorting_optimized.rs) | Rust 1.75 x64 | sorting | O(n log n) | AC | 0.015 s | 984 KB | 11333946 |
| [1726_parsing_optimized.rs](1726_parsing_optimized.rs) \* | Rust 1.75 x64 | parsing | O(n log n) | AC | 0.046 s | 872 KB | 11334005 |

\* This Accepted version does not meet the current rating target and can be improved.
