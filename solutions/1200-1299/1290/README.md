# 1290. Sorting by Double Conjugation

[Timus 1290](https://acm.timus.ru/problem.aspx?space=1&num=1290) · difficulty 80 · sorting

Original problem: folklore (prepared by Den Raskovalov), from the Ninth Open Team Programming Contest for Schoolchildren, March 13, 2004.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

A slow function takes N ≤ 25 000 positive integers, each at most
25 000. It prints how many of them are at least 1, then how many are
greater than 1, greater than 2 and so on, stopping before the first 0.
The printed numbers are read back as a new array and the same step is
applied once more; the second list is the result. Produce that result
quickly.

For 7 2 7 4 the first list is 4 4 3 3 2 2 2 and the second is 7 7 4 2.

Time limit: 1 second. Memory limit: 64 MB.

## Input

N, then the N numbers, one per line. N may be 0.

## Output

The resulting numbers, one per line.

## Checking

Repository tests compare the output tokens exactly; whitespace between tokens is insignificant.

## Examples

### Example 1

Input:

```
4
7
2
7
4
```

Output:

```
7
7
4
2
```

## Solution

Picture the numbers as rows of cells: the number p is a row of p cells,
all rows aligned on the left. The j-th printed number counts the rows
that reach column j, so the first list is the length of each column:
the picture turned on its side (the conjugate partition). Turning it a
second time gives back the rows, from the longest to the shortest.

So the function simply sorts the array in descending order. The values
are at most 25 000, so a counting sort is enough: count each value,
then print the values from 25 000 down to 1, each as many times as it
occurred. Set `M = 25000`, let `I` and `Z` be input and output bytes,
and `B` fixed I/O buffers. Counting and emission take `O(N+M)` time
for the bounded five-digit values, or `O(I+N+M+Z)` including byte work.
Simple C++ and Go use `O(M+B)` auxiliary space without retaining the
whole input or output. Java builds the output, using `O(M+Z+B)`.
Simple Python retains input tokens and an answer list/string:
`O(M+I+N+Z+B)`. Simple Rust retains input but streams output, so uses
`O(M+I+B)`. Under the specified format, the last three are `O(M+N+B)`.

Pitfalls:

- with N = 0 the output is empty (test 02);
- equal numbers all come back (tests 04 and 06).

The manifest-driven tests compare output tokens. Stored cases use their saved `.out` files; generated expectations are produced by basic C++ implementation, the declared counting-sort reference. The double-conjugation identity is justified by the mathematical argument above.

## Optimized solutions

Optimized C++ and Python use 16-bit counters, safe because each
frequency is at most `N ≤ 25000`. C++ parses 8 KB blocks instead of
`scanf`, formats one value’s line into an 8-byte array, then writes
it as often as needed: `O(M+B)` storage. Python reads 4 KB chunks,
keeps one unfinished token and counters in `array("H")`, then writes
a repeated line string for each value. That temporary can contain
`F` lines, where `F` is the maximum frequency, giving `O(M+B+F)`
peak auxiliary space, up to `O(M+B+N)`. It builds one bucket at a time; when all values are equal, that bucket
is the entire answer. The output temporary is not bounded by the input chunk.

optimized Rust implementation. Keep counting sort, but use one fixed array of M+1 u16 counters, M=25000, rather than usize counters and a retained input String. A frequency is at most N<=25000, so u16 is sufficient. Descend through all M values and emit each occurrence, including the empty N=0 case. Time O(N+M), explicit counter storage 50002 bytes plus constant state. The Rust variant reads and writes through the C runtime, without retaining a decoded input String or building a formatted output String. The simple Accepted source is preserved.

Recorded comparisons: C++: lower time and memory; Python: lower time and memory; Rust: equal time with less memory. These are paired judge observations, not a portable speed guarantee.

## Language notes

The shared [rating criteria](../../RATING_CRITERIA.md) apply to every language: ordinary top ten or top 15% for required metrics, replaced by the exact-compiler reference rule for 1–10 eligible rival submissions. Below 1024 KB only time is required. Rival times below `0.015 s` are excluded; only our own time uses that floor.

The saved audit qualifies both Rust versions by ordinary time ranking, as well as optimized C++ and Python. Java passes ordinary comparisons on both metrics; Go passes the sparse exact-compiler comparison on both. Separate basic C++ and Python remain readable teaching versions. Rust's fixed u16 counters occupy50002 bytes plus bounded C-runtime I/O and numeric scratch storage, O(M+B) auxiliary space. This uses saved audit evidence, not live ranks or memory savings as an admission exception.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|------------|
| [1290_sorting.cpp](1290_sorting.cpp) | G++ 13.2 x64 | sorting | O(N + 25000) | AC | 0.031 s | 280 KB | 11284563 |
| [1290_sorting.go](1290_sorting.go) | Go 1.14 x64 | sorting | O(N + 25000) | AC | 0.031 s | 1384 KB | 11284564 |
| [1290_sorting.java](1290_sorting.java) | Java 1.8 | sorting | O(N + 25000) | AC | 0.125 s | 2056 KB | 11284571 |
| [1290_sorting.py](1290_sorting.py) | Python 3.12 x64 | sorting | O(N + 25000) | AC | 0.109 s | 4732 KB | 11284569 |
| [1290_sorting.rs](1290_sorting.rs) | Rust 1.75 x64 | sorting | O(N + 25000) | AC | 0.015 s | 724 KB | 11284575 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|------------|
| [1290_sorting_optimized.cpp](1290_sorting_optimized.cpp) | G++ 13.2 x64 | sorting | O(N + 25000) | AC | 0.015 s | 144 KB | 11335766 |
| [1290_sorting_optimized.py](1290_sorting_optimized.py) | Python 3.12 x64 | sorting | O(N + 25000) | AC | 0.078 s | 880 KB | 11303589 |
| [1290_sorting_optimized.rs](1290_sorting_optimized.rs) | Rust 1.75 x64 | sorting | O(N+M), M=25000 | AC | 0.015 s | 100 KB | 11324858 |
