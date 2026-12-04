# 1820. Frying Both Sides

[Timus 1820](https://acm.timus.ru/problem.aspx?space=1&num=1820) · difficulty 25 · math

Original problem by Magaz Asanov, from the XII USU Open Personal Contest, March 19, 2011.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

A cook must fry both sides of n steaks, one minute per side, on a pan
that holds at most k steaks at a time. Find the least number of
minutes.

Time limit: 0.5 seconds. Memory limit: 64 MB.

## Input

One line contains n and k (1 ≤ n, k ≤ 1000).

## Output

The least number of minutes.

## Checking

Repository tests compare the output tokens exactly; whitespace between tokens is insignificant.

## Examples

### Example 1

Input:

```
4 3
```

Output:

```
3
```

## Solution

There are 2n sides and at most k can be fried in one minute, so at least ⌈2n/k⌉ minutes are needed. The two sides of any one steak must use different minutes, so at least two minutes are needed. A schedule attaining the larger of these two lower bounds always exists:

- If n<k, fry all n fronts in minute 1 and all n backs in minute 2. Do not group the combined front/back list into k-sized chunks in this case: that could put both sides of a steak in one minute.
- If n≥k, list fronts 1…n followed by backs 1…n, and fry consecutive groups of at most k sides. Matching sides are n positions apart, at least k, so they cannot belong to the same group. Each back comes after its front. The schedule takes exactly ⌈2n/k⌉ minutes, which is already at least two. Equality n=k also gives two full groups.

Thus the answer is max(2,⌈2n/k⌉). Compute the ceiling with integer division (2n+k−1)/k; no floating point or schedule storage is needed. The actual programs only print the count.

In the own example n=4, k=3, fry fronts 1,2,3; then front 4 and backs 1,2; then backs 3,4. This takes three minutes, matching the lower bound; frying complete batches separately would take four.

Pitfalls: for n=2, k=3 the unqualified combined list puts front 1 and back 1 into its first group, so use the explicit two-minute branch. A capacity at least 2n still cannot cook both sides simultaneously. With 1≤n, k≤1000 the numerator 2n+k−1≤2999 and the answer is between 2 and 2000, safely within every integer type used. Arithmetic needs O(1) time/state. Scanning I input bytes costs O(I); Rust and both Python versions retain the input and use O(I) input storage, while other versions read incrementally. Tables use O(1) for the fixed bounded input domain.

## Optimized solutions

All versions use the same bound: return 2 when n<=k, otherwise ceil(2*n/k). The optimized programs change parsing, output or shutdown.

- Python uses cooking_time(n, k), with integer ceiling (2*n+k-1)//k. It reads raw input with open(0), writes the encoded answer through os.write, then calls os._exit(0). Output is already written; buffered print is not used.
- Java uses minutes(n, k)=max(2,(2*n+k-1)/k), a 256-byte refill array, a 128-byte output array and 20-byte decimal scratch instead of Scanner/general formatting. The answer needs at most five bytes including newline.
- C++ replaces scanf/printf conversion with getchar/putchar parsing and a 20-digit scratch array, computing the same ceiling with signed 64-bit intermediates.
- Go replaces fmt with portable os.File reads/writes, fixed 4096-byte input/output arrays, a 20-digit scratch array and `int64` arithmetic. The write loop completes the buffered output.

## Language notes

Both Python sources read the complete input, even though only two values matter. Rust stores a String plus parsed values; teaching Java uses Scanner. Compact C++/Go/Java use fixed parsing/output storage. Local correctness tests, including intercepted Python exit tests, are not judge-time evidence.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|------------|
| [1820_math.cpp](1820_math.cpp) | G++ 13.2 x64 | math | O(1) | AC | 0.015 s | 112 KB | 11335141 |
| [1820_math.go](1820_math.go) | Go 1.14 x64 | math | O(1) | AC | 0.031 s | 1056 KB | 11335151 |
| [1820_math.java](1820_math.java) | Java 1.8 | math | O(1) | AC | 0.140 s | 1592 KB | 11335155 |
| [1820_math.py](1820_math.py) | Python 3.12 x64 | math | O(1) | AC | 0.078 s | 400 KB | 11335162 |
| [1820_math.rs](1820_math.rs) | Rust 1.75 x64 | math | O(1) | AC | 0.046 s | 224 KB | 11335176 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|------------|
| [1820_math_optimized.java](1820_math_optimized.java) | Java 1.8 | math | O(1) | AC | 0.109 s | 432 KB | 11335424 |
| [1820_math_optimized.cpp](1820_math_optimized.cpp) | G++ 13.2 x64 | math | O(1) | AC | 0.015 s | 72 KB | 11334950 |
| [1820_math_optimized.go](1820_math_optimized.go) | Go 1.14 x64 | math | O(1) | AC | 0.031 s | 824 KB | 11328310 |
| [1820_math_optimized.py](1820_math_optimized.py) | Python 3.12 x64 | math | O(1) | AC | 0.078 s | 684 KB | 11334934 |
