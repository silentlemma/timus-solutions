# 1820. Frying Both Sides

[Timus 1820](https://acm.timus.ru/problem.aspx?space=1&num=1820) · difficulty 25 · math

Original problem by Magaz Asanov, from the XII USU Open Personal Contest, March 19, 2011.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

**Current Java source-matched Accepted.** `1820_math_optimized.java` — #11335424: 0.109 s / 432 KB. The comment clarification is included in the verified bytes. Executable code and readable base implementations are preserved.

**Current source-matched Accepted.** `1820_math.cpp` — #11335141, 0.015 s / 112 KB; `1820_math.go` — #11335151, 0.031 s / 1056 KB; `1820_math.java` — #11335155, 0.140 s / 1592 KB; `1820_math.py` — #11335162, 0.078 s / 400 KB; `1820_math.rs` — #11335176, 0.046 s / 224 KB. Every listed receipt matches the current source bytes. Tables use each submission’s paired time and memory. Historical comparisons below describe their own earlier sources; readable teaching versions remain.

**Current rating check (saved cohorts).** All five available families have source-verified qualifying coverage: C++, Go, Java, Python and Rust. Memory below 1024 KB is ignored; at or above 1024 KB both time and memory are checked. Meaningful simple versions remain even where another implementation supplies fast coverage. Historical comparisons describe their own sources and paired measurements.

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

All versions use the same mathematical bound; the distinct optimized programs change parsing, output or runtime shutdown. Preserve the teaching sources.

**Historical measurements.** - Python uses cooking_time(n, k): return 2 for n≤k, otherwise integer ceiling (2n+k−1)//k. It reads raw binary input with open(0), writes the encoded answer once with os.write, then calls os._exit(0). The raw write precedes exit; buffered print is not used. Selected exact-source CPython 3.12 Accepted#11327556 is 0.078 s/736 KB; teaching#11290246 is 0.093 s/348 KB. These paired observations do not prove a reproducible one-tick acceleration, and memory increases.
- Java uses minutes(n, k)=max(2,(2n+k−1)/k), a 256-byte refill array,128-byte output array and 20-byte decimal scratch, instead of Scanner/general output. The answer needs at most five bytes including newline. Selected Accepted#11327469 is 0.109 s/400 KB; teaching#11290247 is 0.140 s/1608 KB.
- C++ replaces scanf/printf conversions with getchar/putchar parsing/formatting and a 20-digit scratch array. It computes the same ceiling in signed 64-bit variables. Selected Accepted#11325061 is 0.015 s/72 KB versus teaching#11303517 at 0.031 s/124 KB.
- Go replaces fmt with portable os.File reads/writes,4096-byte input/output arrays, a 20-digit scratch array and `int64` arithmetic. Selected Accepted#11328310 is 0.031 s/824 KB versus teaching#11290244 at 0.046 s/1076 KB. The output loop completes the buffered write.

Each time/memory pair belongs to its own unchanged Accepted source. No new verdict or historical best measurement is transferred to another file.

## Language notes

Use the shared [rating criteria](../../RATING_CRITERIA.md), with no separate first-place requirement. Compare only time below 1024 KB, and both metrics otherwise; ordinary top 10 or top 15% and the prescribed sparse exact-compiler reference/tick rule apply. Current row markers remain unchanged.

**Historical measurements.** In the cached snapshot, compact Python has time 22/591 and memory 583/591, but 736 KB excludes memory: it passes by time. Compact Java has time 53/779 and memory 1/779;400 KB again means time only, and 53 is within the top 15%. Neither requires an asterisk for failing to rank first. Compact C++ is time 1/494 below 1024 KB, compact Go time 6/12 below 1024 KB. Rust has one retained simple source: with two exact Rust 1.75 rivals the second reference#11189088 at 0.031 s gives the one-tick allowance 0.046 s; our 0.031 s/228 KB passes time alone. No duplicate Rust optimized file is needed. Slower teaching versions in the other languages remain for clarity.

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
