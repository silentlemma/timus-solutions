# 1574. Counting balanced rotations of a bracket string

[Timus 1574](https://acm.timus.ru/problem.aspx?space=1&num=1574) · difficulty 353 · strings

Original problem by Alexander Toropov, from the USU Junior Contest (the Fourteenth Open Team Programming Contest for Schoolchildren of the Sverdlovsk Region), October 2007.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

Given a nonempty string of round brackets, with length 1 ≤ n ≤ 100000, count its cyclic cuts that produce a correct bracket sequence. A sequence is correct when the total number of opening and closing brackets is equal and every prefix has at least as many openings as closings. Cuts by 0 through n−1 positions count separately, including cuts that produce identical strings.

Time limit: 1 second. Memory limit: 64 MB.

## Input

The line of brackets.

## Output

The number of such shifts.

## Checking

Repository tests compare the complete output text, ignoring only trailing whitespace. Preserve meaningful spaces, line breaks, case and punctuation.

## Examples

### Example 1

Input:

```
)((())
```

Output:

```
1
```

### Example 2

Input:

```
(())(())
```

Output:

```
2
```

### Example 3

Input:

```
(()())
```

Output:

```
1
```

## Solution

Let p(j) be the balance after the first j characters, with p(0)=0. A rotation preserves total balance, so p(n)≠0 gives zero answers. Assume p(n)=0 and cut after i characters, 0≤i<n. For a rotated prefix of length t, its balance is p(i+t)−p(i) when t≤n−i. After wrapping past the original end it is p(n)−p(i)+p(i+t−n)=p(i+t−n)−p(i). Thus the original prefix index changes across the wrap, but every possible prefix is compared with p(i). All rotated balances are nonnegative exactly when p(i) is a global minimum.

Count minimum balances among p(0),…,p(n−1). Equivalently, count p(1),…,p(n), because p(0)=p(n) and those endpoints represent the same cyclic cut; count only one of them. The minimum and its occurrence count can be maintained online in O(n) time. Simple C++/Go/Java already do this while retaining the input string, O(n) input storage and O(1) numeric state. Simple Python and Rust materialize prefix arrays, O(n) extra storage. Distinct buffered variants stream without an n-cell array; Java uses 16384-byte blocks and Python 4096-byte blocks.

- a line such as `(())(())` gives the same correct line by two different
  shifts, and both count (the second example);
- the shift by zero counts too (the third example);
- an unbalanced line has no answer but 0, even when a shift keeps every
  balance non-negative (tests 04, 05).

## Optimized solutions

The C++, Go and Rust variants count occurrences of the minimum prefix balance while reading the input. When a lower balance appears, reset the count to one. Count the prefixes of lengths 1 through n. When the final balance is zero, the length-n prefix replaces the empty prefix and the two represent the same cyclic cut. C++ uses buffered standard I/O, Go reads fixed-size blocks and Rust reads through the standard input buffer. Each takes O(n) time and O(1) extra space.

Compared with the basic versions in the tables, the recorded runs show these differences. A single timing tick does not establish a repeatable speedup.

- **C++** — less time, less memory.
- **Go** — same time, less memory.
- **Rust** — less time, less memory.
- **Java** — same time, less memory.
- **Python** — same time, less memory.

## Language notes

C++ scans 16 KiB blocks. The optimized Java and Python programs also consume blocks instead of storing the entire line or a prefix array. Python flushes before immediate exit. A nonzero final balance always gives zero valid cuts.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1574_strings.cpp](1574_strings.cpp) | G++ 13.2 x64 | strings | O(n) | AC | 0.046 s | 484 KB | 11344196 |
| [1574_strings.go](1574_strings.go) | Go 1.14 x64 | strings | O(n) | AC | 0.031 s | 1768 KB | 11344198 |
| [1574_strings.java](1574_strings.java) | Java 1.8 | strings | O(n) | AC | 0.109 s | 1180 KB | 11344202 |
| [1574_strings.py](1574_strings.py) | Python 3.12 x64 | strings | O(n) | AC | 0.093 s | 5140 KB | 11344204 |
| [1574_strings.rs](1574_strings.rs) | Rust 1.75 x64 | strings | O(n) | AC | 0.046 s | 2052 KB | 11344209 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1574_strings_optimized.cpp](1574_strings_optimized.cpp) | G++ 13.2 x64 | strings | O(n) | AC | 0.015 s | 92 KB | 11326997 |
| [1574_strings_optimized.go](1574_strings_optimized.go) | Go 1.14 x64 | strings | O(n) | AC | 0.031 s | 824 KB | 11310380 |
| [1574_strings_optimized.rs](1574_strings_optimized.rs) | Rust 1.75 x64 | strings | O(n) | AC | 0.015 s | 208 KB | 11310379 |
| [1574_strings_optimized.java](1574_strings_optimized.java) | Java 1.8 | strings | O(N) time; O(1) auxiliary space | AC | 0.109 s | 560 KB | 11327330 |
| [1574_strings_optimized.py](1574_strings_optimized.py) | Python 3.12 x64 | strings | O(N) time; O(B) buffer space | AC | 0.093 s | 660 KB | 11344211 |
