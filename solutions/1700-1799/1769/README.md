# 1769. The smallest positive integer missing from a digit string

[Timus 1769](https://acm.timus.ru/problem.aspx?space=1&num=1769) · difficulty 206 · strings

Original problem by Daniil Ayzenshteyn, from the Fourteenth Ural Championship in Sports Programming, April 10, 2010.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

Given a non-empty line of decimal digits, find the smallest positive
integer whose decimal notation does not occur in the line.

Time limit: 1.0 second. Memory limit: 64 MB.

## Input

The line, at most 10⁵ digits.

## Output

That integer.

## Checking

Exact token comparison: output the single canonical decimal spelling of the smallest missing positive integer. Whitespace around it is ignored; wrong values, leading zeroes, signs, fractions and extra/missing tokens fail. No numerical tolerance applies.

## Examples

### Example 1

Input:

```
0123456789101112131415
```

Output:

```
16
```

## Solution

A line of n≤100000 digits has at most n windows of any fixed length, fewer than the 900000 positive six-digit integers. Therefore some six-digit integer is absent, and the first missing positive integer A has at most D=6 digits. Discard leading-zero windows; a number after such a zero is still examined from the next starting position. Mark all legal substrings of lengths1..D and scan positive integers in order. This proves minimality as well as the finite search bound.

C++/Go/Java/Rust bases already build numeric codes incrementally from each nonzero start; they do not create substring strings or keep string sets. They zero-initialize M=1000001 flags, perform O(Dn) marking operations and at most A≤999999 answer probes. Full time O(Dn+M), including initialization/scan; space includes the input plus O(M) flags. C++ uses packed vector<bool>; Go/Java/Rust use one boolean slot per code (Rust Vec<bool> is not bit-packed).

Base Python instead keeps all nonzero starting indices and a set of substring strings across all lengths. Slicing/hashing a length-l string costs O(l); expected hash-table work is O(D²n+D·A), with up to O(Dn) entries and O(D²n) character payload plus O(n) starts/input. Table bounds expose these costs rather than calling every base simply O(6n). D and M are fixed constants in this problem.

Our own example starts with zero then concatenates1..15: these all occur, 16 does not. Zero itself is not a candidate. Tests include leading zeros, repeated digits, full-length input and a rotated order-five decimal de Bruijn cycle: all90000 positive five-digit codes occur, forcing a six-digit answer. Independent substring-language checks verify the minimum; local correctness and judge timings are separate.

## Optimized solutions

Try lengths k from 1 to 6. Keep the last k digits as an integer, marking only complete windows with value at least 10^(k−1). Smaller codes have a leading zero. The first unmarked code in ascending order is minimal since all shorter lengths were exhausted. For each k allocate flags for 9·10^(k−1) codes. The geometric sum of flag counts gives O(Dn+10^D) time and O(n+10^D) space including the input.

## Language notes

Rust and Python take the remainder modulo 10^k. Java subtracts the outgoing digit times 10^k after appending the new digit. Java and Rust pack 64 flags per word, while Python searches a byte array for the first zero. Java and Python reduced time and memory. Rust used less memory at equal time.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1769_strings.cpp](1769_strings.cpp) | G++ 13.2 x64 | strings | O(Dn+M) | AC | 0.015 s | 612 KB | 11308926 |
| [1769_strings.go](1769_strings.go) | Go 1.14 x64 | strings | O(Dn+M) | AC | 0.031 s | 2740 KB | 11289655 |
| [1769_strings.java](1769_strings.java) | Java 1.8 | strings | O(Dn+M) | AC | 0.156 s | 2124 KB | 11308927 |
| [1769_strings.py](1769_strings.py) | Python 3.12 x64 | strings | O(D^2*n+D*A) | AC | 0.312 s | 23740 KB | 11308928 |
| [1769_strings.rs](1769_strings.rs) | Rust 1.75 x64 | strings | O(Dn+M) | AC | 0.031 s | 1472 KB | 11289658 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1769_strings_optimized.java](1769_strings_optimized.java) | Java 1.8 | strings | O(Dn+10^D) | AC | 0.109 s | 588 KB | 11326952 |
| [1769_strings_optimized.py](1769_strings_optimized.py) | Python 3.12 x64 | strings | O(Dn+10^D) | AC | 0.250 s | 1452 KB | 11308079 |
| [1769_strings_optimized.rs](1769_strings_optimized.rs) | Rust 1.75 x64 | strings | O(Dn+10^D) | AC | 0.031 s | 468 KB | 11308085 |
