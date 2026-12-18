# 1876. Worst-Case Processing of Two Item Types

[Timus 1876](https://acm.timus.ru/problem.aspx?space=1&num=1876) · difficulty 55 · math

Original problem by Mikhail Rubinchik, from the Ural Regional Team Programming Contest 2011.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

There are 40 left positions and 40 right positions to fill, with a left and b right items available. Items are drawn in an arbitrary order. Fill the left positions first, then any unfilled right positions. Each draw costs one second. An item of the current type fills the next unfilled matching position immediately. An item of the other type costs one additional second: it fills a matching position if one is empty, otherwise it is discarded. Stop as soon as both groups are full. Find the largest possible total time.

Time limit: 0.5 seconds. Memory limit: 64 MB.

## Input

One line contains integers a and b (40≤a,b≤100): the available left and right item counts.

## Output

The worst-case number of seconds.

## Checking

The manifest selects token comparison: exactly one integer token is required. Surrounding whitespace is ignored; extra tokens, leading zeros, a plus sign or a decimal suffix do not match the stored spelling. The bundled suite has ten stored cases and four generated inputs; the normal runner uses stored expected answers and the declared basic C++ formula as the reference for generated cases. The separate state-DAG method below explains how one can validate the formula independently; it is not an extra stage of that runner.

## Examples

### Example 1

Input:

```
42 40
```

Output:

```
123
```

## Solution

Let k right items come out while the left positions are being filled;
the left phase costs 40 + 2 k seconds. If k ≥ 40, all right positions are
already filled and the right phase is empty. The worst such case
draws all b right items first: 2 b + 40 seconds. If k < 40, the right
phase may first pull out all a − 40 spare left items at two seconds
each, then the 40 − k missing rights. The total is 2 a + k, largest at
k = 39: 2 a + 39. The answer is max(2 b + 40, 2 a + 39). `O(1)`.

Our own a=42,b=40 example gives max(120,123)=123. A worst order is 39 rights,40 lefts,then the 2 sparelefts and the last right:78+40+4+1=123 seconds.

Pitfalls:

- among orders leaving a right position empty after the left phase, k=39 is worst; this branch competes with the separate k≥40 branch;
- once all right positions are filled, nothing more happens after the left
  phase;
- with a = 41 and b = 40 the second case already wins: 121 against
  120.

One independent validation method is a directed acyclic graph of counts already drawn, rather than a factorial enumeration of individual items. An edge draws one left or right item, costs one second plus one when the side is wrong for the current phase, and exploration stops once both groups of 40 positions are filled. Computing a longest path and reconstructing its sequence for each valid pair would account for every distinguishable left/right draw pattern without explicitly listing individual permutations. This describes the method, not a bundled exhaustive execution report.

The maximum formula, its two bounded inputs and the output 120..240 require O(1) arithmetic state. Counting I input bytes gives O(I) parsing time, shown in the tables. Basic Python holds one line, optimized Python reads/splits all binary input, and basic Rust retains its String and two-number vector: O(I) input storage. Basic Java Scanner has a safe O(I) buffering bound. C++/Go use bounded numeric-conversion state, compact Java reads System.in one byte at a time, and compact Rust uses fixed 4096-byte input and 64-byte output arrays: O(1) auxiliary state for these two bounded integers. No solution simulates the many possible orders at runtime.

## Optimized solutions

Optimized Python keeps max(2*b+40,2*a+39), but reads and splits the complete binary input instead of using input(). It still retains O(I) input bytes and exits normally; it does not use os._exit or an answer table.

Java replaces Scanner with direct per-byte System.in integer parsing, retaining the formula and println output. The compact Rust parser uses platform-native I/O, retains partial numbers across 4096-byte refills and writes decimal digits through a fixed 64-byte array. This task supplies positive counts from 40 to 100 and needs at most three output digits and a newline. Unix I/O retries interruptions and completes partial writes; Windows setup selects binary mode for descriptors 0 and 1.

## Language notes

All versions use the same proved constant-size formula; only parsing, buffering and formatting differ. Simple C++, Go and Rust already qualify and may cover their families without identical copies. Simple Java/Python remain teaching versions; their distinct compact versions provide qualifying coverage. There is one shared [rating goal](../../RATING_CRITERIA.md), not a separate language target for markers: top ten OR top 15%, only time strictly below 1024 KB;1–10 exact-compiler rivals use the prescribed first/second/third reference with 15% tolerance and at least one displayed tick. Exclude foreign times below 0.015 s before selecting the cohort, with explicit old-compiler fallback when needed.

The paired table receipts record lower time at higher memory for optimized Python. A single favorable observation does not establish a general speedup.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|------------|
| [1876_math.cpp](1876_math.cpp) | G++ 13.2 x64 | math | O(I) | AC | 0.015 s | 128 KB | 11303802 |
| [1876_math.go](1876_math.go) | Go 1.14 x64 | math | O(I) | AC | 0.031 s | 1076 KB | 11290999 |
| [1876_math.java](1876_math.java) | Java 1.8 | math | O(I) | AC | 0.140 s | 1600 KB | 11291002 |
| [1876_math.py](1876_math.py) | Python 3.12 x64 | math | O(I) | AC | 0.093 s | 376 KB | 11291001 |
| [1876_math.rs](1876_math.rs) | Rust 1.75 x64 | math | O(I) | AC | 0.046 s | 232 KB | 11303803 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|------------|
| [1876_math_optimized.java](1876_math_optimized.java) | Java 1.8 | math | O(I) | AC | 0.109 s | 412 KB | 11303781 |
| [1876_math_optimized.py](1876_math_optimized.py) | Python 3.12 x64 | math | O(I) | AC | 0.078 s | 404 KB | 11302133 |
| [1876_parsing_optimized.rs](1876_parsing_optimized.rs) | Rust 1.75 x64 | parsing | O(I) | AC | 0.046 s | 44 KB | 11335669 |
