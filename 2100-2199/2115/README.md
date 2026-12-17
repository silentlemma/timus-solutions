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

The first line contains n. The second line contains the n integer heights in
their current order.

## Output

If already monotone in either direction, print `Nothing to do here`.
Otherwise print `Yes` and, on the next line, two distinct 1-based positions
whose swap makes either order. Any valid swap is allowed. If none exists,
print `No hope`.

## Checking

The checker uses the first expected token to choose the verdict. For Nothing to do here and No hope it requires the exact token sequence. For Yes it requires exactly three tokens, Yes and two distinct 1-based positions within the sequence. It performs the swap and checks both monotone orders. Either index order and any valid pair are accepted.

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

## Language notes

Python keeps the sorting solution. The four linear implementations store O(n) heights and use O(1) search space beyond them. Go and Rust also retain I input bytes. C++ and Java use buffered reads.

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
| [2115_two_pointers_optimized.cpp](2115_two_pointers_optimized.cpp) | G++ 13.2 x64 | two_pointers | O(I+n) | AC | 0.015 s | 520 KB | 11308152 |
| [2115_two_pointers_optimized.go](2115_two_pointers_optimized.go) | Go 1.14 x64 | two_pointers | O(I+n) | AC | 0.046 s | 4052 KB | 11307992 |
| [2115_two_pointers_optimized.java](2115_two_pointers_optimized.java) | Java 1.8 | two_pointers | O(I+n) | AC | 0.125 s | 848 KB | 11307994 |
| [2115_two_pointers_optimized.rs](2115_two_pointers_optimized.rs) | Rust 1.75 x64 | two_pointers | O(I+n) | AC | 0.046 s | 2140 KB | 11307999 |
