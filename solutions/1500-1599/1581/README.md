# 1581. Run-Length Description

[Timus 1581](https://acm.timus.ru/problem.aspx?space=1&num=1581) · difficulty 41 · implementation

Original problem by Alex Samsonov, from the USU Junior Contest (the Fourteenth Open Team Programming Contest for Schoolchildren of the Sverdlovsk Region), October 2007.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

A sequence of 1 ≤ N ≤ 1000 numbers from 1 to 10 is dictated as runs: for
each run of equal numbers, first how many there are and then which
number. Print the dictated numbers.

Time limit: 1 second. Memory limit: 64 MB.

## Input

The first line contains N. The second contains all N integers separated by spaces.

## Output

The lengths and values of the runs, in order, on one line.

## Checking

Repository tests compare the complete output after stripping trailing whitespace only. Print run-length/value pairs in order on one line, separated by single spaces. Leading whitespace, changed internal spacing, missing pairs and extra tokens remain significant.

## Examples

### Example 1

Input:

```
9
10 10 1 1 1 10 2 2 10
```

Output:

```
2 10 3 1 1 10 2 2 1 10
```

## Solution

Walk through the numbers and cut them into maximal runs of equal
values; for each run print its length and then its value. `O(N)`.

Pitfalls:

- a run may be the whole sequence, up to 1000 long (test 05);
- equal values separated by at least one different value form separate runs (test 04);
- 10 is one number, so read numbers, not characters.

All teaching files retain O(N) numbers. C++ prints directly; Go/Java/Python/Rust also collect O(N) output data, and whole-input Python/Rust retain O(I) input text. Python materializes one run at a time with list(run), at most N elements. The streaming Java/Rust algorithms keep O(1) numeric state: Java still accumulates O(N) answer characters with a fixed 1024-byte input buffer, while Rust streams through a fixed 1024-byte BufWriter. The separate Go parsing variant still stores the O(N) numbers and output strings; its 8192-byte refillable input does not make its total memory constant. Every variant does O(N) processing (plus O(I) input scan).

The basic streaming Rust alternative parses locked input bytes and writes through BufWriter without storing the sequence. Its recorded run uses less memory but more time than basic Rust, so it remains a basic alternative.

## Optimized solutions

Optimized Java parses a stream of runs through a 1024-byte input buffer, without retaining the sequence, and accumulates the formatted answer in StringBuilder. Optimized Go specializes integer parsing and output while retaining its number and output collections. Both record lower time and memory than their readable versions; this does not establish a portable speedup.

## Language notes

Use the shared [rating criteria](../../RATING_CRITERIA.md): top ten or top 15% for all five families; below 1024 KB compare time only. With 1–10 eligible rivals on the exact compiler, replace ranks by the robust first/second/third reference and the 15% allowance, with at least one displayed timer tick for time. Rival runs below 0.015 s are excluded before cohort selection; a candidate time below 0.015 s is instead floored to 0.015 s. Ties share a rank.

The simple C++, Go, Python and Rust implementations already supply qualifying coverage; Java uses its separate streaming version. Alternative Go specializes integer parsing and string output but retains the ordinary number and output collections. Both Rust versions meet their applicable time criterion; memory alone is not evidence of faster computation.

Current table roles follow the [implementation policy](../../IMPLEMENTATION_POLICY.md). The basic table preserves readable solutions and useful different algorithms; a qualifying basic already closes its language. Separate optimized rows are selected by recorded time first and lower memory at equal time. Historical tuning names do not override the table roles.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1581_implementation.cpp](1581_implementation.cpp) | G++ 13.2 x64 | implementation | O(N) | AC | 0.015 s | 196 KB | 11287897 |
| [1581_implementation.go](1581_implementation.go) | Go 1.14 x64 | implementation | O(N) | AC | 0.031 s | 1268 KB | 11287898 |
| [1581_implementation.java](1581_implementation.java) | Java 1.8 | implementation | O(N) | AC | 0.125 s | 2404 KB | 11287900 |
| [1581_implementation.py](1581_implementation.py) | Python 3.12 x64 | implementation | O(N) | AC | 0.062 s | 372 KB | 11303372 |
| [1581_implementation.rs](1581_implementation.rs) | Rust 1.75 x64 | implementation | O(N) | AC | 0.015 s | 308 KB | 11303373 |
| [1581_implementation_parsing.rs](1581_implementation_parsing.rs) | Rust 1.75 x64 | implementation | O(N) | AC | 0.031 s | 208 KB | 11303625 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1581_implementation_optimized.java](1581_implementation_optimized.java) | Java 1.8 | implementation | O(N) | AC | 0.093 s | 436 KB | 11303624 |
| [1581_implementation_parsing_optimized.go](1581_implementation_parsing_optimized.go) | Go 1.14 x64 | implementation, parsing | O(N) | AC | 0.015 s | 1044 KB | 11328906 |
