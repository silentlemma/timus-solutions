# 2035. Splitting a total under two upper bounds

[Timus 2035](https://acm.timus.ru/problem.aspx?space=1&num=2035) · difficulty 78 · math

Original problem by Kirill Borozdin, from the Ural Regional Team Programming Contest 2014.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

Given integers `X,Y,C` with `0 ≤ X,Y,C ≤ 1000000000`, find any integers
`A,B` satisfying `0 ≤ A ≤ X`, `0 ≤ B ≤ Y` and `A+B=C`.
Time limit: 0.5 seconds; memory limit: 64 MB.

## Input

One line with `X Y C`. There is one instance and no test-count prefix.

## Output

Any valid pair `A B`, or the exact word `Impossible` if no pair exists.
The pair `0 0` is valid when `C=0`.

## Checking

The local checker requires one answer line, allowing its final LF or CRLF. It accepts any two integer summands satisfying both bounds and their requested sum, or the exact word Impossible only when no such pair exists. Spaces and horizontal tabs are allowed within the line and at its ends; other control-character separators are rejected.

## Examples

```
6 11 13
```

```
4 9
```

```
8 14 25
```

```
Impossible
```

The first example allows 4+9=13 within bounds 6 and 11; the greedy code may instead print 6 7, which is equally valid. In the second, the combined capacity is only 8+14=22, below 25, so no pair exists.

## Solution

Take A as large as possible, A = min(X, C), and B = C − A. If B ≤ Y,
the pair works; otherwise no pair does, because any other A is smaller
and only makes B larger. `O(1)`.

Pitfalls:

- A = X alone may exceed C and make B negative;
- zero summands are allowed, and any valid pair is accepted.

## Optimized solutions

The Python alternative keeps A=min(X,C), B=C-A and rejects only B>Y. C=0 yields0 0. It inlines the solve/main wrappers and parses raw byte tokens, with bounded O(1) arithmetic state and additional O(I) input storage. It flushes stdout before os._exit(0); this changes process finalization and does not guarantee portable time or memory savings. The readable version remains.

optimized Rust implementation. Keep the bounded-summand construction A=min(X,C), B=C-A. These values are nonnegative and A<=X; if B>Y no feasible pair exists, otherwise emit it. C=0 correctly gives 0 0. This uses only the three input values and a few bounded integers, O(1) time and state. Read the three signed i64 values directly and emit numbers without the input String and formatted output. The nonnegative statement domain keeps every subtraction safe. The Rust variant reads and writes through the C runtime, without retaining a decoded input String or building a formatted output String. The simple Accepted source is preserved.

The C++ alternative reads the three numbers with a direct getchar parser instead of iostream, preserving the bounded-summand construction and constant numeric state.

## Language notes

The shared [rating criteria](../../RATING_CRITERIA.md) apply to all families: ordinary top ten or top 15%, replaced by the prescribed reference/tick comparison for 1–10 exact-version rivals, and memory waived when our usage is below 1024 KB. Exclude foreign times below 0.015 s before counting/cohort selection; floor only our own faster times. There is no separate first-place or 30% improvement admission rule.

The basic CPython already supplies qualifying Python coverage under the shared policy. The distinct PyPy alternative remains Accepted but starred because its time misses the target; lower memory does not waive time. C++ and Rust have qualifying bases and distinct alternatives, and the Java and Go bases qualify too. Go uses a small exact-version cohort and compares both metrics. Rust explicitly falls back to older versions of the same family because no current-version rivals are available; this is ordinary numerical ranking, not an invented exact-version reference.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|------------|
| [2035_math.cpp](2035_math.cpp) | G++ 13.2 x64 | math | O(1) | AC | 0.015 s | 400 KB | 11293165 |
| [2035_math.go](2035_math.go) | Go 1.14 x64 | math | O(1) | AC | 0.046 s | 1088 KB | 11293168 |
| [2035_math.java](2035_math.java) | Java 1.8 | math | O(1) | AC | 0.109 s | 492 KB | 11303531 |
| [2035_math.py](2035_math.py) | Python 3.12 x64 | math | O(1) | AC | 0.078 s | 436 KB | 11293171 |
| [2035_math.rs](2035_math.rs) | Rust 1.75 x64 | math | O(1) | AC | 0.031 s | 228 KB | 11293174 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|------------|
| [2035_math_optimized.cpp](2035_math_optimized.cpp) | G++ 13.2 x64 | math | O(1) | AC | 0.015 s | 100 KB | 11303670 |
| [2035_math_optimized.py](2035_math_optimized.py) \* | PyPy 3.10 x64 | math | O(1) | AC | 0.14 s | 200 KB | 11324848 |
| [2035_math_optimized.rs](2035_math_optimized.rs) | Rust 1.75 x64 | math | O(1) | AC | 0.046 s | 68 KB | 11324857 |

\* Accepted; the rating target is not yet met. This version may be optimized further.
