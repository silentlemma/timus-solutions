# 1635. Minimum palindrome partition

[Timus 1635](https://acm.timus.ru/problem.aspx?space=1&num=1635) · difficulty 202 · dp

Original problem by Igor Chevdar, from the Thirteenth Ural State University Open Team Programming Championship.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

Split a string of lowercase letters into the fewest palindromes and
print their number and the pieces in order. Any optimal split is
accepted.

Time limit: 1 second. Memory limit: 64 MB.

## Input

One non-empty string of lowercase Latin letters, at most 4000 long.

## Output

Print the minimum number of palindromes on the first line. On the second line, print the nonempty pieces of any optimal partition in their original order, separated by spaces.

## Checking

The checker reads whitespace-separated tokens. The count must equal the reference minimum. It then requires exactly that many palindromes whose concatenation equals the input. Any optimal partition works. Follow the specified two-line layout even though the checker ignores line breaks.

## Examples

### Example 1

Input:

```
aab
```

Output:

```
2
aa b
```

### Example 2

Input:

```
abbaxyz
```

Output:

```
4
abba x y z
```

### Example 3

Input:

```
abacdc
```

Output:

```
2
aba cdc
```

## Solution

Let `d[j]` be the minimum pieces for the first `j` letters, with
`d[0]=0`. Every palindrome `s[l..r]` gives the transition
`d[r+1] = min(d[r+1], d[l]+1)`. Remember its start `l` to reconstruct
an optimal partition backwards; reverse the recovered pieces for output.
Every partition has a last palindrome, so these transitions are complete.

The C++, Go, Java and Rust bases enumerate odd and even palindromes by
expanding the `2n−1` centres in increasing order. The dependency is safe:
every piece ending before `l` has its centre strictly before `l`, whereas
the current palindrome's centre is at least `l`. Thus `d[l]` is already
final when used. Enumeration costs `O(n²)` worst-case time and `O(n)`
storage, including reconstruction. No quadratic palindrome matrix is needed.

The existing Python base instead stores palindrome starts as integer
bitsets. At right endpoint `i`, shift the previous starts right by one,
intersect with the positions of `s[i]`, then add the singleton `i` and,
when the last two letters match, the length-two start `i−1`. This is exactly
the inside-palindrome recurrence, with both short bases supplied.

Appending one letter changes the minimum by at most one. The upper bound
comes from a singleton. For the lower bound, remove the last letter of an
optimal final palindrome: its remaining prefix is a first letter followed
by its palindromic interior, at most two pieces instead of one. Therefore
`d[i+1]` is one of `d[i]−1,d[i],d[i]+1`. A bitset `level[v]` stores earlier
prefix positions with minimum `v`; test levels `d[i]−2,d[i]−1` against the
current starts, in that order. If both intersections are empty, use the
singleton with predecessor `i`. Otherwise the lowest set bit of the
first nonempty intersection gives the chosen predecessor.

With `w` bits per arbitrary-precision limb, Python needs
`O(n²/w+n)` limb operations. Its level masks can occupy `O(n²)` bits in
total, plus `O(n)` indices/objects: a mask's highest position determines
its storage even if it contains only one set bit. This is not the native
DP's linear-storage implementation, and `w` is not assumed to be 64.

## Optimized solutions

The compact C++ version checks the entire string first. A palindrome needs just one piece, so that case takes O(n) time. Otherwise the worst case stays quadratic. Counts, indices and even the sentinel n+1 fit in 16 bits. Fixed arrays sized for 4000 characters replace dynamic storage, and fwrite prints slices directly. The recorded time is unchanged and measured memory is lower.

## Language notes

The native versions reconstruct at most n pieces with a total of n characters. Python spends extra space on the level masks to test many starts in parallel.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1635_dp.cpp](1635_dp.cpp) | G++ 13.2 x64 | dp | O(n²) | AC | 0.015 s | 676 KB | 11288441 |
| [1635_dp.go](1635_dp.go) | Go 1.14 x64 | dp | O(n²) | AC | 0.046 s | 1456 KB | 11288442 |
| [1635_dp.java](1635_dp.java) | Java 1.8 | dp | O(n²) | AC | 0.125 s | 796 KB | 11288444 |
| [1635_dp.py](1635_dp.py) | Python 3.12 x64 | dp | O(n²/w + n) | AC | 0.093 s | 2064 KB | 11288443 |
| [1635_dp.rs](1635_dp.rs) | Rust 1.75 x64 | dp | O(n²) | AC | 0.062 s | 304 KB | 11288445 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1635_dp_optimized.cpp](1635_dp_optimized.cpp) | G++ 13.2 x64 | dp | O(n²) | AC | 0.015 s | 144 KB | 11341596 |
