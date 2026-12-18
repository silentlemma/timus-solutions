# 1322. Reconstructing a String from Sorted Rotations

[Timus 1322](https://acm.timus.ru/problem.aspx?space=1&num=1322) · difficulty 179 · strings

Original problem: idea by Alexander Klepinin, prepared by Alexander Klepinin and Stanislav Vasiliev, from the Eighth Ural Team Student Programming Championship, Yekaterinburg, March 11–16, 2004.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

An encoder takes a text of up to 100 000 characters, writes all its
cyclic rotations, sorts them and outputs the last column of the sorted
table together with the number K of the row that holds the original
text. Given K and the last column, recover the text. The characters are
letters and the underscore, ordered as A to Z, then `_`, then a to z.

Time limit: 0.25 seconds. Memory limit: 64 MB.

## Input

Integer K on the first line and a last-column string of length n on
the second, 1 ≤ K ≤ n ≤ 100000. Rows are numbered from 1 in increasing
lexicographic order. The input is guaranteed to be a valid output of
the described encoder; for equal periodic rows any matching row may
identify the same original text.

## Output

The original text.

## Checking

Token comparison (`judging: tokens` in `tests/tests.json`): exactly
one decoded message token, preserving case and underscores. The
requested output is one line; surrounding whitespace is insignificant.

## Examples

### Example 1

Input:

```
2
_toCocCa
```

Output:

```
Coco_Cat
```

## Solution

In the Burrows–Wheeler table, moving the last character c to the front preserves the relative lexicographic order within the group ending in c. Thus the j-th occurrence of c in the last column corresponds to the j-th in the first. Stable sorting of last-column indices constructs the inverse mapping. For zero-based row r, order[r] is a row whose text equals row r shifted one place left.

Start at K−1. Move to order[r] and emit the last character of that row. This is the first character before the shift. Repeating n times recovers the original message. Equal rotations are interchangeable, so even if a periodic message returns to the start early, emit exactly n characters. ASCII places the underscore between the two letter ranges.

## Optimized solutions

C++ and Java pack a row index and its character in a 32-bit entry. A row below 100000 needs 17 bits and ASCII takes seven. One lookup supplies both fields, and output is streamed. C++ reserves column and order arrays for the maximum length, Java a fixed column and n packed entries. Rust reads buffered tokens through a native entry point, retains the full last column, u32 indices and decoded bytes, then flushes output. C++ saves memory at equal time after applying the 0.015 s comparison floor. Rust improves both measurements. Java saves memory at the same time.

## Language notes

Python uses stable comparison sorting in O(n log(n+1)) worst-case time. Other versions use O(n+128) counting sort. Add O(I+n) for I input bytes and output. Dynamic storage is linear plus retained input, including full input in Python and basic Rust and Java. With capacity C = 100000 the compact C++ and Java arrays use O(C+128) and O(C+n+128) space respectively. The tests reconstruct the full rotation table for small fixtures and check every tied row.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1322_strings.cpp](1322_strings.cpp) | G++ 13.2 x64 | strings | O(n) | AC | 0.015 s | 1036 KB | 11284953 |
| [1322_strings.go](1322_strings.go) | Go 1.14 x64 | strings | O(n) | AC | 0.015 s | 2624 KB | 11284954 |
| [1322_strings.java](1322_strings.java) | Java 1.8 | strings | O(n) | AC | 0.093 s | 3152 KB | 11284956 |
| [1322_strings.py](1322_strings.py) | Python 3.12 x64 | strings | O(n log n) | AC | 0.078 s | 6308 KB | 11284955 |
| [1322_strings.rs](1322_strings.rs) | Rust 1.75 x64 | strings | O(n) | AC | 0.031 s | 1108 KB | 11284957 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1322_strings_optimized.cpp](1322_strings_optimized.cpp) | G++ 13.2 x64 | strings | O(n) | AC | 0.001 s | 588 KB | 11307290 |
| [1322_strings_optimized.java](1322_strings_optimized.java) | Java 1.8 | strings | O(n) | AC | 0.093 s | 924 KB | 11307302 |
| [1322_strings_implementation_optimized.rs](1322_strings_implementation_optimized.rs) | Rust 1.75 x64 | strings, implementation | O(n) | AC | 0.015 s | 620 KB | 11331105 |
