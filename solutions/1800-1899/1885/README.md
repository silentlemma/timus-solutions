# 1885. Time above a climb rate threshold

[Timus 1885](https://acm.timus.ru/problem.aspx?space=1&num=1885) · difficulty 186 · math

Original problem by Denis Dublennykh, from the NEERC 2011 Eastern Subregional Contest.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

A plane starts at height zero and must reach h metres within t seconds. Its vertical speed can change instantly within [0,v] metres per second. After reaching h, it flies level. Find the lower and upper bounds on the total time spent climbing strictly faster than x metres per second. Speed x does not count. The limits are 1 s and 64 MB.

## Input

One line contains four integers h, t, v, x: 5000 ≤ h ≤ 12000, 50 ≤ t ≤ 1200, 1 ≤ x < v ≤ 100 and h ≤ t·v. Heights are in metres, time in seconds, and vertical speeds in metres per second.

## Output

Print the minimum and the upper endpoint in seconds. When h ≤ tx the latter is a supremum. Each value may have absolute or relative error at most 10⁻⁶.

## Checking

The local checker expects two finite numbers in order. For each expected value y the absolute error must be at most 10⁻⁶ · max(1, abs(y)). Tests include h = tv, h = tx and values one metre either side of tx.

## Examples

### Example 1

Input:

```
7500 300 60 15
```

Output:

```
66.666667 300.000000
```

## Solution

Let B be the total duration of speeds strictly above x, and Z the height gained during those seconds. Every remaining second gains at most x metres, so h ≤ v·B + x·(t−B). Thus B ≥ max(0,h−t·x)/(v−x). If h≤t·x, a climb at h/t≤x gives zero. Otherwise a duration B at v and t−B at x attains the lower bound; instantaneous speed changes make this schedule legal.

For the greatest duration, B≤t and x·B<h whenever B>0, since fast speed is strictly greater than x. The reported upper endpoint is min(t,h/x). If h/t>x, climbing at h/t for all t seconds attains t. If h≤t·x, this endpoint is only a supremum: climb at x+ε≤v for h/(x+ε) seconds, then stay level. As ε tends to zero from above, the duration approaches h/x (including h/x=t at equality) but never attains it. This strict-threshold distinction does not change the requested numerical endpoint.

In our example h−t·x=3000 and v−x=45, so the minimum is 200/3 seconds, rounded in the sample to 66.666667. The constant speed h/t=25 is above 15 and below 60, so the maximum 300 is attained. A speed equal to 15 would not count.

## Optimized solutions

Java uses fixed byte buffers and long division. Twelve fractional digits keep the truncation error below 10⁻¹². This requires manual parsing and decimal output. Rust keeps floating-point division and six decimal places but uses a C entry point with scanf and printf. The unsafe calls require matching argument types and valid pointers. Both versions use less measured memory than their basic counterparts. Java also recorded a shorter time, while Rust tied.

## Language notes

The arithmetic takes constant time. Reading I input bytes takes O(I) time. Allow O(I) storage for the basic readers and O(1) for the fixed-buffer variants. The basic implementations use floating-point division and print six decimal places, sufficient for the required tolerance at these magnitudes.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1885_math.cpp](1885_math.cpp) | G++ 13.2 x64 | math | O(I) including input; O(I) space | AC | 0.015 s | 136 KB | 11341576 |
| [1885_math.go](1885_math.go) | Go 1.14 x64 | math | O(I) including input; O(I) space | AC | 0.031 s | 1080 KB | 11341573 |
| [1885_math.java](1885_math.java) | Java 1.8 | math | O(I) including input; O(I) space | AC | 0.109 s | 1792 KB | 11341571 |
| [1885_math.py](1885_math.py) | Python 3.12 x64 | math | O(I) including input; O(I) space | AC | 0.062 s | 340 KB | 11341572 |
| [1885_math.rs](1885_math.rs) | Rust 1.75 x64 | math | O(I) including input; O(I) space | AC | 0.046 s | 252 KB | 11341579 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1885_math_optimized.java](1885_math_optimized.java) | Java 1.8 | math | O(I) including input; O(1) space | AC | 0.093 s | 356 KB | 11341591 |
| [1885_math_optimized.rs](1885_math_optimized.rs) | Rust 1.75 x64 | math | O(I) including input; O(1) space | AC | 0.046 s | 104 KB | 11325115 |
