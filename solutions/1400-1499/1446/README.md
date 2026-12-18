# 1446. Stable House Groups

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

A task-specific checker normalizes CRLF/CR line endings and permits final newline characters, but preserves spaces in every name, including the last name. House order, colons, name spelling, ceremony order and the blank line between houses must match exactly.

## Examples

### Example 1

Input:

```
6
Mira Stone
Ravenclaw
Leon North
Slytherin
Iris Vale
Ravenclaw
Owen Fox
Gryffindor
Nora Reed
Hufflepuff
Zed Lake
Slytherin
```

Output:

```
Slytherin:
Leon North
Zed Lake

Hufflepuff:
Nora Reed

Gryffindor:
Owen Fox

Ravenclaw:
Mira Stone
Iris Vale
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

Python keeps one bytearray per house and preserves ceremony order. It caches the binary readline method, removes only CR/LF from names, and accumulates grouped output without splitting the entire input. It flushes the answer before direct interpreter exit. Time O(I+O), stored names O(I), where I and O are input and output byte counts.

Rust reads lines incrementally, finds the house among four fixed names, and appends the name to that house's byte buffer without a map. Java reads 4 KB blocks, recognizes each house by its distinct first letter, and copies name bytes into per-house streams without constructing name Strings. C++ stores names in fixed character arrays and groups pointers by house. These variants retain the same stable grouping algorithm and linear total text storage.

## Language notes

Whole-line reading preserves name spaces and hyphens; the simple versions favor readable strings and containers. Use the paired source-bound measurements in the tables and the shared [rating criteria](../../RATING_CRITERIA.md). The measured sub-tick C++ time stays in the table; comparison uses the criteria's time floor.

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
| [1446_implementation_optimized.py](1446_implementation_optimized.py) | Python 3.12 x64 | implementation | O(N) | AC | 0.046 s | 792 KB | 11335938 |
| [1446_implementation_optimized.rs](1446_implementation_optimized.rs) | Rust 1.75 x64 | implementation | O(N) | AC | 0.015 s | 492 KB | 11303607 |
| [1446_implementation_optimized.cpp](1446_implementation_optimized.cpp) | G++ 13.2 x64 | implementation | O(N) | AC | 0.001 s | 416 KB | 11303747 |
