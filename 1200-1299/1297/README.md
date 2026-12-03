# 1297. Longest Palindrome with Leftmost Ties

[Timus 1297](https://acm.timus.ru/problem.aspx?space=1&num=1297) · difficulty 82 · strings, greedy

Original problem by Evgeny Krokhalev, from the Ninth Open Team Programming Contest for Schoolchildren, March 13, 2004.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

**Current comment-revision Accepted.** `1297_strings.cpp` — #11335782, 0.015 s / 348 KB; `1297_strings.go` — #11335787, 0.031 s / 1 044 KB; `1297_strings.java` — #11335790, 0.109 s / 416 KB; `1297_strings.py` — #11335794, 0.187 s / 376 KB; `1297_strings.rs` — #11335797, 0.031 s / 236 KB; `1297_strings_optimized.cpp` — #11335799, 0.015 s / 80 KB; `1297_strings_optimized.java` — #11335801, 0.14 s / 352 KB; `1297_strings_optimized.rs` — #11335805, 0.015 s / 192 KB. Executable algorithms are unchanged. Each time/memory pair belongs to that exact source-matched submission; earlier comparisons below are historical.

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

Independent interval dynamic programming verifies every stored/generated
answer, including exact case and leftmost ties. It is cross-checked
by direct substring enumeration on exhaustive small strings and 300
seeded random strings; both Python main functions also run on the host.

## Optimized solutions

**Historical measurements before the comment-only resubmission.** The optimized C++ solution reads the letters one by one with `getchar`
instead of reading a whole line, into a fixed array for the at most 1000
letters, stopping at the first whitespace. It writes the answer straight
from that array instead of building a string: 92 KB instead of 364 KB,
with the same time. The optimized Rust solution reads and writes the
letters as bytes, with no UTF-8 string in between: 0.015 s instead of
0.046 s and 208 KB instead of 244 KB. The search from every centre is
the same.

**Historical measurements before the comment-only resubmission.** **Growing the best palindrome** (Python). A palindrome ending at the
next letter is at most 2 longer than the best one so far: cut off its
ends and a palindrome remains that ends one letter earlier. So for each
letter only the two candidates of lengths best + 2 and best + 1 ending
there are checked, by comparing the slice with its reverse, which Python
does in C: 0.109 s instead of 0.171 s, although the memory grows from
452 KB to 464 KB.

## Language notes

- The simple solutions read the line whole, and stray whitespace such
  as a final `\r` is dropped before the search.

**Historical measurements before the comment-only resubmission.** Expand around each centre using a single byte array and write the chosen interval directly from it. Accepted submission 11303459 took 0.093 s and used 384 KB. The simple version took 0.125 s and used 444 KB.

The current exact-source audit qualifies the readable Java base #11335790 (0.109 s / 416 KB) by time. It therefore supplies both teaching and fast Java coverage without another copy. The byte-array Java alternative #11335801 (0.140 s / 352 KB) misses the time target and retains a star; its lower memory does not waive time. Python fast coverage comes from the distinct greedy slice-based source `1297_greedy.py` #11303737. It also has O(n²) worst-case time: at most two candidate checks per position still perform linear-time slicing and reversal. The paired measurements in the table confirm its qualification; `1297_strings.py` remains the teaching version. The other language families also have qualifying exact-source rows under the shared [criteria](../../RATING_CRITERIA.md).

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|------------|
| [1297_strings.cpp](1297_strings.cpp) | G++ 13.2 x64 | strings | O(n^2) | AC | 0.015 s | 348 KB | 11335782 |
| [1297_strings.go](1297_strings.go) | Go 1.14 x64 | strings | O(n^2) | AC | 0.031 s | 1 044 KB | 11335787 |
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
