# 1563. Counting Repeated Full Names

[Timus 1563](https://acm.timus.ru/problem.aspx?space=1&num=1563) · difficulty 54 · hashing

Original problem by Vladimir Yakovlev, from the Twelfth Ural State University Programming Championship, October 6, 2007.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

Given N complete shop names in order (N ≤ 1000), count how many names have appeared on an earlier line. Every occurrence after the first contributes one. A name contains 1–30 Latin letters and spaces; spaces are significant, and no two names differ only in letter case.

Time limit: 1 second. Memory limit: 64 MB.

## Input

The first line contains1 ≤ N ≤1000, followed by N complete name lines. Every name has1…30Latin letters or spaces, including any significant leading/trailing/repeated spaces. No two distinct input names differ only by letter case; do not normalize spaces or case.

## Output

The number of repeated shops.

## Checking

Repository tests compare the complete output after stripping trailing whitespace only. Print one integer repeat count. Leading whitespace, altered internal text and extra tokens are significant. Whitespace inside input names remains part of those names and is unrelated to trailing output whitespace.

## Examples

### Example 1

Input:

```
8
Blue Hall
Blue  Hall
Blue Hall
Oak
Oak 
Oak
Blue  Hall
Oak 
```

Output:

```
4
```

## Solution

Every shop past the first of its name is a repeat, so the answer is N
minus the number of different names, counted with a hash set. A name is
the whole line, spaces included, so lines are read whole and only the
line end is cut off. `O(N)` expected time.

Pitfalls:

- names contain spaces, so reading them word by word breaks them up
  (tests 03, gen3);
- one space more or less makes another name (test 03);
- a name may be a prefix of another one (test 05).

For U distinct names of maximum length L≤30 and I input bytes, expected hash-set work is O(NL+I). A generic collision-heavy bound is O(N²L+I), not guaranteed linear worst-case time. Stored distinct names require O(UL) bytes plus set entries; whole-input Python/Rust additionally retain O(I) text and O(N) line references. The streaming byte Python retains only distinct byte names. The count itself uses O(1) numeric state. Table O(N) shorthand assumes bounded L and expected hash behavior.

Optimized C++ also reserves a bucket array for N names before reading them, so its auxiliary space is O(N + UL), including O(N) reserved buckets even when U is small.

## Optimized solutions

The optimized C++ solution keeps the same set of names. It reads each
line character by character into a buffer of 30 characters instead of
`getline` and sizes the set for `N` names in advance: 300 KB instead of
512 KB, with the same time.

Read each name as bytes and insert it directly into a set, keeping spaces within the name. Accepted submission 11324219 took 0.078 s and used 456 KB. The simple version took 0.078 s and used 516 KB.

### Accepted source update

The entries below use the shared [rating criteria](../../RATING_CRITERIA.md) and exact-source Accepted evidence. Earlier performance discussions describe historical runs and snapshots, not a separate current admission rule. Meaningful simple versions and earlier distinct implementations remain available.

`1563_hashing_optimized.rs` changes only parsing of the first positive count N with a direct decimal helper. It still reads the whole input into String, builds a Vec of borrowed name lines, and inserts full names into HashSet; neither hashing nor line storage is replaced. Signed-minimum handling is unused for this1…1000count. The observed0.031s/464KB versus0.046s/476KB is a small separate-run difference, not a new asymptotic algorithm or guaranteed speedup.

Accepted #11328568 (Rust 1.75 x64): **0.031 s / 464 KB**. Archived comparison: `1563_hashing.rs` (Rust 1.75 x64) — 0.046 s / 476 KB (#11287697).

## Language notes

Use the shared [rating criteria](../../RATING_CRITERIA.md): top ten or top 15% for all five families; below 1024 KB compare time only. With 1–10 eligible rivals on the exact compiler, replace ranks by the robust first/second/third reference and the 15% allowance, with at least one displayed timer tick for time. Rival runs below 0.015 s are excluded before cohort selection; a candidate time below 0.015 s is instead floored to 0.015 s. Ties share a rank. A 30% improvement or a separate first-place language target is not a current admission route.

All sources count exact complete-line names with hash sets/maps. C++ optimized reserves capacity and uses a30-character input buffer; byte Python streams lines without decoding. Rust optimized has only the count-parser change described above. Every family already has qualifying unchanged simple coverage; distinct accepted implementations remain for their practical I/O or representation tradeoffs, without duplicating files.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|------------|
| [1563_hashing.cpp](1563_hashing.cpp) | G++ 13.2 x64 | hashing | O(N) | AC | 0.015 s | 512 KB | 11287691 |
| [1563_hashing.go](1563_hashing.go) | Go 1.14 x64 | hashing | O(N) | AC | 0.031 s | 1144 KB | 11287693 |
| [1563_hashing.java](1563_hashing.java) | Java 1.8 | hashing | O(N) | AC | 0.078 s | 660 KB | 11287696 |
| [1563_hashing.py](1563_hashing.py) | Python 3.12 x64 | hashing | O(N) | AC | 0.078 s | 516 KB | 11287695 |
| [1563_hashing.rs](1563_hashing.rs) | Rust 1.75 x64 | hashing | O(N) | AC | 0.046 s | 476 KB | 11287697 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|------------|
| [1563_hashing_optimized.cpp](1563_hashing_optimized.cpp) | G++ 13.2 x64 | hashing | O(N) | AC | 0.015 s | 300 KB | 11303620 |
| [1563_hashing_optimized.py](1563_hashing_optimized.py) | Python 3.12 x64 | hashing | O(N) | AC | 0.078 s | 456 KB | 11324219 |
| [1563_hashing_optimized.rs](1563_hashing_optimized.rs) | Rust 1.75 x64 | hashing | O(N) | AC | 0.031 s | 464 KB | 11328568 |
