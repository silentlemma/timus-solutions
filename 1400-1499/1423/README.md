# 1423. Matching a cyclic byte shift

[Timus 1423](https://acm.timus.ru/problem.aspx?space=1&num=1423) · difficulty 170 · strings

Original problem by Nikita Rybak, Ilya Grebnov and Dmitry Kovalioff, from Timus Top Coders: First Challenge.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

Strings S and T have the same length N (1 ≤ N ≤ 250 000) and consist of
characters with codes from 33 to 255. One cyclic shift moves the last
character of a string to the front. Print a number X (0 ≤ X < N) such
that X shifts turn S into T, or −1 if there is none; any X will do.

Time limit: 1 second. Memory limit: 64 MB.

## Input

Line 1 contains N (1≤N≤250000), line 2 exactly N bytes of S, and line 3 exactly N bytes of T. String bytes have values 33..255; preserve them as bytes, not UTF-8 characters or Unicode whitespace-separated text.

## Output

X or −1.

## Checking

The checker requires one decimal integer. It accepts −1 only when the reference reports impossibility. Otherwise it checks the range 0 ≤ X < N and compares the actual right rotation with T. Periodic inputs may have multiple answers.

## Examples

### Example 1

Input:

```
7
cabinet
netcabi
```

Output:

```
3
```

## Solution

The N windows of length N starting at offsets 0 through N−1 in S+S are exactly the left rotations of S. A match at k therefore gives the right shift (N−k) mod N. If none matches, return −1. The repeated window at N adds no answer.

KMP builds the prefix function of T and scans the first 2N−1 bytes of S+S. Each mismatch falls back to the longest shorter border, retaining the longest possible match. Increases pay for the decreases, so both phases together take O(N) time and O(N) space. Python instead calls bytes.find on the entire doubled string. Its cost is linear copying plus the runtime search, with O(N) storage.

## Optimized solutions

Go reads fixed-size byte slices and Rust chains two slices. Both use 32-bit prefix lengths, sufficient for N ≤ 250000. Their measured time ties the basic versions with less memory. Java reads into byte arrays and wraps a cursor, improving both measurements. Python uses direct binary I/O and exits after writing the answer. It is faster here but uses more memory.

## Language notes

C++ explicitly doubles S. Basic Java maps each byte to one character using ISO-8859-1. Basic Go and Rust keep the full input, as do both Python versions. Treat bytes 133 and 160 as data. The runner converts stored UTF-8 test text to Latin-1 before execution.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1423_strings.cpp](1423_strings.cpp) | G++ 13.2 x64 | strings | O(N) | AC | 0.015 s | 1940 KB | 11286160 |
| [1423_strings.go](1423_strings.go) | Go 1.14 x64 | strings | O(N) | AC | 0.031 s | 4268 KB | 11286161 |
| [1423_strings.java](1423_strings.java) | Java 1.8 | strings | O(N) | AC | 0.156 s | 5744 KB | 11307252 |
| [1423_strings.py](1423_strings.py) | Python 3.12 x64 | strings | Linear I/O plus runtime substring search, O(N) bytes | AC | 0.109 s | 1372 KB | 11286163 |
| [1423_strings.rs](1423_strings.rs) | Rust 1.75 x64 | strings | O(N) | AC | 0.031 s | 3052 KB | 11286168 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1423_strings_optimized.go](1423_strings_optimized.go) | Go 1.14 x64 | strings | O(N) | AC | 0.031 s | 2544 KB | 11307255 |
| [1423_strings_optimized.java](1423_strings_optimized.java) | Java 1.8 | strings | O(N) | AC | 0.109 s | 1920 KB | 11326951 |
| [1423_strings_optimized.py](1423_strings_optimized.py) | Python 3.12 x64 | strings | Linear I/O plus runtime substring search; O(N) bytes | AC | 0.078 s | 1640 KB | 11341319 |
| [1423_strings_optimized.rs](1423_strings_optimized.rs) | Rust 1.75 x64 | strings | O(N) time; O(N) space | AC | 0.031 s | 1804 KB | 11325527 |
