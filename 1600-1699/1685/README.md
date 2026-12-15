# 1685. Decoding a Midpoint Traversal

[Timus 1685](https://acm.timus.ru/problem.aspx?space=1&num=1685) · difficulty 184 · strings

Original problem by Eugene Krokhalev, from the Tenth Ural State University Open Personal Contest, February 28, 2009.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

A text is encoded by writing its middle character (number (1 + n) div 2
of n), then encoding the part to its left, then the part to its right.
Given the encoded line, restore the text.

Time limit: 0.5 seconds. Memory limit: 64 MB. The length n can be zero; for an even nonempty range choose its lower middle.

## Input

One line of at most 20000 characters: Latin letters, spaces and
punctuation.

## Output

Write the original text followed by a newline, including for an empty line. Preserve all original spaces, including at both ends.

## Checking

The checker requires one ASCII line terminated by LF or CRLF. It encodes the submitted text and compares the bytes with the input, including spaces at both ends. Tests include an empty line, nested even ranges and the maximum length.

## Examples

### Example 1

Input:

```
 aRed iths!
```

Output:

```
Read  this!
```

### Example 2

Input:

```
   A, B! ?
```

Output:

```
  A, B!  ?
```

## Solution

The encoding visits the positions of the text in a fixed order: the
middle of a range, then the left range, then the right one. That order
depends only on n, so replay it and put the i-th encoded character at
the i-th visited position. With 0-based ranges lo..hi the middle is
(lo + hi) div 2. An explicit stack replaces the recursion, though its
depth is only about log n. `O(n)`.

Auxiliary space: input and output occupy O(n) character storage. The pending ranges in the teaching stack occupy O(log(n+1)+1) entries, not O(n): right siblings are pending along one balanced root-to-leaf path. Empty ranges are also pushed, so `2n+1` ranges are processed overall, without all being live together. C++ uses a vector of integer pairs; Go uses pairs of native ints; Rust uses i64 pairs. Python also has n output-list references and the joined output string. Java allocates `2n+1` small int[] range objects over the whole run, while only logarithmically many are pending, plus its input/output character storage and final String. Rust `String::from_utf8` consumes the output Vec rather than requiring a second payload copy. All teaching versions take O(n) time and O(n+1) total auxiliary space, allowing the empty case.

Pitfalls:

- the line may begin or end with spaces, which are characters of the
  text: strip only the line break;
- the text may hold several spaces in a row (test 05).

The checker tests accept both LF and CRLF. They reject a missing newline, extra lines and changes to the surrounding spaces.

## Optimized solutions

All three variants use recursive calls in place of pending range pairs. The lower middle of [lo, hi) is (lo + hi − 1) div 2 for a nonempty interval. Each child has at most half the length, so even at 20000 characters the stack has at most 16 calls including an empty leaf. The traversal takes O(n+1) time and O(1+log(n+1)) stack space.

C++ uses a static 20003-byte input buffer (including room for CRLF and a terminator) and writes the occupied part of a static 20000-byte array. Rust reads and writes bytes through the C runtime and decodes into subslices of the second of two 20000-byte local arrays. Java reads one line and fills a char array directly, avoiding per-range allocations.

## Language notes

In the recorded runs C++ uses less memory at the same time. Java and Rust improve both measurements. The basic Go and Python implementations meet the criteria directly. The position mapping is bytewise for the ASCII alphabet of this problem.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1685_strings.cpp](1685_strings.cpp) | G++ 13.2 x64 | strings | O(n) | AC | 0.015 s | 388 KB | 11288861 |
| [1685_strings.go](1685_strings.go) | Go 1.14 x64 | strings | O(n) | AC | 0.031 s | 1228 KB | 11288862 |
| [1685_strings.java](1685_strings.java) | Java 1.8 | strings | O(n) | AC | 0.109 s | 1672 KB | 11288864 |
| [1685_strings.py](1685_strings.py) | Python 3.12 x64 | strings | O(n) | AC | 0.078 s | 536 KB | 11288863 |
| [1685_strings.rs](1685_strings.rs) | Rust 1.75 x64 | strings | O(n) | AC | 0.062 s | 248 KB | 11288865 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1685_strings_optimized.cpp](1685_strings_optimized.cpp) | G++ 13.2 x64 | strings | O(n) | AC | 0.015 s | 112 KB | 11307312 |
| [1685_strings_optimized.java](1685_strings_optimized.java) | Java 1.8 | strings | O(n) | AC | 0.093 s | 668 KB | 11307316 |
| [1685_strings_optimized.rs](1685_strings_optimized.rs) | Rust 1.75 x64 | strings | O(n) | AC | 0.046 s | 88 KB | 11325106 |
