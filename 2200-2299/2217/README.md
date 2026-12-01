# 2217. Reaching a palindrome by sorting substrings of a binary string

[Timus 2217](https://acm.timus.ru/problem.aspx?space=1&num=2217) · difficulty 549 · prefix_sums

Original problem by Timofey Imaev, from the ICPC Ural Regional Contest qualifier 2025.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

A binary string S of length N may have any of its substrings sorted
into non-decreasing order, any number of times. Can it become a
palindrome? The limits are 1 second and 256 MB.

## Input

Two lines: integer N,1≤N≤100000, then a string S of exactly N characters, each 0 or1. One operation chooses a NONEMPTY contiguous substring with1≤l≤r≤N and sorts its characters in nondecreasing order. Any number of operations, INCLUDING ZERO, is allowed. In particular N=1 and strings already palindromic answer YES.

## Output

YES or NO.

## Checking

The manifest uses exact comparison: run_tests.py compares whole output strings after rstrip() on both sides. Only trailing whitespace is ignored. Output exactly uppercase YES or NO; leading whitespace, other capitalization and extra tokens are not normalized.

## Examples

### Example 1

Input:

```
6
110000
```

Output:

```
YES
```

### Example 2

Input:

```
5
10101
```

Output:

```
YES
```

### Example 3

Input:

```
4
0011
```

Output:

```
NO
```

## Solution

Sorting a substring only moves zeros to the left, and it can be done
one adjacent swap "10" → "01" at a time. So a string T with the same
counts is reachable exactly when every prefix of T has at least as many
zeros as the same prefix of S.

A palindrome has as many zeros in its first k characters as in its last
k. For a reachable palindrome P, the first k characters of P hold at
least as many zeros as those of S, and the last k at most as many as
those of S, since zeros only leave the end. So for every k up to N / 2:

zeros in the last k characters of S ≥ zeros in the first k characters.

Also, for even N the zeros pair up, so their count must be even; for
odd N the middle character takes care of the parity. These two
conditions are also sufficient. Let Z be the total zero count,
m = floor(N / 2), h = floor(Z / 2), and A(k), B(k) the zero counts in
the first and last k characters of S. The conditions imply A(k) ≤ h
for k ≤ m and B(m) ≥ h. Choose the first half of P to have
Q(k) = min(B(k), h) zeros in each prefix of length k. This count starts
at zero, increases by at most one per character, and ends at h. Mirror
this half and, for odd N, use a zero in the center exactly when Z is odd.
Since A(k) ≤ Q(k) ≤ B(k), the reachability bounds hold for both halves,
so this palindrome is reachable.

One scan from both ends keeps the running difference of the two zero
counts and fails when it turns negative.

Pitfall (test 12): pairing alone does not determine a reachable target.
For S = "1001", the answer is YES because S is already a palindrome,
but "0110", with zeros placed as far left as pairing permits, is
unreachable: its first three characters contain fewer zeros than the first three of S.

With I input bytes, complete time O(I+N). The parity count and two-ended scan use only O(1) additional counters, but every program retains its N-character input, so whole-program auxiliary storage is not O(1). C++ stores a string; Go stores a string read through bufio.Reader/fmt.Fscan; Java reads the TWO lines through BufferedReader/InputStreamReader and stores a String, counting zeroes before scanning. Rust retains a complete input String and borrows the token bytes; Python retains the complete read().split() data and the binary bytes token. Thus C++/Go/Java use O(N) plus bounded readers, Python/Rust O(I+N) including arbitrary input padding. No arrays of all prefix counts or simulation of sorting operations are built. Counts≤100000 and balance magnitude≤50000 fit signed32-bit values.

Own example1:110000 can reach100001 by sorting its suffix positions2…6, so YES. Example2:10101 is already a palindrome, so zero operations give YES. Example3:0011 has even symbol counts, but zeros can never move right; both possible two-zero palindromes0110 and1001 require such a move, so NO. This tests reachability separately from parity.

## Language notes

All five unchanged Accepted sources serve as both simple and fast versions; no duplicate optimized files are needed. Every source binding is the existing verified Accepted archive, not a newly invented exact submission receipt. The paired IDs/compilers/time/memory remain unchanged.

The shared [rating criteria](../../RATING_CRITERIA.md) govern BOTH admission and the rating target. Ordinary top10 OR top15% uses shared ties/rounded-up percentages. For1–10 eligible rivals on the EXACT compiler, the first/second/third reference REPLACES ranks, allowing15% and at least one displayed timer tick. Our memory<1024KB is excluded; otherwise BOTH metrics apply. Exclude our author and foreign times<0.015s before choosing cohorts; floor only our faster times. There is no separate first-place, language-specific target,30%-gain or absent-rival shortcut.

C++436KB passes TIME1/45. Go has ONE exact1.14 reference#11235386:limits0.109s/2249.40KB; ours0.031s/1552KB passes BOTH. Java has THREE exact1.8 rivals, THIRD#11172752:time limit0.14375s; ours0.109s/996KB passes TIME only. Python has FIVE exactCPython3.12 rivals (plus4 currentPyPy), THIRD#11277619:effective limit0.109s; ours0.093s/388KB passes TIME only. Rust has TWO exact1.75 rivals, SECOND#11163214:effective limit0.046s; ours0.031s/244KB passes TIME only. Therefore the old Rust star and obsolete footnote are removed consistently from all four write-ups. This is a saved-cache comparison, not a live rank.

## Solutions

The existing five source files cover both roles under the shared criteria; their historical Accepted observations are preserved.

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [2217_prefix_sums.cpp](2217_prefix_sums.cpp) | G++ 13.2 x64 | prefix_sums | O(I+N) | AC | 0.015 s | 436 KB | 11295832 |
| [2217_prefix_sums.go](2217_prefix_sums.go) | Go 1.14 x64 | prefix_sums | O(I+N) | AC | 0.031 s | 1552 KB | 11295835 |
| [2217_prefix_sums.java](2217_prefix_sums.java) | Java 1.8 | prefix_sums | O(I+N) | AC | 0.109 s | 996 KB | 11295838 |
| [2217_prefix_sums.py](2217_prefix_sums.py) | Python 3.12 x64 | prefix_sums | O(I+N) | AC | 0.093 s | 388 KB | 11295836 |
| [2217_prefix_sums.rs](2217_prefix_sums.rs) | Rust 1.75 x64 | prefix_sums | O(I+N) | AC | 0.031 s | 244 KB | 11295841 |
