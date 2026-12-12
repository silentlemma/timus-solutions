# 1224. Turns of a robot that sweeps a rectangle in a spiral

[Timus 1224](https://acm.timus.ru/problem.aspx?space=1&num=1224) · difficulty 65 · math

Original problem from the Central Russia regional quarterfinal of the ACM ICPC 2002–2003, Rybinsk, October 2002.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

A robot starts at the top left cell of a field of `N` rows and `M`
columns, both up to `2³¹ − 1`, heading right, and covers every cell along
a clockwise spiral that winds towards the middle. Count its turns.

Time limit: 1 second. Memory limit: 64 MB.

## Input

Two positive integers, in order: rows `1 ≤ N ≤ 2³¹ − 1` and columns `1 ≤ M ≤ 2³¹ − 1`.

## Output

The number of turns.

## Checking

Repository tests compare the output tokens exactly; whitespace between tokens is insignificant.

## Examples

### Example 1

Input:

```
5 2
```

Output:

```
3
```

## Acceptance update

The solution tables identify the current source-matched Accepted results. Each row takes its time and memory together from that single submission. Readable basic versions are preserved.

## Solution

The path alternates horizontal and vertical runs, starting with a
horizontal one, and turns once between two runs. Each horizontal run
uses up a row and each vertical run a column, as the spiral peels the
field from the outside.

If `N ≤ M`, the rows run out first, after `N` horizontal and `N − 1`
vertical runs, which is `2N − 1` runs and `2(N − 1)` turns. Otherwise the
columns run out first, after `M` runs of each kind: `2M` runs and
`2M − 1` turns. `O(1)`.

Pitfalls:

- a single row needs no turn at all, but a single column with `N > 1` needs one,
  since the robot starts heading right;
- the answer reaches about `4.3·10⁹`, beyond signed 32-bit integers.

A direct robot simulation provides an independent way to validate the formula on small fields. The bundled runner uses stored expected answers and the declared basic C++ formula as the reference for generated inputs; it does not itself run a separate exhaustive simulation.

## Optimized solutions

Optimized Java reads input in 1 KB blocks and parses the two dimensions manually instead of using Scanner. It keeps the same formula and wide answer arithmetic.

Optimized Python keeps the same spiral-turn formula and bounded integer arithmetic. It reads byte tokens from the complete input, flushes stdout and calls os._exit(0). Both Python readers retain input bytes/tokens, so storage includes O(I) for I input bytes beyond constant arithmetic state. This changes I/O and process finalization rather than the spiral algorithm, with no portable performance guarantee.

optimized Rust implementation. Keep the spiral-turn formula: 2*(N-1) when N<=M, otherwise 2*M-1. It handles a single row or column without simulation. The result can exceed signed 32-bit range for the stated dimensions, so Rust uses i64 and Python exact integers. O(1) bounded arithmetic and storage. Retain only the two dimensions and answer rather than the input String and value vector. The Rust variant reads and writes through the C runtime, without retaining a decoded input String or building a formatted output String. The simple Accepted source is preserved.

Under the shared timer floor, paired comparisons are: Java: lower time and memory; Python: lower time at the cost of more memory; Rust: equal time with less memory. These are judge observations, not a portable speed guarantee.

## Language notes

Use the shared [rating criteria](../../RATING_CRITERIA.md) and source-matched receipts. Qualifying basic code closes a language without requiring a duplicate optimized file. Teaching versions need Accepted but need not meet performance targets unless they supply the qualifying coverage. The memory waiver and exact-compiler or same-language fallback comparisons follow the shared criteria.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|------------|
| [1224_math.cpp](1224_math.cpp) | G++ 13.2 x64 | math | O(1) | AC | 0.001 s | 112 KB | 11340020 |
| [1224_math.go](1224_math.go) | Go 1.14 x64 | math | O(1) | AC | 0.031 s | 1052 KB | 11340021 |
| [1224_math.java](1224_math.java) | Java 1.8 | math | O(1) | AC | 0.109 s | 1572 KB | 11340022 |
| [1224_math.py](1224_math.py) | Python 3.12 x64 | math | O(1) | AC | 0.078 s | 328 KB | 11340027 |
| [1224_math.rs](1224_math.rs) | Rust 1.75 x64 | math | O(1) | AC | 0.015 s | 212 KB | 11340030 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|------------|
| [1224_math_optimized.java](1224_math_optimized.java) | Java 1.8 | math | O(1) | AC | 0.093 s | 332 KB | 11340034 |
| [1224_math_optimized.py](1224_math_optimized.py) | Python 3.12 x64 | math | O(1) | AC | 0.062 s | 660 KB | 11327019 |
| [1224_math_optimized.rs](1224_math_optimized.rs) | Rust 1.75 x64 | math | O(1) | AC | 0.015 s | 56 KB | 11324853 |
