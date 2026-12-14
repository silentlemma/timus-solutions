# 1100. A results table sorted the way a bubble sort would

[Timus 1100](https://acm.timus.ru/problem.aspx?space=1&num=1100) · difficulty 44 · sorting

Original problem by Pavel Atnashev, from the Tetrahedron Team Contest, May 2001.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

`N` teams (`1 < N ≤ 150 000`) are given as pairs of a unique ID
(`1 ≤ ID ≤ 10^7`) and a number of solved problems `M` (`0 ≤ M ≤ 100`).
The old software sorted them with a bubble sort that swaps neighbours
while `A[i] < A[i+1]` by `M`. Print the same table, but fast.

Time limit: 1 second. Memory limit: 16 MB.

## Input

`N`, then `N` lines with `ID` and `M`.

## Output

`N` lines with `ID` and `M` in the order the bubble sort gives.

## Checking

The output is compared token by token; extra whitespace does not matter.

## Examples

### Example 1

Input:

```
7
42 3
17 5
91 3
8 0
66 5
23 1
54 3
```

Output:

```
17 5
66 5
42 3
91 3
54 3
23 1
8 0
```

## Solution

The bubble sort only swaps neighbours with different scores, so two
teams with equal `M` never pass each other: the result is a stable sort
by `M` in decreasing order. Since `M` takes only 101 values, a counting
sort does it in one pass: put each team into the bucket of its score in
input order, then print the buckets from 100 down to 0. `O(N)`.

Stable buckets/prefix placement retain O(N+101) IDs, scores and counting
state. Java may keep both input and reordered arrays, still O(N) words.
Full input text and accumulated output add O(I+P) bytes in versions
that retain them, especially simple Rust. Optimized buffered writers
keep fixed I/O storage rather than the whole output. Python ID arrays
remain O(N), while its output chunk size is bounded.

Pitfalls:

- an unstable sort mixes up teams with equal scores, which changes the
  answer;
- the memory limit is 16 MB, so the teams are stored compactly and, in
  Python, the input is read line by line and the output is written in
  chunks;
- 150 000 lines of output need buffered writing.

The answers were checked against the bubble sort itself for up to 300
teams and against a library stable sort for larger tables.

## Optimized solutions

The optimized C++, Java and Rust implementations parse and format numbers directly through fixed 8 KB buffers, replacing scanf/printf, StreamTokenizer/PrintWriter or String parsing and writeln!. This bounds I/O storage without attributing whole-program timing to any single phase. The counting sort and stable order are unchanged. Java stores scores as bytes because they are at most 100; the team arrays and buckets remain separate from the bounded I/O buffers.

## Language notes

- Go reads the words with `bufio.Scanner` instead of `fmt.Scan`: the input
  has up to 150 000 team records, or 150 001 lines including the header.
- Python keeps the IDs in `array("i")` buckets, four bytes each.
- Java does a stable counting sort with prefix sums over the scores
  instead of lists.

Current paired comparisons with the shared time floor: C++: lower recorded time and memory; Java: lower recorded time and memory; Rust: lower recorded time and memory. These are whole-process observations, separate from the asymptotic storage bounds above; they do not establish causal or repeatable general speedups.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|------------|
| [1100_sorting.cpp](1100_sorting.cpp) | G++ 13.2 x64 | sorting | O(N) | AC | 0.265 s | 1404 KB | 11279152 |
| [1100_sorting.go](1100_sorting.go) | Go 1.14 x64 | sorting | O(N) | AC | 0.062 s | 6852 KB | 11303071 |
| [1100_sorting.java](1100_sorting.java) | Java 1.8 | sorting | O(N) | AC | 0.218 s | 6844 KB | 11279155 |
| [1100_sorting.py](1100_sorting.py) | Python 3.12 x64 | sorting | O(N) | AC | 0.234 s | 3308 KB | 11279154 |
| [1100_sorting.rs](1100_sorting.rs) | Rust 1.75 x64 | sorting | O(N) | AC | 0.062 s | 6528 KB | 11279156 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|------------|
| [1100_sorting_optimized.cpp](1100_sorting_optimized.cpp) | G++ 13.2 x64 | sorting | O(N) | AC | 0.031 s | 1376 KB | 11340820 |
| [1100_sorting_optimized.java](1100_sorting_optimized.java) | Java 1.8 | sorting | O(N) | AC | 0.109 s | 1772 KB | 11340824 |
| [1100_sorting_optimized.rs](1100_sorting_optimized.rs) | Rust 1.75 x64 | sorting | O(N) | AC | 0.046 s | 1716 KB | 11337911 |
