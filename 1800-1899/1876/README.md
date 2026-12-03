# 1876. Worst-Case Processing of Two Item Types

[Timus 1876](https://acm.timus.ru/problem.aspx?space=1&num=1876) · difficulty 55 · math

Original problem by Mikhail Rubinchik, from the Ural Regional Team Programming Contest 2011.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

**Current comment-revision Accepted.** `1876_parsing_optimized.rs` — #11335669, 0.046 s / 44 KB. Executable algorithms are unchanged. Each time/memory pair belongs to that exact source-matched submission; earlier comparisons below are historical.

## Task

There are 40 left positions and 40 right positions to fill, with a left and b right items available. Items are drawn in an arbitrary order. Fill the left positions first, then any unfilled right positions. Each draw costs one second. An item of the current type fills the next unfilled matching position immediately. An item of the other type costs one additional second: it fills a matching position if one is empty, otherwise it is discarded. Stop as soon as both groups are full. Find the largest possible total time.

Time limit: 0.5 seconds. Memory limit: 64 MB.

## Input

One line contains integers a and b (40≤a,b≤100): the available left and right item counts.

## Output

The worst-case number of seconds.

## Checking

The manifest uses tokens: the repository compares whitespace-separated output tokens literally. There must be one integer token; surrounding spaces or line endings may vary, but an extra token, leading zero, plus sign or decimal suffix in the answer is not equivalent. Independent state exploration reconstructs worst-case action costs and a realizable draw sequence for every one of the 61²=3721 valid input pairs; stored and generated answers are checked against that model, not just another copy of the formula.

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

Independent verification uses a directed acyclic graph of counts already drawn, not a factorial enumeration of individual items. An edge draws one left or right item, costs one second plus one if it is the wrong side for the current phase, and exploration stops as soon as both groups of 40 positions are filled. Longest paths and reconstructed sequences cover every valid pair. Thus the validation accounts for every distinguishable left/right draw pattern without claiming to list every permutation.

The maximum formula, its two bounded inputs and the output 120..240 require O(1) arithmetic state. Counting I input bytes gives O(I) parsing time, shown in the tables. Basic Python holds one line, optimized Python reads/splits all binary input, and basic Rust retains its String and two-number vector: O(I) input storage. Basic Java Scanner has a safe O(I) buffering bound. C++/Go use bounded numeric-conversion state, compact Java reads System.in one byte at a time, and compact Rust uses fixed 4096-byte input and 64-byte output arrays: O(1) auxiliary state for these two bounded integers. No solution simulates the many possible orders at runtime.

## Optimized solutions

Python keeps exactly max(2*b+40,2*a+39), but its optimized main reads sys.stdin.buffer.read().split() instead of input(). It still retains O(I) input bytes and exits normally; no os._exit or answer table is involved. Same-source Accepted 11302133 is 0.078 s/404 KB; base 11291001 is 0.093 s/376 KB, so the selected optimized run is faster but slightly larger. Historical rankings are distinct from a new submission or a portable speed guarantee.

Java replaces Scanner with direct per-byte System.in integer parsing and keeps the formula and println output:0.140 s/1600 KB→0.109 s/412 KB. The Rust native parser calls the platform C runtime, retains partial numbers across 4096-byte refills, and writes decimal digits from a 64-byte stack array. Its iterator handles signs/EOF in general, but this task only supplies positive 40..100 counts. Output is at most three digits and a newline. On Unix native reads/writes retry Interrupted and writes handle partial results; on Windows setup switches descriptors 0/1 to binary mode.

The current exact-source Rust receipt is #11335669, 0.046 s / 44 KB, matching the current table. Earlier #11330237 (0.031 s / 48 KB) and #11329209 (0.031 s / 44 KB) are historical measurements of earlier source snapshots. The retained basic Rust receipt #11303803 is 0.046 s / 232 KB. This iteration changes only the judged Rust source's output-buffer comment; its executable algorithm and other substantive comments are preserved.

## Language notes

All versions use the same proved constant-size formula; only parsing, buffering and formatting differ. Simple C++, Go and Rust already qualify and may cover their families without identical copies. Simple Java/Python remain teaching versions; their distinct compact versions provide qualifying coverage. There is one shared [rating goal](../../RATING_CRITERIA.md), not a separate language target for markers: top ten OR top 15%, only time strictly below 1024 KB;1–10 exact-compiler rivals use the prescribed first/second/third reference with 15% tolerance and at least one displayed tick. Exclude foreign times below 0.015 s before selecting the cohort, with explicit old-compiler fallback when needed.

Cached C++ has 203 current rivals: time 1/204 at 128 KB passes time alone. Go has two exact rivals; second 10413440 at 0.031 s/1048 KB gives limits 0.046 s/1205.20 KB. Base 0.031 s/1076 KB passes both; no Go copy is needed. Java has 287 current rivals: base time 182/288 and memory 132/288 misses the target, while compact time 19/288 at 412 KB passes top 15% by time alone.

**Historical measurements before the comment-only resubmission.** Python has 78 exact CPython rivals within 113 current-family rivals. The ordinary ranking applies: base time 27/114 misses top ten/top 15%, compact time 1/114 at 404 KB passes. Its memory 48/114 is irrelevant below 1024 KB; no separate first-place memory target applies. Rust has one exact rival 10673886 at 0.031 s/224 KB, giving a 0.046 s displayed-tick cap. Base 0.046 s/232 KB and compact 0.031 s/48 KB both pass time alone. All recorded compiler/Accepted/time/memory pairs stay source-specific; cached cohorts are not a newly fetched calendar slice.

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
