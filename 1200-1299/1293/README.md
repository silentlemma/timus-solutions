# 1293. Coating Both Faces

[Timus 1293](https://acm.timus.ru/problem.aspx?space=1&num=1293) · difficulty 14 · math

Original problem by Den Raskovalov, from the Ninth Open Team Programming Contest for Schoolchildren, March 13, 2004.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

**Current Accepted receipts.** These revised files now have their own source-matched Accepted: `1293_math_optimized.go` — #11334924, 0.015 s / 260 KB; `1293_math_optimized.rs` — #11334937, 0.001 s / 52 KB. The tables use the time and memory from each single listed submission. Comparisons and rank observations labelled historical below refer to earlier receipts and do not override the current tables. Readable basic versions remain.

**Current rating check (saved cohorts).** Covered language families: cpp, go, java, python, rust. Memory below 1024 KB is ignored; at or above 1024 KB both time and memory are checked. Basic teaching versions are retained regardless of speed when another source covers the language.

## Task

N rectangular panels of A by B metres must be coated on both sides,
and one square metre takes one nanogram of coating
(1 ≤ N, A, B ≤ 100). How many nanograms are needed?

Time limit: 1 second. Memory limit: 64 MB.

## Input

Three integers N, A and B on one line, each in `[1, 100]`.

## Output

The number of nanograms.

## Checking

Repository tests compare the output tokens exactly; whitespace between tokens is insignificant.

## Examples

### Example 1

Input:

```
3 4 7
```

Output:

```
168
```

## Solution

Each panel has two sides of A · B square metres, so the answer is
2 · N · A · B. `O(1)`.

Pitfalls:

- both sides count: forgetting the factor 2 gives 84 instead of 168 on
  our example (test 01);
- the largest answer is 2 000 000, which fits easily in 32 bits
  (test 03).

## Optimized solutions

All versions compute the same exact integer area `2*N*A*B`, at most 2000000.
The simple formula versions remain; improvements concern I/O and runtime overhead.

**Historical measurements.** Go uses `syscall.Read/Write` and fixed 64-byte input/output buffers instead
of formatted `fmt` scanning/printing. Reads retry EINTR; writes handle
partial progress and EINTR. previous paired receipts are base #11284602
`0.031 s / 1152 KB`, optimized #11326972 `0.015 s / 272 KB`:
51.6% less time and 76.4% less memory. A previously documented comparison
`0.031 s / 1152 KB → 0.031 s / 796 KB` has no identified optimized file
or submission here; it is historical and is not evidence for the previous Go file.
The 20 November 2026 Go ranks 1/32 for both metrics are also historical;
the frozen source-bound audit now records time rank 1/30.

Python actually calls `open(0, "rb", buffering=0).read().split()`, reading
the whole input and allocating a list of byte tokens. `map(int, ...)` then
unpacks exactly three integers. It does not use a streaming numeric parser.
With input length I, reading/splitting uses `O(I)` time and auxiliary space;
the arithmetic itself is `O(1)`. For the three bounded-width numbers in
the specified format the program is `O(1)`, but arbitrary whitespace
padding would increase I. It prints, flushes stdout, then calls `os._exit(0)`.
The exit behavior does not change the algorithm or guarantee a speed gain.

**Historical measurements.** The selected unchanged Python file has CPython 3.12 #11327023
`0.062 s / 596 KB`; base #11284604 is `0.078 s / 344 KB`.
Thus the selected run is faster and uses more memory. The same file's
earlier documented PyPy 3.10 #11324826 is `0.109 s / 188 KB`: that run
uses less memory but is slower than the base. These pairs cannot be mixed.
The 20 November Python cohort ranks 35/1017 (time), 897/1017 (memory)
describe the selected CPython run. Earlier PyPy ranks 935/1017 and 3/1017
are historical. No duplicate source is needed for another compiler run.

**Historical measurements.** Rust uses C-runtime `getchar`/`putchar`, direct integer conversion and a
fixed 20-byte digit array, avoiding the base input String/value vector.
Base #11284608 is `0.031 s / 224 KB`; optimized #11324850 is
`0.015 s / 48 KB`. Its earlier ranks 1/12 for both metrics are historical.
Java reads `System.in` byte by byte instead of `Scanner`: base #11284606
`0.093 s / 1596 KB`, optimized #11303733 `0.093 s / 312 KB`.
Buffered/streamed fast Go, Java and Rust use bounded auxiliary I/O storage.

## Language notes

The shared [rating criteria](../../RATING_CRITERIA.md) apply equally to
all languages: ordinary top ten or top 15% for the required metrics,
replaced by the reference comparison with 1–10 eligible same-compiler rivals.
Below 1024 KB only time is required. Rival times below `0.015 s` are
excluded; only our own time is raised to that floor for comparison.
Raw Accepted pairs stay unchanged. There is no ID/date cutoff, separate
first-place requirement or admission merely for a 30% improvement.

**Historical measurements.** The saved source-bound audit admits C++ and all four optimized files.
CPython #11327023 has time rank 35/1017, within top 15%; there is no
separate language target or stale star to satisfy. Both Rust versions
pass the nine-rival exact-compiler time limit `0.031 s`. Simple Go,
Java and Python remain meaningful teaching files despite missing their
required comparisons. All source bytes, comments and Accepted cells are preserved.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|------------|
| [1293_math.cpp](1293_math.cpp) | G++ 13.2 x64 | math | O(1) | AC | 0.015 s | 124 KB | 11303289 |
| [1293_math.go](1293_math.go) | Go 1.14 x64 | math | O(1) | AC | 0.031 s | 1152 KB | 11284602 |
| [1293_math.java](1293_math.java) | Java 1.8 | math | O(1) | AC | 0.093 s | 1596 KB | 11284606 |
| [1293_math.py](1293_math.py) | Python 3.12 x64 | math | O(1) | AC | 0.078 s | 344 KB | 11284604 |
| [1293_math.rs](1293_math.rs) | Rust 1.75 x64 | math | O(1) | AC | 0.031 s | 224 KB | 11284608 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|------------|
| [1293_math_optimized.java](1293_math_optimized.java) | Java 1.8 | math | O(1) | AC | 0.093 s | 312 KB | 11303733 |
| [1293_math_optimized.go](1293_math_optimized.go) | Go 1.14 x64 | math | O(1) | AC | 0.015 s | 260 KB | 11334924 |
| [1293_math_optimized.py](1293_math_optimized.py) | Python 3.12 x64 | math | O(1) | AC | 0.062 s | 596 KB | 11327023 |
| [1293_math_optimized.rs](1293_math_optimized.rs) | Rust 1.75 x64 | math | O(1) | AC | 0.001 s | 52 KB | 11334937 |
