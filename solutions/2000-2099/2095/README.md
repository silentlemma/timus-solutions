# 2095. Count the days a repeated removal sieve keeps

[Timus 2095](https://acm.timus.ru/problem.aspx?space=1&num=2095) · difficulty 277 · math

Original problem by Dmitry Ivankov, from the Open Ural FU Personal Contest 2014.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

Days are numbered 1, 2, 3, … Every second day is a report; of the days
left, every third is a report; of those left, every fourth, and so on
forever. The days that are never removed are quiet. Count the quiet
days in [l; r]. The limits are 1 second and 64 MB.

## Input

The first line contains two integers l and r, 1 ≤ l ≤ r ≤ 10⁹. Let T be the length of this line in bytes.

## Output

The number of quiet days from l to r.

## Checking

The exact checker ignores trailing whitespace after the answer. Print the decimal count without a leading sign or extra text.

## Examples

### Example 1

Input:

```
20 80
```

Output:

```
5
```

## Solution

Let f(n) be the number of quiet days among the first n. The removals
always take positions in the list of remaining days, so among the first
c remaining days step k removes exactly ⌊c / k⌋ of them, and the
remaining days among the first n stay a prefix of the list. Hence
f(n) is found by c ← c − ⌊c / k⌋ for k = 2, 3, … while c ≥ k; once c < k
no further step touches the prefix. The count c shrinks roughly like
n / k, so the loop stops after about 2√(n/π) steps, some 3.6·10⁴ for 10⁹. The
answer is f(r) − f(l − 1).

In the own example, the quiet days in 20..80 are 27,39,49,63,79, so the answer is 5. These are surviving ORIGINAL day numbers: each removal uses positions in the remaining list, not divisibility of the original day number.

## Optimized solutions

Write c = qk + r. After j steps with quotient q the count is c−jq and the divisor is k+j. The quotient stays q precisely while 2qj ≤ r, so take ⌊r/(2q)⌋+1 steps at once. Stop at q=0. Up to k≈R^(1/3) the single-step count decreases to O(R^(2/3)) since each update gives c′≤c(k−1)/k+1. Thereafter q=O(R^(1/3)) and drops at each full jump.

Compared with the basic versions in the tables, the recorded runs show these differences. A single timing tick does not establish a repeatable speedup.

- **Go** — less time, less memory.
- **Java** — less time, less memory.
- **Python** — less time, same memory.

## Language notes

The basic loop takes O(√R) steps. Go and Python jump independently for each prefix. Java advances both by the shorter valid jump, so at least one quotient falls. Each fast version takes O(R^(1/3)) arithmetic steps and O(1) numeric state. Reading I bytes adds O(I) time and up to O(I) storage for whole-input readers.

Fast Go replaces fmt with fixed byte buffers and direct reads and writes through syscall. Fast Java replaces Scanner with byte parsing and reuses the input buffer for the decimal answer. It flushes standard output before calling Runtime.halt(0), which skips normal JVM shutdown hooks. The timings measure these changes together with quotient batching.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [2095_math.cpp](2095_math.cpp) | G++ 13.2 x64 | math | O(I+sqrt R) time; O(1) space | AC | 0.015 s | 108 KB | 11309238 |
| [2095_math.go](2095_math.go) | Go 1.14 x64 | math | O(I+sqrt R) time; O(1) space | AC | 0.031 s | 1076 KB | 11294664 |
| [2095_math.java](2095_math.java) | Java 1.8 | math | O(I+sqrt R) time; O(I) space | AC | 0.125 s | 1556 KB | 11309239 |
| [2095_math.py](2095_math.py) | Python 3.12 x64 | math | O(I+sqrt R) time; O(T) space | AC | 0.078 s | 368 KB | 11294665 |
| [2095_math.rs](2095_math.rs) | Rust 1.75 x64 | math | O(I+sqrt R) time; O(I) space | AC | 0.015 s | 204 KB | 11309240 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [2095_math_optimized.go](2095_math_optimized.go) | Go 1.14 x64 | math | O(I+R^(1/3)) time; O(1) space | AC | 0.015 s | 280 KB | 11309760 |
| [2095_math_optimized.java](2095_math_optimized.java) | Java 1.8 | math | O(I+R^(1/3)) time; O(1) space | AC | 0.093 s | 468 KB | 11334002 |
| [2095_math_optimized.py](2095_math_optimized.py) | Python 3.12 x64 | math | O(I+R^(1/3)) time; O(T) space | AC | 0.062 s | 368 KB | 11309302 |
