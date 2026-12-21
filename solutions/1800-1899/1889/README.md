# 1889. Airport Announcements

[Timus 1889](https://acm.timus.ru/problem.aspx?space=1&num=1889) · difficulty 308 · bruteforce

Original problem by Denis Dublennykh, from the NEERC 2011 Eastern Subregional Contest.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

A listener heard n phrases of an announcement and knows the language of some
of them; the others are "unknown". The announcement was read in one or more
languages, each at most once and with the same number of phrases in
each. In how many languages could it have been read? List every
possibility in increasing order, or print "Igor is wrong." if there is
none.

Time limit: 1 second. Memory limit: 64 MB. The phrases are in chronological order; each language occupies one consecutive block, and all blocks have the same positive length.

## Input

The first line contains integer n (2 ≤ n ≤ 1000). Each of the next n lines contains a language name of 4–20 lowercase Latin letters, or the reserved token "unknown". At least one phrase has a known language.

## Output

All possible numbers of languages in increasing order, or
"Igor is wrong.".

## Checking

Repository tests compare the output tokens exactly; whitespace between tokens is insignificant.

## Examples

### Example 1

Input:

```
8
unknown
unknown
sami
unknown
unknown
unknown
unknown
unknown
```

Output:

```
1 2 4 8
```

### Example 2

Input:

```
6
sami
unknown
tamil
unknown
sami
unknown
```

Output:

```
Igor is wrong.
```

### Example 3

Input:

```
4
tamil
unknown
tamil
tamil
```

Output:

```
1
```

## Solution

For a candidate language count k, k must divide n. Consecutive blocks then have length n/k. Every block must contain at most one distinct known language, and one known language must not occur in two blocks. These conditions are necessary. They are sufficient because a block without known phrases can receive a fresh language unused by every other block. There are more than 1000 possible four-letter names, so the name constraints leave enough choices. Test divisors in increasing order.

In the first own example there is only one known phrase, so every divisor of 8 works: 1, 2, 4, 8. In the second, one known language reappears after a different one, which no consecutive block assignment permits. In the third, the repeated name spans the announcement, forcing one language. Keep the exact failure sentence and its period.

Let I be the input byte count and d(n) the divisor count; name length is bounded by 20. The basic implementations test all k from 1 to n and scan the phrases for divisors only. C++ uses an ordered set: O(I + n d(n) log n) time. Go, Java, Python and Rust use hash sets/maps: expected O(I + n d(n)), with no constant-time worst-case hashing claim. All store O(n) phrases and working sets. Python additionally retains full text tokens and slices; Rust retains the full input String. Their total space is O(I+n). A conservative total bound including library input/token buffers for C++/Go/Java is also O(I+n); their algorithmic data alone is O(n).

Verification uses an independent pairwise condition: equal known names must have equal block indices, unequal names must have different block indices. For every valid announcement of length 2 to 6 over two known names and unknowns, a separate exhaustive assignment of the unknown languages validates this oracle by inspecting maximal equal-language runs. Boundary tests cover 20-letter names, maximum n, repeated languages separated by unknowns, colliding hashes, input-buffer boundaries and decimal leading zeros.

## Optimized solutions

Map each known language to a positive integer and reserve zero for unknown phrases. Within a block all nonzero IDs must agree. A timestamp array records which IDs have been used in earlier blocks of the same candidate size. Changing the timestamp avoids clearing a set for each divisor. An entirely unknown block can use a fresh language.

Compared with the basic versions in the tables, the recorded runs show these differences. A single timing tick does not establish a repeatable speedup.

- **Java** — less time, more memory.
- **Rust** — less time, less memory.

## Language notes

Java assigns IDs with a hash table, Rust with an ordered map. After indexing, testing the divisors takes O(n d(n)) time and O(n) storage. C++, Go and Python retain the direct test.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1889_bruteforce.cpp](1889_bruteforce.cpp) | G++ 13.2 x64 | bruteforce | O(I + n d(n) log n) time; O(I + n) total space | AC | 0.001 s | 512 KB | 11325660 |
| [1889_bruteforce.go](1889_bruteforce.go) | Go 1.14 x64 | bruteforce | O(I + n d(n)) expected time; O(I + n) total space | AC | 0.015 s | 1228 KB | 11333287 |
| [1889_bruteforce.java](1889_bruteforce.java) | Java 1.8 | bruteforce | O(I + n d(n)) expected time; O(I + n) total space | AC | 0.125 s | 684 KB | 11291124 |
| [1889_bruteforce.py](1889_bruteforce.py) | Python 3.12 x64 | bruteforce | O(I + n d(n)) expected time; O(I + n) total space | AC | 0.078 s | 528 KB | 11325663 |
| [1889_bruteforce.rs](1889_bruteforce.rs) | Rust 1.75 x64 | bruteforce | O(I + n d(n)) expected time; O(I + n) total space | AC | 0.046 s | 448 KB | 11325666 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1889_bruteforce_optimized.java](1889_bruteforce_optimized.java) | Java 1.8 | bruteforce | O(I + n d(n)) expected time; O(n) space | AC | 0.093 s | 720 KB | 11344009 |
| [1889_trees_parsing_optimized.rs](1889_trees_parsing_optimized.rs) | Rust 1.75 x64 | trees, parsing | O(I + n log n + n d(n)) time; O(I + n) total space | AC | 0.031 s | 128 KB | 11344010 |
