# 1545. Words With a Given Initial

[Timus 1545](https://acm.timus.ru/problem.aspx?space=1&num=1545) · difficulty 50 · implementation

Original problem by Evgeny Krokhalev, from the Eleventh Ural Collegiate Team Programming Championship, Ekaterinburg, April 21, 2007.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

A dictionary holds N ≤ 1000 hieroglyphs, each written as two lowercase
letters. Given a typed letter, print the hieroglyphs that start with it.

Time limit: 1 second. Memory limit: 64 MB.

## Input

The first line contains 1 ≤ N ≤ 1000. The next N lines each contain exactly two lowercase Latin letters; duplicates are allowed. The last line contains one lowercase Latin query letter.

## Output

The matching entries, one per line, in any order; nothing if there are
none.

## Checking

The repository uses a semantic checker and accepts any output satisfying these conditions. The repository checker splits output into tokens and compares sorted token lists, preserving multiplicities. Matching entries may appear in any order; duplicates must be retained.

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

Filtering takes O(N) time for two-byte entries. The repository programs retain the dictionary or token references before the query, so their working storage is O(N), including a possible O(N) answer buffer. C++ optimized reserves its fixed maximum-capacity array; it is bounded by Nmax = 1000, not a streaming constant-space algorithm in variable dictionary size. Whole-input readers additionally retain O(I) input bytes, where I includes any whitespace. The scan itself needs O(1) extra state beyond retained input and output.

## Optimized solutions

The optimized C++ solution keeps the two-letter entries in a local array
of three-byte C strings instead of `std::string`, reads them with
`scanf("%2s")` and prints them with `puts`: 120 KB instead of 392 KB,
with the same time.

The optimized Java solution stores two-letter entries in byte arrays, reads 256-byte blocks and writes one answer array, without Scanner or dictionary strings. Its own Accepted #11303759 records 0.109 s / 392 KB, while the simple Java #11287558 records 0.093 s / 1804 KB: less memory and higher recorded time, not equal time. The optimized Rust stores byte pairs and uses a small BufWriter: 0.015 s / 196 KB versus 0.046 s / 236 KB. These are separate observed runs, not a guarantee of speedup on every execution.

`1545_implementation_optimized.py`. Keep the dictionary filter and preserve its order and duplicate entries. Split raw bytes, match the one-letter prefix with startswith and join matching entries as bytes. No decoded dictionary or separate list of matched text strings is retained, but the token list, sliced references and joined answer still use O(N) storage because entries have length two. Time O(N). The standalone judge program explicitly flushes stdout before os._exit(0), skipping normal interpreter finalization. Its own Accepted measures the memory gain. The exit change alone does not improve asymptotic complexity, and its runtime benefit is not a portable guarantee. The simple version remains unchanged.

Compared with `1545_implementation.py`: time 0.062 s → 0.14 s; memory 460 KB → 216 KB.

## Language notes

Use the shared [rating criteria](../../RATING_CRITERIA.md): top ten or top 15% for all five families; below 1024 KB compare time only. With 1–10 eligible rivals on the exact compiler, replace ranks by the robust first/second/third reference and the 15% allowance, with at least one displayed timer tick for time. Rival runs below 0.015 s are excluded before cohort selection; a candidate time below 0.015 s is instead floored to 0.015 s. Ties share a rank. A 30% improvement or a separate first-place language target is not a current admission route.

The unchanged simple C++, Go and CPython files already provide qualifying coverage; Java and Rust use their distinct optimized files. The separate optimized Python Accepted used PyPy and remains marked because its recorded time misses the shared target, even though its memory is lower. With its memory below 1024 KB only time is compared. Preserve both meaningful Python implementations and do not substitute the faster base’s metrics onto the PyPy source.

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
| [1545_implementation_optimized.java](1545_implementation_optimized.java) | Java 1.8 | implementation | O(N) | AC | 0.109 s | 392 KB | 11303759 |
| [1545_implementation_optimized.rs](1545_implementation_optimized.rs) | Rust 1.75 x64 | implementation | O(N) | AC | 0.015 s | 196 KB | 11303760 |
| [1545_implementation_optimized.py](1545_implementation_optimized.py) \* | PyPy 3.10 x64 | implementation | O(N) | AC | 0.14 s | 216 KB | 11324837 |

\* Accepted; the rating target is not yet met. This version may be optimized further.
