# 1191. Can two arrivals overlap at a periodic gate?

[Timus 1191](https://acm.timus.ru/problem.aspx?space=1&num=1191) · difficulty 249 · dp, math

Original problem by Leonid Volkov, from the Fifth Team Programming Championship for Schoolchildren, March 2, 2002.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

Two signals enter a chain of N gates L minutes apart. Gate i releases waiting signals every Ki minutes, with a freely chosen phase for each gate. A signal leaves at the first release at or after arrival. Travel to the next gate takes the same time for both. Can the second signal reach any gate while the first is still waiting there?

Time limit: 1 second. Memory limit: 64 MB.

## Input

The first line contains L and N separated by a space. The second contains N space-separated intervals K₁, …, Kₙ. All values are positive integers below 100.

## Output

Print YES if the signals can meet, or NO otherwise.

## Checking

Compare the single uppercase answer token.

## Examples

### Example 1

Input:

```
12 3
5 2 2
```

Output:

```
NO
```

### Example 2

Input:

```
9 3
4 3 7
```

Output:

```
YES
```

## Solution

Let g be the arrival gap and K the period. If g < K, a wait w with g < w < K gives a meeting. If g ≥ K, every possible wait 0 ≤ w < K ends before the second arrival. The next gap is K·ceil((g−w)/K), since travel times are equal. Write g = qK+r, 0 ≤ r < K. This gap is at least qK and choosing w = (r+K)/2 attains qK without ties.

Starting at L, apply f(g) = K·floor(g/K) at every gate. Zero denotes a possible meeting and stays zero. Each map is nondecreasing and its minimum is attainable, so by induction the scan keeps the least attainable gap until a meeting becomes possible. Equality g = K preserves K. A unit period preserves every integer gap. In the second example the minima are 9 → 8 → 6 → 0.

The forward scan takes O(N) time. C++, Go and Java stream the intervals. Basic Rust and Python retain O(N) input data. The forward gap never increases and every divisor is positive.

PyPy works backwards from the threshold 1 for a positive final value of this minimum-gap recurrence. Since f(g) ≥ t exactly when g ≥ K·ceil(t/K), replace t by this lower bound for each period in reverse. The threshold cannot decrease. Once it exceeds L, some schedule permits a meeting, even though other schedules may keep the signals apart. Otherwise no schedule permits one. Popping periods from the end of the list takes O(N) total time and O(N) storage.

## Optimized solutions

Keep the forward recurrence gap-=gap%interval and its immediate YES when gap becomes zero. The current Java revision uses a bounded 1024-byte primitive integer parser, replacing Scanner and character decoding. Arithmetic, interval order and early return are unchanged. Worst-case O(N) time, O(1) auxiliary space plus the fixed buffer; this is not the reverse Python algorithm.

Keep only the current gap, rounding it down to a multiple of each next interval. Once the gap becomes zero, later operations cannot change it, so the answer can be emitted immediately. Worst-case time is O(N), auxiliary space O(1). Rust uses the C runtime for input/output, avoiding full decoded input/output String values and Rust formatting. The simple accepted source remains unchanged.

## Language notes

The forward CPython scan ran faster than the reverse PyPy scan, which used less memory. They illustrate different recurrences on different interpreters. Java reduced both measurements. Rust reduced memory at equal time. Its assessment is qualitative because comparable Rust submissions are absent.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1191_math.cpp](1191_math.cpp) | G++ 13.2 x64 | math | O(N) | AC | 0.015 s | 124 KB | 11283443 |
| [1191_math.go](1191_math.go) | Go 1.14 x64 | math | O(N) | AC | 0.015 s | 1060 KB | 11283445 |
| [1191_math.java](1191_math.java) | Java 1.8 | math | O(N) | AC | 0.125 s | 1636 KB | 11283449 |
| [1191_math.py](1191_math.py) | Python 3.12 x64 | math | O(N) | AC | 0.062 s | 352 KB | 11283447 |
| [1191_math.rs](1191_math.rs) | Rust 1.75 x64 | math | O(N) | AC | 0.015 s | 212 KB | 11283451 |
| [1191_dp.py](1191_dp.py) | PyPy 3.10 x64 | dp | O(N) time, O(N) input integers | AC | 0.109 s | 236 KB | 11309781 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1191_math_optimized.java](1191_math_optimized.java) | Java 1.8 | math | O(N) | AC | 0.078 s | 340 KB | 11326955 |
| [1191_math_optimized.rs](1191_math_optimized.rs) | Rust 1.75 x64 | math | O(N) | AC | 0.015 s | 52 KB | 11325089 |
