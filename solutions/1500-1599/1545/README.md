# 1545. Words With a Given Initial

[Timus 1545](https://acm.timus.ru/problem.aspx?space=1&num=1545) · difficulty 50 · implementation

Original problem by Evgeny Krokhalev, from the Eleventh Ural Collegiate Team Programming Championship, Ekaterinburg, April 21, 2007.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

A dictionary holds N ≤ 1000 hieroglyphs, each written as two lowercase
letters. Given a typed letter, print the hieroglyphs that start with it.

Time limit: 1 second. Memory limit: 64 MB.

## Input

The first line contains 1 ≤ N ≤ 1000. The next N lines each contain exactly two lowercase Latin letters; duplicates are allowed. The last line contains one Latin query letter.

## Output

The matching entries, one per line, in any order; nothing if there are
none.

## Checking

The repository uses a semantic checker and accepts any output satisfying these conditions. The repository checker requires one entry per answer line, then compares sorted entry lists while preserving multiplicities. Empty output is valid when there are no matches. Matching entries may appear in any order; duplicates must be retained.

## Examples

### Example 1

Input:

```
7
az
aa
ba
ac
aa
zz
za
a
```

Output:

```
az
aa
ac
aa
```

## Solution

Compare the first letter of every entry with the typed one and print
the matches in input order. `O(N)`.

Pitfalls:

- with no match the output is empty (tests 02, 05);
- an entry that appears twice is printed twice (test 03);
- the letter must be first: a match in the second place does not count
  (test 05).

Filtering takes O(N) time for two-byte entries. The repository programs retain the dictionary or token references before the query, so their working storage is O(N), including a possible O(N) answer buffer. C++ optimized reserves its fixed maximum-capacity array; it is bounded by Nmax = 1000, not a streaming constant-space algorithm in variable dictionary size. Whole-input readers additionally retain O(I) input bytes, where I includes any whitespace. The abstract comparison loop needs O(1) extra state beyond retained input and output. Python additionally creates a temporary list slice of O(N) references during filtering, even when no entry matches; its overall storage remains O(N + I).

## Optimized solutions

Optimized C++ stores the two-letter entries in a local array of three-byte C strings instead of std::string. It reads them with scanf("%2s") and emits matches with puts, preserving input order and repeated matching entries.

Optimized Java stores two-letter entries in byte arrays, reads 256-byte blocks and writes one answer array, without Scanner or dictionary strings. Optimized Rust stores byte pairs and writes through a small BufWriter. Both preserve the original order and duplicate matching entries.

Recorded comparisons: C++: equal time with less memory; Java: equal time with less memory; Rust: lower time and memory. These are paired judge observations, not a portable speed guarantee.

## Language notes

Use the shared [rating criteria](../../RATING_CRITERIA.md): top ten or top 15% for all five families; below 1024 KB compare time only. With 1–10 eligible rivals on the exact compiler, replace ranks by the robust first/second/third reference and the 15% allowance, with at least one displayed timer tick for time. Rival runs below 0.015 s are excluded before cohort selection; a candidate time below 0.015 s is instead floored to 0.015 s. Ties share a rank.

The readable basic implementations already provide source-verified qualifying coverage for Python; a separate fast file is not required for those families. The current solution tables retain each remaining implementation's own Accepted and paired measurements.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|------------|
| [1545_implementation.cpp](1545_implementation.cpp) | G++ 13.2 x64 | implementation | O(N) | AC | 0.015 s | 392 KB | 11287555 |
| [1545_implementation.go](1545_implementation.go) | Go 1.14 x64 | implementation | O(N) | AC | 0.031 s | 1104 KB | 11287556 |
| [1545_implementation.java](1545_implementation.java) | Java 1.8 | implementation | O(N) | AC | 0.093 s | 1804 KB | 11287558 |
| [1545_implementation.py](1545_implementation.py) | Python 3.12 x64 | implementation | O(N) | AC | 0.062 s | 460 KB | 11287557 |
| [1545_implementation.rs](1545_implementation.rs) | Rust 1.75 x64 | implementation | O(N) | AC | 0.046 s | 236 KB | 11287559 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|------------|
| [1545_implementation_optimized.cpp](1545_implementation_optimized.cpp) | G++ 13.2 x64 | implementation | O(N) | AC | 0.015 s | 120 KB | 11303617 |
| [1545_implementation_optimized.java](1545_implementation_optimized.java) | Java 1.8 | implementation | O(N) | AC | 0.093 s | 416 KB | 11339561 |
| [1545_implementation_optimized.rs](1545_implementation_optimized.rs) | Rust 1.75 x64 | implementation | O(N) | AC | 0.015 s | 196 KB | 11303760 |
