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

`2035_math_optimized.py`. Keep the bounded-summand construction A=min(X,C), B=C-A. These values are nonnegative and A<=X; if B>Y no feasible pair exists, otherwise emit it. C=0 correctly gives 0 0. This uses only the three input values and a few bounded integers, O(1) time and state. Inline the former solve/main wrappers and parse raw byte tokens; there is no new feasibility algorithm. The standalone judge program explicitly flushes stdout before os._exit(0), skipping normal interpreter finalization. Its own Accepted measures the memory gain. The exit change alone does not improve asymptotic complexity, and its runtime benefit is not a portable guarantee. The simple version remains unchanged.

Compared with `2035_math.py`: time 0.078 s → 0.14 s; memory 436 KB → 200 KB.

`2035_math_optimized.rs`. Keep the bounded-summand construction A=min(X,C), B=C-A. These values are nonnegative and A<=X; if B>Y no feasible pair exists, otherwise emit it. C=0 correctly gives 0 0. This uses only the three input values and a few bounded integers, O(1) time and state. Read the three signed i64 values directly and emit numbers without the input String and formatted output. The nonnegative statement domain keeps every subtraction safe. The Rust variant reads and writes through the C runtime, without retaining a decoded input String or building a formatted output String. The simple Accepted source is preserved.

Compared with `2035_math.rs`: time 0.031 s → 0.046 s; memory 228 KB → 68 KB.

The optimized C++ solution parses the three numbers by hand with
`getchar` instead of `iostream`: 100 KB instead of 400 KB, with the same
time.

## Language notes

The shared [rating criteria](../../RATING_CRITERIA.md) apply to all families: ordinary top ten or top 15%, replaced by the prescribed reference/tick comparison for 1–10 exact-version rivals, and memory waived when our usage is below 1024 KB. Exclude foreign times below 0.015 s before counting/cohort selection; floor only our own faster times. There is no separate first-place or 30% improvement admission rule.

The simple CPython #11293171 (0.078 s / 436 KB), time 1/54, already closes Python. The distinct PyPy #11324848 (0.140 s / 200 KB) has historical time 47/54 and memory 1/54; memory is waived, and its time misses both top ten and the top-15% limit 9. Retain its asterisk. These are different interpreters, so the paired observations above do not isolate the effect of skipping finalization. C++ base/optimized both have time 1/140 with memories 400/100 KB waived. Java #11303531 (0.109 s / 492 KB) has time 35/276 within the top-15% limit 42, with memory waived. Go #11293168 (0.046 s / 1088 KB) has three exact Go 1.14 rivals: select the third #10942660 (0.312 s / 1196 KB); mandatory limits are 0.35880 s and 1375.40 KB, both satisfied. Rust has zero current-version rivals and explicitly falls back to five old rivals (Rust 1.25: one, 1.45: one, 1.58: two, 1.9: one). Base #11293174 (0.031 s / 228 KB), time 5/6, and optimized #11324857 (0.046 s / 68 KB), time 6/6, both qualify by ordinary top-ten ranking with memory waived. The old compilers do not invent an exact-version reference. Keep all five simple implementations; their source-bound measurements and the historical paired comparisons remain unchanged.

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
