# 1635. Mnemonics and Palindromes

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
current starts, in that order. Otherwise appending the singleton is optimal.
The lowest set intersection bit supplies a valid predecessor.

With `w` bits per arbitrary-precision limb, Python needs
`O(n²/w+n)` limb operations. Its level masks can occupy `O(n²)` bits in
total, plus `O(n)` indices/objects: a mask's highest position determines
its storage even if it contains only one set bit. This is not the native
DP's linear-storage implementation, and `w` is not assumed to be 64.

## Optimized solutions

The new C++ file keeps the same centre-expansion DP, hence the
`_optimized` suffix. First check whether the whole string is a palindrome:
one piece is then a proven optimum, so return in `O(n)` time. Otherwise
retain the `O(n²)` worst-case DP. With `n≤4000`, counts, the `n+1` sentinel,
prefix indices and reconstructed endpoints fit unsigned 16-bit cells.
Static arrays hold the input, counts, predecessors and endpoints.
Reconstruction prints slices directly with `fwrite`, without creating
substring objects or a vector of strings; stdio replaces iostreams.
The complete program's Accepted memory is 140 KB versus the unchanged
base's 676 KB, a 79.3% reduction. Time is 0.015 s for both; no measured
speedup is claimed. Both C++ versions remain available.

## Checking

The repository uses `judging: checker`. Its checker splits whitespace, reads a nonnegative decimal count, requires that it equal the reference optimum, then checks exactly that many nonempty palindromic tokens whose concatenation is the input. It accepts a different optimal partition and does not enforce the two-line layout; programs should still follow the output format above. The checker uses the trusted reference count, rather than recomputing the optimum itself. Extra pieces, a wrong count, a nonpalindrome or a different concatenation fail.

Historical validation of the unchanged optimized C++ source (the suite then had 15 inputs):

An answer checker must validate the count, that all pieces are
palindromes and concatenate to the original string, and that the count
is minimal; different optimal partitions are allowed. The actual new C++
program passed 693 independent extra inputs: all 510 nonempty binary
strings through length eight, 180 random strings, and three length-4000
cases with proved optima 1, 2 and 4000. Small optima came from an independent
suffix-by-suffix reversal DP, not centre expansion. Large cases were one
repeated letter, alternating `ab`, and repeated `abcd` (no palindrome of
length two or three, hence none longer). It also passed all 15 repository
inputs in Docker and obtained an exact-source Accepted. These 693 are
actual C++ runs, not executions of a new Python candidate.

## Language notes

All six Accepted sources and their paired measurements remain unchanged. The C++, Go, Java and Rust teaching implementations use centre expansion and O(n) DP/reconstruction storage; C++/Java substring copies and Go/Rust slices or joined output add at most linear storage. Rust reads the entire input, adding O(I) bytes for raw input length I. Python uses line input, arbitrary-precision bitsets and reconstructed substring copies: the level masks can occupy O(n²) bits, plus O(n) objects/indices and O(I) input. Its O(n²/w+n) time counts big-integer limb operations, not constant-time unbounded integers. The optimized C++ uses arrays sized for the fixed limit 4000; its storage is O(MAX_LENGTH), and the palindrome shortcut improves that case to O(n) without changing the quadratic worst case.

The current cached audit finds a qualifying teaching version for all five families; the distinct optimized C++ also qualifies. Apply the shared [rating criteria](../../RATING_CRITERIA.md): the same policy for every family, time only strictly below 1024 KB, the documented small-cohort/tick override otherwise, and no invented rank when there are no rivals. No separate first-place requirement applies. The 79.3% memory reduction above compares two actual C++ Accepted runs; it is a historical observation, not an additional admission rule.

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
| [1635_dp_optimized.cpp](1635_dp_optimized.cpp) | G++ 13.2 x64 | dp | O(n²) | AC | 0.015 s | 140 KB | 11308417 |
