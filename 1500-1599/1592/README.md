# 1592. Chinese Clocks

[Timus 1592](https://acm.timus.ru/problem.aspx?space=1&num=1592) · difficulty 588 · math

Original problem by Andrey Demidov, from the ACM ICPC 2007–2008 NEERC Eastern Subregional Contest, Yekaterinburg, October 27, 2007.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

There are 1 ≤ n ≤ 50000 clocks with 12-hour dials, each showing a time
h:mm:ss. The hands can only be wound forward, and the effort is the
total time the hands are moved. Choose one time to set on all clocks
with the least total effort.

Time limit: 1 second. Memory limit: 64 MB.

## Input

The first line contains the integer n, 1 ≤ n ≤ 50000. Each of the next n lines contains one time h:mm:ss: 1 ≤ h ≤ 12, and both two-digit minute and second fields lie in 00…59. The dial repeats after D=43200 seconds; 12:00:00 is time zero.

## Output

The chosen time in the same format.

## Checking

Any time minimizing total forward winding is valid; ties need not match the example. The repository semantic checker trims outer whitespace, parses exactly one ASCII h:mm:ss time (hour 1…12, optionally zero-padded to two digits, minutes/seconds exactly two digits in 00…59), and rejects extra text or out-of-range fields. It recomputes the global minimum over the whole dial from the input and compares the proposed time’s exact integer cost. Expected files show a canonical earliest optimum, not the only valid answer. In example 1, 12:00:07, 3:00:07, 6:00:07 and 9:00:07 are all optimal.

## Examples

### Example 1

Input:

```
4
12:00:07
3:00:07
6:00:07
9:00:07
```

Output:

```
12:00:07
```

## Solution

Count seconds from 12 o'clock, so a time is a number t from 0 to 43199.
Winding a clock from time a to time t costs (t − a) mod 43200 seconds of
hand movement. For a target t, the clocks showing at most t cost t − a,
and the clocks showing a later time cost a full cycle more, so the total
is n·t − Σa + 43200·(number of clocks after t). Moving t back to the
nearest clock time does not increase the total effort, so the best
target is one of the clock times. After sorting, a pointer keeps the
count while t goes through the clock times: `O(n log n)`.

The statement does not say which time to print when several are equally
good; the solutions print the earliest one counting from 12 o'clock.
The results were checked against trying all 43200 times on small
inputs.

Pitfalls:

- 12 o'clock is the start of the dial: it is 0 seconds, and an answer of
  0 seconds is printed as 12:00:00;
- the total effort reaches about 50000·43200 ≈ 2·10⁹, beyond 32-bit
  integers;
- minutes and seconds are printed with two digits, the hour without a
  leading zero.

The simple algorithm stores n normalized times, so auxiliary space is O(n) for the array and sorting; the pointer, sum and best-choice state are O(1). C++/Go/Java read incrementally with bounded current time fields. Python and Rust also retain O(I) whole input text/tokens, giving O(n+I) total auxiliary storage, where I is input bytes. Each optimized version instead keeps D=43200 counts and streams input, for O(D) auxiliary space plus fixed buffers/current line. Unsigned 16-bit counts (Java char, Python array H) safely hold n≤50000 in one slot. Winding totals can reach 50000·43199=2159950000, slightly above signed 32-bit range; use the existing 64-bit or arbitrary-precision arithmetic.

## Optimized solutions

The optimized C++ version counts the watches at each second of the dial. Sweeping the occupied seconds in order gives the number of watches strictly later than each candidate. For a target t, compare N·t + D·later, where D = 43,200; the sum of initial times is common to every target. The sweep takes O(N + D) time and O(D) extra space. Metrics for this version come from submission 11316963.

The Java version uses the same sweep with a fixed array of 16-bit counts and reads the time fields directly from buffered input. Extra space is O(D). Metrics come from submission 11317056.

The Rust version uses the same sweep with a fixed array of 16-bit counts and reads the time fields directly from buffered input. Extra space is O(D). Metrics come from submission 11317053.

The Go version uses the same sweep with a fixed array of 16-bit counts and reads the time fields directly from buffered input. Extra space is O(D). Metrics come from submission 11317046.

The Python version uses the same sweep with a compact array of 16-bit counts. It reads watch times one line at a time, so the extra space stays O(D). Metrics come from submission 11317035.

**Timus submissions for the simple versions**

G++ 13.2 x64 №11322161 · Go 1.14 x64 №11322418 · Java 1.8 №11322419 · Python 3.12 x64 №11322420 · Rust 1.75 x64 №11322422.

## Language notes

Use the shared [rating criteria](../../RATING_CRITERIA.md): top ten or top 15% for all five families; below 1024 KB compare time only. With 1–10 eligible rivals on the exact compiler, replace ranks by the robust first/second/third reference and the 15% allowance, with at least one displayed timer tick for time. Rival runs below 0.015 s are excluded before cohort selection; a candidate time below 0.015 s is instead floored to 0.015 s. Ties share a rank. A 30% improvement or a separate first-place language target is not a current admission route.

All five families retain the sorting-based simple source and the distinct count-sweep source. C++ and Python currently use their optimized exact Accepted sources for qualifying coverage; Go, Java and Rust also have qualifying base files. Reuse an existing qualifying file instead of making an identical copy. The programs choose the earliest optimum after 12 o’clock for reproducibility; this is an implementation convention, not an extra task restriction. The checker independently advances cost through all seconds using C(t+1)=C(t)+n−D·frequency[t+1], so it accepts other minimizers. Its O(n+D) work and O(I+D) input/frequency storage are separate from solution complexity. Every Accepted measurement pair below remains bound to its unchanged solution source.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|---|
| [1592_math.cpp](1592_math.cpp) | G++ 13.2 x64 | math | O(n log n) | AC | 0.062 s | 568 KB | 11322161 |
| [1592_math.go](1592_math.go) | Go 1.14 x64 | math | O(n log n) | AC | 0.046 s | 5704 KB | 11322418 |
| [1592_math.java](1592_math.java) | Java 1.8 | math | O(n log n) | AC | 0.125 s | 6084 KB | 11322419 |
| [1592_math.py](1592_math.py) | Python 3.12 x64 | math | O(n log n) | AC | 0.14 s | 6420 KB | 11322420 |
| [1592_math.rs](1592_math.rs) | Rust 1.75 x64 | math | O(n log n) | AC | 0.031 s | 1248 KB | 11322422 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|---|
| [1592_math_optimized.cpp](1592_math_optimized.cpp) | G++ 13.2 x64 | math | O(N + D) | AC | 0.015 s | 168 KB | 11316963 |
| [1592_math_optimized.java](1592_math_optimized.java) | Java 1.8 | math | O(N + D) | AC | 0.093 s | 528 KB | 11317056 |
| [1592_math_optimized.rs](1592_math_optimized.rs) | Rust 1.75 x64 | math | O(N + D) | AC | 0.031 s | 292 KB | 11317053 |
| [1592_math_optimized.go](1592_math_optimized.go) | Go 1.14 x64 | math | O(N + D) | AC | 0.031 s | 1212 KB | 11317046 |
| [1592_math_optimized.py](1592_math_optimized.py) | Python 3.12 x64 | math | O(N + D) | AC | 0.125 s | 592 KB | 11317035 |
