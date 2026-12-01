# 1446. Sorting Hat

[Timus 1446](https://acm.timus.ru/problem.aspx?space=1&num=1446) · difficulty 91 · implementation

Original problem by Stanislav Vasiliev, from the Tenth Ural Collegiate Team Programming Championship, March 24–25, 2006.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

N first-years (1 ≤ N ≤ 1000) were sorted into houses; for each, in the
order of the ceremony, a line holds the name (Latin letters, spaces and
hyphens, at most 200 characters) and the next line the house. Print the
lists of Slytherin, Hufflepuff, Gryffindor and Ravenclaw in this order:
the house name with a colon, then its students one per line in the order
of the ceremony, with an empty line between the lists. Every house gets
at least one student.

Time limit: 1 second. Memory limit: 64 MB.

## Input

N, then 2N lines: a name and a house for each student.

## Output

The four lists.

## Checking

Tests compare the complete output exactly, removing only whitespace at the very end of the output. House order, colons, name spelling and spaces, ceremony order within each house, and blank lines between houses must match; this is not token comparison or per-line trimming.

## Examples

### Example 1

Input:

```
7
Ivan Ivanov
Gryffindor
Mac Go Nagolo
Hufflepuff
Zlobeus Zlei
Slytherin
Um Bridge
Slytherin
Tatiana Henrihovna Grotter
Ravenclaw
Garry Potnyj
Gryffindor
Herr Mionag-Ranger
Gryffindor
```

Output:

```
Slytherin:
Zlobeus Zlei
Um Bridge

Hufflepuff:
Mac Go Nagolo

Gryffindor:
Ivan Ivanov
Garry Potnyj
Herr Mionag-Ranger

Ravenclaw:
Tatiana Henrihovna Grotter
```

## Solution

Read the input line by line, since names contain spaces, and append each
name to the list of its house; then print the lists in the required
order. Only the line break is removed from a name, so spaces inside it
stay as they are. `O(N)` lines.

Simple auxiliary storage is O(N+S), where S is the total number of name characters: retain each name and its house-list entry until output. Versions reading the entire input also retain I input bytes. Processing takes O(I+O) byte operations; O(N) in the table treats the 200-character name bound as constant.

Pitfalls:

- reading by words splits names apart (tests 01, 03, 04);
- a student may be called like a house (test 03);
- the house order of the output is not alphabetical.

## Optimized solutions

`1446_implementation_optimized.py`. Keep one bytearray per house and the original order within each house. Cache the bound binary readline method; preserve inner name spaces by stripping only CR/LF, and retain streaming input rather than splitting the whole file. Flush the grouped answer before direct interpreter exit. Time O(I+O) for input/output bytes, stored names O(I); the readable grouping source remains.

Exact-source CPython 3.12 Accepted #11327052: 0.062 s / 812 KB. Comparison saved 2026-11-20 on the current language-family compiler cohort: time rank 6/107, memory rank 27/107. Below 1024 KB, strict admission uses time only.

- `1446_implementation_optimized.py`: 0.062 s / 812 KB; retained teaching base `1446_implementation.py` (Python 3.12 x64): 0.062 s / 1520 KB; time change +0.0%; memory change -46.6%.

The optimized Rust solution needs no map from house names. It reads the
input line by line instead of all at once, finds the house in the list
of four, and appends each name straight to the byte buffer of its house:
492 KB instead of 980 KB, with the same time.

The retained `1446_implementation_optimized.java` reads 4 KB blocks, recognizes each house by its distinct first letter, and copies names as bytes into a per-house stream without String objects. Its own measurement remains 0.062 s / 1180 KB versus the Java base 0.125 s / 2324 KB. The current Python grouping and its separate metrics are described above.

Store names in fixed character arrays and group pointers to the names by house. Accepted submission 11303747 took 0.001 s and used 416 KB. The simple version took 0.031 s and used 520 KB.

## Language notes

Names are read as whole lines; byte-oriented variants preserve spaces and hyphens and group raw names, while the simple versions favor readable strings and containers. Exact-source paired measurements above remain separate for each source. The shared [criteria](../../RATING_CRITERIA.md) ignore memory only strictly below 1024 KB and floor only our time at 0.015 s; the displayed 0.001 s C++ measurement is retained as measured, not substituted for the comparison floor.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|------------|
| [1446_implementation.cpp](1446_implementation.cpp) | G++ 13.2 x64 | implementation | O(N) | AC | 0.031 s | 520 KB | 11286303 |
| [1446_implementation.go](1446_implementation.go) | Go 1.14 x64 | implementation | O(N) | AC | 0.015 s | 1672 KB | 11286304 |
| [1446_implementation.java](1446_implementation.java) | Java 1.8 | implementation | O(N) | AC | 0.125 s | 2324 KB | 11286306 |
| [1446_implementation.py](1446_implementation.py) | Python 3.12 x64 | implementation | O(N) | AC | 0.062 s | 1520 KB | 11286305 |
| [1446_implementation.rs](1446_implementation.rs) | Rust 1.75 x64 | implementation | O(N) | AC | 0.015 s | 980 KB | 11286307 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|------------|
| [1446_implementation_optimized.java](1446_implementation_optimized.java) | Java 1.8 | implementation | O(N) | AC | 0.062 s | 1180 KB | 11303748 |
| [1446_implementation_optimized.py](1446_implementation_optimized.py) | Python 3.12 x64 | implementation | O(N) | AC | 0.062 s | 812 KB | 11327052 |
| [1446_implementation_optimized.rs](1446_implementation_optimized.rs) | Rust 1.75 x64 | implementation | O(N) | AC | 0.015 s | 492 KB | 11303607 |
| [1446_implementation_optimized.cpp](1446_implementation_optimized.cpp) | G++ 13.2 x64 | implementation | O(N) | AC | 0.001 s | 416 KB | 11303747 |
