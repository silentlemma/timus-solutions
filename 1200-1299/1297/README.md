# 1297. Longest Palindrome with Leftmost Ties

[Timus 1297](https://acm.timus.ru/problem.aspx?space=1&num=1297) · difficulty 82 · strings, greedy

Original problem by Evgeny Krokhalev, from the Ninth Open Team Programming Contest for Schoolchildren, March 13, 2004.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

A line of at most 1000 Latin letters is given. Print its longest
substring that reads the same in both directions; if there are several,
print the leftmost one. Upper and lower case letters are different.

Time limit: 1 second. Memory limit: 64 MB.

## Input

The line.

## Output

The longest palindromic substring.

## Checking

Token comparison (`judging: tokens` in `tests/tests.json`). Match the
exact letters and case of the leftmost longest palindrome; surrounding
whitespace is insignificant. An empty answer contributes no tokens.

## Examples

### Example 1

Input:

```
Xnoonxabbay
```

Output:

```
noon
```

## Solution

Every palindrome has a centre: a letter for odd lengths, the gap
between two letters for even ones. A nonempty line of n letters has 2n − 1
centres; an empty line has zero. From each, expand outwards while the letters on both sides
match. The longest palindrome around a centre is what the expansion
reaches, and the shorter ones around it start further right, so they
never win.

The best palindrome is the longest one; among equals, the one with the
smallest start. `O(n²)` in the worst case (a line of one letter), only
about 500 000 comparisons for n = 1000.

Centre expansion itself uses `O(1)` index state after reading the
text. All simple implementations store the text: `O(n+B)` auxiliary
space including bounded I/O buffers B and any answer copy. C++, Java
and Python may copy the selected substring; Go and Rust can refer to
the existing text. Optimized Rust still reads the whole input into
a byte Vec, so it also uses `O(n+B)`, not constant total storage.
Optimized C++ has a fixed W=1000-byte array; optimized Java has a
W+1-byte array and 1024-byte reader: `O(W+B)` actual storage, or
`O(n+B)` if capacity scales with the input. Greedy Python retains the
input plus candidate slices and their reversed copies: `O(n+B)` peak
space, although its arithmetic index state is constant. Slice comparison
can cost `O(n)` per position, giving `O(n²)` worst-case time.

Manacher's algorithm would do it in `O(n)`, but it is not needed at
this size.

Pitfalls:

- letters are compared exactly, so `K` and `k` differ (tests 01, 04
  and 10);
- if all letters are distinct, the answer is the first letter (test 03);
  no equal neighbours rules out even-length palindromes, but odd-length
  ones such as `aba` are still possible (test 06);
- ties go to the leftmost palindrome (tests 05 and 06);
- even-length palindromes need their own centres (tests 05 and 08).

Interval dynamic programming gives an independent way to validate palindrome length, exact case and leftmost ties on small strings; exhaustive substring enumeration can cross-check that oracle. The bundled runner uses saved expected answers and its declared basic C++ reference when generated cases are selected. These independent methods are not extra checks executed by that runner.

## Optimized solutions

The C++ alternative reads letters with getchar into a fixed1000-byte array, stopping at whitespace, and writes the selected interval directly. Rust reads and writes bytes without an intermediate UTF-8 string. Both keep the same centre-expansion search and input-sized storage.

Growing the best palindrome (Python): a palindrome ending at the next letter is at most two longer than the previous best, since removing its ends leaves a palindrome ending one letter earlier. Check only candidates of lengths best+2 and best+1 ending there, comparing each slice with its reversal. Native string operations reduce Python-level loops, but slicing and comparison still give O(n^2) worst-case time and O(n) peak storage.

## Language notes

- The simple solutions read the line whole, and stray whitespace such
  as a final `\r` is dropped before the search.

The Java byte-array alternative expands around every centre and writes the chosen interval directly from its single input array.

The readable Java base qualifies and supplies both basic and fast coverage without a duplicate. Its distinct byte-array alternative is Accepted but remains starred because it misses the time target; lower memory does not waive time. Python qualifies through its separate greedy slice-based source, with the O(n^2) worst-case bound explained above. The other language families also have qualifying exact-source versions under the [shared criteria](../../RATING_CRITERIA.md).

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|------------|
| [1297_strings.cpp](1297_strings.cpp) | G++ 13.2 x64 | strings | O(n^2) | AC | 0.015 s | 348 KB | 11335782 |
| [1297_strings.go](1297_strings.go) | Go 1.14 x64 | strings | O(n^2) | AC | 0.031 s | 1044 KB | 11335787 |
| [1297_strings.java](1297_strings.java) | Java 1.8 | strings | O(n^2) | AC | 0.109 s | 416 KB | 11335790 |
| [1297_strings.py](1297_strings.py) | Python 3.12 x64 | strings | O(n^2) | AC | 0.187 s | 376 KB | 11335794 |
| [1297_strings.rs](1297_strings.rs) | Rust 1.75 x64 | strings | O(n^2) | AC | 0.031 s | 236 KB | 11335797 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|------------|
| [1297_greedy.py](1297_greedy.py) | Python 3.12 x64 | greedy | O(n^2) | AC | 0.109 s | 464 KB | 11303737 |
| [1297_strings_optimized.cpp](1297_strings_optimized.cpp) | G++ 13.2 x64 | strings | O(n^2) | AC | 0.015 s | 80 KB | 11335799 |
| [1297_strings_optimized.rs](1297_strings_optimized.rs) | Rust 1.75 x64 | strings | O(n^2) | AC | 0.015 s | 192 KB | 11335805 |
| [1297_strings_optimized.java](1297_strings_optimized.java) \* | Java 1.8 | strings | O(n^2) | AC | 0.14 s | 352 KB | 11335801 |


\* Accepted; the rating target under [RATING_CRITERIA.md](../../RATING_CRITERIA.md) is not yet met. This version may be optimized further.
