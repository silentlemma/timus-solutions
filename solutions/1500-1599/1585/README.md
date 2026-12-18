# 1585. Most Frequent Penguin Species

[Timus 1585](https://acm.timus.ru/problem.aspx?space=1&num=1585) · difficulty 38 · implementation

Original problem by Vladimir Yakovlev, from the ACM ICPC 2007–2008 NEERC Eastern Subregional Contest, Yekaterinburg, October 27, 2007.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

A notebook lists 1 ≤ N ≤ 1000 penguins, each as "Emperor Penguin", "Little
Penguin" or "Macaroni Penguin". Print the kind that occurs most often;
it is unique.

Time limit: 1 second. Memory limit: 64 MB.

## Input

N, then one kind per line.

## Output

The most frequent kind.

## Checking

Repository tests compare the complete output after stripping trailing whitespace only. Print exactly one of Emperor Penguin, Little Penguin or Macaroni Penguin with its capital letters and one internal space. Leading whitespace, altered internal text and extra tokens remain significant; the maximum count is guaranteed unique.

## Examples

### Example 1

Input:

```
8
Emperor Penguin
Little Penguin
Emperor Penguin
Macaroni Penguin
Little Penguin
Emperor Penguin
Little Penguin
Little Penguin
```

Output:

```
Little Penguin
```

## Solution

Count the records by their first word and print the kind with the
largest count, followed by "Penguin". `O(N)`.

Pitfalls:

- every record has a space inside, so it is either read as a whole line
  or as two words;
- a kind may be missing entirely (test 03).

Only three species exist, so counters/maps and stored species names take O(1) auxiliary state.

Storage facts for the retained implementations, including input and output: C++/Go/Java (basic): `O(1)`; Python/Rust (basic): `O(I)`; C++/Java (separate retained alternative): `O(1)`. Here I is the input byte count and N the number of species names. Bounded species names give I = Θ(N): whole-input Python and Rust use Θ(N) storage, while streaming implementations and the three counters use O(1). The mathematical algorithm and the time bounds in the solution tables are unchanged.

## Optimized solutions

The three species start with distinct capitals E, L and M. Neither the word Penguin nor the digits of N contain those capitals, so counting them over the input counts the species exactly. Optimized C++ uses getchar and puts instead of parsing words with iostream. Optimized Java counts the capitals while reading fixed 256-byte blocks. The promised unique maximum determines the answer.

The recorded C++ runs tie on time, while the direct-counting version uses less memory. The recorded Java alternative uses both less time and less memory. These measurements do not establish a portable speedup: counting capitals relies on the fixed spelling of the three allowed species names.

## Language notes

Use the shared [rating criteria](../../RATING_CRITERIA.md): top ten or top 15% for all five families; below 1024 KB compare time only. With 1–10 eligible rivals on the exact compiler, replace ranks by the robust first/second/third reference and the 15% allowance, with at least one displayed timer tick for time. Rival runs below 0.015 s are excluded before cohort selection; a candidate time below 0.015 s is instead floored to 0.015 s. Ties share a rank.

The readable basic implementations already provide source-verified qualifying coverage for Python; a separate fast file is not required for those families. The current solution tables retain each remaining implementation's own Accepted and paired measurements.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|------------|
| [1585_implementation.cpp](1585_implementation.cpp) | G++ 13.2 x64 | implementation | O(N) | AC | 0.015 s | 388 KB | 11287935 |
| [1585_implementation.go](1585_implementation.go) | Go 1.14 x64 | implementation | O(N) | AC | 0.015 s | 1132 KB | 11287937 |
| [1585_implementation.java](1585_implementation.java) | Java 1.8 | implementation | O(N) | AC | 0.171 s | 4576 KB | 11287943 |
| [1585_implementation.py](1585_implementation.py) | Python 3.12 x64 | implementation | O(N) | AC | 0.062 s | 512 KB | 11287941 |
| [1585_implementation.rs](1585_implementation.rs) | Rust 1.75 x64 | implementation | O(N) | AC | 0.015 s | 440 KB | 11287944 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|------------|
| [1585_implementation_optimized.cpp](1585_implementation_optimized.cpp) | G++ 13.2 x64 | implementation | O(N) | AC | 0.015 s | 88 KB | 11303626 |
| [1585_implementation_optimized.java](1585_implementation_optimized.java) | Java 1.8 | implementation | O(N) | AC | 0.109 s | 328 KB | 11303761 |
