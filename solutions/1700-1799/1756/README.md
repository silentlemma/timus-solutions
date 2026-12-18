# 1756. Minimum Peak Staffing

[Timus 1756](https://acm.timus.ru/problem.aspx?space=1&num=1756) · difficulty 179 · math

Original problem by Magaz Asanov, from the XI USU Open Personal Contest, March 13, 2010.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

A project requires m workers for d₁ days at full attendance. Schedule the same amount of work over d₂ days while minimizing the number of people hired. Workers have equal productivity and idle days are allowed.

Time limit: 0.5 seconds. Memory limit: 64 MB.

## Input

One line contains three integers m, d₁ and d₂ (1 ≤ m, d₁, d₂ ≤ 10000).

## Output

Print d₂ nonnegative daily worker counts on one line. Any optimal plan is valid, including one ending in an idle day.

## Checking

The checker requires d₂ unsigned ASCII integers on one line, allowing leading zeros. It checks the total and the optimal peak directly, ignoring the reference plan. A separate small test enumerates reachable totals for each staffing limit.

## Examples

### Example 1

Input:

```
2 3 8
```

Output:

```
0 0 1 1 1 1 1 1
```

## Solution

The workload W = m·d₁ is at most 10⁸. Hiring k people permits at most k·d₂ units, so at least ceil(W/d₂) are needed. Write W = q·d₂ + r, with 0 ≤ r < d₂. Use q workers on the first d₂−r days and q+1 on the remaining r days. The sum is W and the peak reaches the lower bound. If W < d₂, as in the example, some days use zero workers.

## Optimized solutions

Java writes repeated groups of bytes in blocks of at most 16384 bytes. It skips empty runs and starts without a separator. Python repeats two preformatted strings and Rust streams them through BufWriter. Each alternative improves both measurements.

## Language notes

With bounded decimal width the output takes O(d₂) time. Basic Java, Python and Rust and compact Python build O(d₂) output. C++, Go, compact Java and compact Rust need only fixed output buffers. Both Rust and Python versions also retain O(I) input bytes.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1756_math.cpp](1756_math.cpp) | G++ 13.2 x64 | math | O(d2) | AC | 0.015 s | 124 KB | 11304258 |
| [1756_math.go](1756_math.go) | Go 1.14 x64 | math | O(d2) | AC | 0.031 s | 1060 KB | 11289576 |
| [1756_math.java](1756_math.java) | Java 1.8 | math | O(d2) | AC | 0.125 s | 2020 KB | 11304259 |
| [1756_math.py](1756_math.py) | Python 3.12 x64 | math | O(d2) | AC | 0.125 s | 1148 KB | 11289577 |
| [1756_math.rs](1756_math.rs) | Rust 1.75 x64 | math | O(d2) | AC | 0.031 s | 620 KB | 11304260 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1756_math_optimized.java](1756_math_optimized.java) | Java 1.8 | math | O(d2) time; O(1) auxiliary space | AC | 0.093 s | 444 KB | 11327526 |
| [1756_math_optimized.py](1756_math_optimized.py) | Python 3.12 x64 | math | O(d2) | AC | 0.078 s | 460 KB | 11307291 |
| [1756_math_optimized.rs](1756_math_optimized.rs) | Rust 1.75 x64 | math | O(d2) | AC | 0.015 s | 196 KB | 11307300 |
