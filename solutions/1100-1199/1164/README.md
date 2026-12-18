# 1164. Which letters are left after finding all words of a fillword

[Timus 1164](https://acm.timus.ru/problem.aspx?space=1&num=1164) · difficulty 207 · strings

Original problem by Alex Selivanov, from the Northern Subregion of the ACM ICPC Northeastern European Regional Contest 2001.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

A grid of `N×M` capital letters (`2 ≤ N, M ≤ 10`) hides `P ≤ 100` words.
Each word occupies a path of side-adjacent cells, and no cell belongs to
two words or twice to the same word. A valid placement always exists.
Print the letters of the cells not used by any word, in alphabetical
order.

Time limit: 1 second. Memory limit: 64 MB.

## Input

The first line contains N, M and P. The next N lines contain M uppercase English letters each. Each of the final P lines contains one word in uppercase English letters.

## Output

The leftover letters, sorted, on one line.

## Checking

The local checker compares whitespace-separated tokens. A nonempty answer is one sorted string of uppercase letters. If no cells remain, an empty line gives the required zero tokens.

## Examples

### Example 1

Input:

```
3 3 2
CAT
BAA
DOG
CAT
DOG
```

Output:

```
AAB
```

## Solution

No path search is needed. For each letter `c`, let `G[c]` count its
cells in the grid and `U[c]` its occurrences in the listed words. Any valid
placement uses exactly `U[c]` different cells carrying `c`: paths cannot
reuse cells, and different words cannot overlap. Thus every placement
leaves exactly `G[c] − U[c]` copies of `c`, independently of its geometry.
The promise that a placement exists guarantees nonnegative differences.

Count grid letters, subtract word letters with multiplicity, and emit
each letter from `A` through `Z` the remaining number of times. This
produces precisely the leftover multiset in sorted order. Duplicate
words still consume their letters separately. If all cells are used,
print an empty line. The promise also gives total word length
`W ≤ N M ≤ 100`, and hence each word fits in 100 characters.

Time is `O(N M + W + 26)`. Native bases keep 26 counters; Python's
readable base uses `Counter`. Including stored input and output, `O(N M + W)`
space is a bound for all versions; streaming versions need less input
storage. All five original Accepted sources are retained unchanged.

## Optimized solutions

C++ reads each row or word into a buffer with space for 100 letters and a terminator. Java updates the counters directly from a refillable byte buffer. Rust reads characters through C functions. Go scans a byte slice containing the full input, so it also needs O(I) bytes for I bytes of input. The same 26 balances determine the result in every case.

In the table, A = N M − W counts the output letters, excluding the newline. Java builds a string of length A. Rust prints the remaining letters directly from the 26 counters.

## Language notes

Python uses Counter to express multiset subtraction directly. C++, Go and Rust used less memory at equal time. Java reduced both time and memory.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1164_strings.cpp](1164_strings.cpp) | G++ 13.2 x64 | strings | O(N M + W) | AC | 0.015 s | 380 KB | 11283052 |
| [1164_strings.go](1164_strings.go) | Go 1.14 x64 | strings | O(N M + W) | AC | 0.031 s | 1184 KB | 11283056 |
| [1164_strings.java](1164_strings.java) | Java 1.8 | strings | O(N M + W) | AC | 0.109 s | 1640 KB | 11283063 |
| [1164_strings.py](1164_strings.py) | Python 3.12 x64 | strings | O(N M + W) | AC | 0.078 s | 436 KB | 11283059 |
| [1164_strings.rs](1164_strings.rs) | Rust 1.75 x64 | strings | O(N M + W) | AC | 0.015 s | 220 KB | 11283064 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1164_strings_optimized.cpp](1164_strings_optimized.cpp) | G++ 13.2 x64 | strings | O(N M + W) | AC | 0.015 s | 104 KB | 11308330 |
| [1164_strings_optimized.java](1164_strings_optimized.java) | Java 1.8 | strings | O(N M + W + A) time; O(A + 26) space + fixed buffer | AC | 0.093 s | 456 KB | 11327328 |
| [1164_strings_optimized.rs](1164_strings_optimized.rs) | Rust 1.75 x64 | strings | O(I+A) time; O(26) space | AC | 0.015 s | 60 KB | 11325544 |
| [1164_strings_optimized.go](1164_strings_optimized.go) | Go 1.14 x64 | strings | O(N M + W) | AC | 0.031 s | 972 KB | 11331014 |
