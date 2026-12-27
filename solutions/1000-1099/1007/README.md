# 1007. Correcting one error in checksum code words

[Timus 1007](https://acm.timus.ru/problem.aspx?space=1&num=1007) · difficulty 406 · math

Original problem from the Ural State University Championship 1997.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

Every sent word is a string of `N` characters `0`/`1` (`4 ≤ N ≤ 1000`) whose
**weight** — the sum of the positions, counted from 1, of its ones — is
divisible by `N + 1` (weight 0 counts too). Each word suffers at most one of
these changes on the way:

- one `0` is replaced by `1`;
- one character is deleted;
- one character (`0` or `1`) is inserted anywhere.

Given the received words, print the sent words. The sent word is always
determined uniquely.

Time limit: 2 seconds. Memory limit: 64 MB.

## Input

`N`, then at most 2001 received words, one per line. The input may also
contain extra spaces and empty lines.

## Output

The sent words in the input order, one per line.

## Checking

The local checker compares words line by line in input order. It ignores spaces around a word and trailing whitespace. Joining two words on one line fails the check.

## Examples

### Example 1

Input:

```
5
00000
10101
1011
111000
```

Output:

```
00000
10001
11011
11100
```

### Example 2

Input:

```
6   

001100  
   10101


0100110 
110111

```

Output:

```
001100
101101
010010
110011
```

## Solution

Let `m = N + 1` and let `w` be the weight of the received word, `L` its
length.

- `L = N`: either the word is intact (`w ≡ 0`), or a `0` at position `p`
  became `1`, which added exactly `p`; then `p = w mod m` and the character
  at `p` is reset to `0`.
- `L = N - 1` (a deletion): inserting a digit `d` at position `i` adds `d·i`
  plus one for every `1` to the right of it, since those move one position
  further. Go over `i = L+1, L, ..., 1`, keeping the count of ones to the
  right, and take the first `i` and `d` with
  `w + ones_right + d·i ≡ 0 (mod m)`.
- `L = N + 1` (an insertion): deleting the character `d` at position `i`
  subtracts `d·i` and one for every `1` to the right. The same right-to-left
  pass finds `i` with `w - ones_right - d·i ≡ 0 (mod m)`.

These are Varshamov–Tenengolts codes, which correct one deletion or insertion
(and, here, one raised zero): different sent words can never become the same
received word, so any position that makes the weight right gives the sent
word. Each word is handled in `O(N)`, the whole input in `O(total length)`.

Let `S` be the total input length. The simple C++ version accumulates
all output; Java, Python and Rust retain complete input and/or output.
Their auxiliary storage is `O(S + N)`. Simple Go processes one word at a
time and uses `O(N)` working storage plus fixed-size scanner/I/O buffers.

Pitfalls:

- Words are newline-separated; token scanning also handles extra spaces and blank lines.
- in a deletion the missing character may be the last one: try the position
  after the end too;
- a brute force that rebuilds and re-weighs every candidate word is
  `O(N^2)` per word, up to `4·10^9` steps in total.

## Optimized solutions

The C++, Go and Rust variants reuse one buffer for successive words and correct each word in place. Compute the checksum modulo N + 1 once. While testing positions from right to left, crossing a one changes the adjusted remainder by one, with wraparound at N + 1. This replaces repeated divisions with a comparison and an increment or decrement. After the correction is found, shift the affected suffix at most once. Time is linear in total input length and working memory is O(N).

The cached audit verifies the retained Go base through the one-rival
exact-compiler comparison; Python and Rust bases qualify by the ordinary
ranking rules. They already cover their language positions without duplicate
files. C++ and Java use their distinct optimized versions; their readable
teaching sources remain. All use the shared
[rating criteria](../../../docs/RATING_CRITERIA.md), with no separate language target.

optimized Java. Keep the same checksum repair. Reuse one received-word byte array and fixed 4096-byte input/output buffers; insertions and deletions are applied while emitting the repaired word, without substrings, concatenation or per-word UTF-8 copies. Work remains linear in total received length, with O(n) word storage plus fixed buffers. The simple implementations remain.

The optimized Java source has its own Accepted and qualifies by time with memory strictly below 1024 KB. Its current paired measurements improve on the retained teaching Java implementation. The tables contain the current receipts; older ranking snapshots do not replace them.

## Language notes

These notes describe the simple implementations.

The same linear pass everywhere. Python builds the answer with string slices;
the work per word is two `O(N)` passes, fast enough for CPython.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1007_math.cpp](1007_math.cpp) | G++ 13.2 x64 | math | O(total length) | AC | 0.015 s | 2420 KB | 11277687 |
| [1007_math.go](1007_math.go) | Go 1.14 x64 | math | O(total length) | AC | 0.015 s | 3336 KB | 11277693 |
| [1007_math.java](1007_math.java) | Java 1.8 | math | O(total length) | AC | 0.109 s | 13200 KB | 11277697 |
| [1007_math.py](1007_math.py) | Python 3.12 x64 | math | O(total length) | AC | 0.281 s | 4516 KB | 11277696 |
| [1007_math.rs](1007_math.rs) | Rust 1.75 x64 | math | O(total length) | AC | 0.015 s | 3104 KB | 11277700 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1007_math_optimized.cpp](1007_math_optimized.cpp) | G++ 13.2 x64 | math | O(total length) | AC | 0.015 s | 404 KB | 11310404 |
| [1007_math_optimized.go](1007_math_optimized.go) | Go 1.14 x64 | math | O(total length) | AC | 0.001 s | 916 KB | 11345876 |
| [1007_math_optimized.rs](1007_math_optimized.rs) | Rust 1.75 x64 | math | O(total length) | AC | 0.015 s | 216 KB | 11345877 |
| [1007_math_optimized.java](1007_math_optimized.java) | Java 1.8 | math | O(total length) | AC | 0.093 s | 380 KB | 11345875 |
