# 1786. Sandro's Biography

[Timus 1786](https://acm.timus.ru/problem.aspx?space=1&num=1786) · difficulty 110 · strings

Original problem by Olga Soboleva, from the Ural Regional Team Programming Contest 2010.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

A text of Latin letters must be changed so that it contains the word
"Sandro". Replacing a letter by another letter of the same case costs
5 coins, and so does changing the case of a letter. Find the smallest
cost.

Time limit: 1.0 second. Memory limit: 64 MB.

## Input

The text, from 6 to 200 letters.

## Output

The smallest number of coins.

## Checking

Exactly one canonical nonnegative integer token is required. Whitespace is ignored; wrong values, alternative spelling, fractions and extra/missing tokens fail. The answer is unique, a multiple of 5 between 0 and 60; no numerical tolerance applies.

## Examples

### Example 1

Input:

```
xxsAndrqxx
```

Output:

```
15
```

## Solution

For each start from 0 through n−6, independently convert its six letters into Sandro. Each position costs 5 for a different letter ignoring case and another 5 for a different case. Either operation preserves the other property, so these fees are necessary and sufficient. Operations on different positions are independent; summing within a window and taking the minimum over every window is therefore optimal. Each sum is at most 60, and there are at most 195 windows (1170 character comparisons).

The C++/Go/Java/Rust bases take O(n) time and retain O(n) text. Python base additionally copies text[start:] at every start, so its total copied characters are Θ(n²), although peak live space remains O(n), not O(n²). This is an implementation cost even though zip consumes only six characters. All bases use O(1) working state beyond their retained text; Python/Rust whole-input reading adds O(I) physical input storage if padding is counted separately.

Optimized C++ uses a fixed 201-byte array and O(1) auxiliary storage under the stated 200-letter bound. Optimized Java still retains a StringBuilder, O(n) space. Optimized Python translates the text with six 256-byte tables into six aligned cost streams: O(n) time and O(n) retained cost/input space plus constant tables. Rust optimized retains just a six-byte ring and fixed decimal scratch, O(n) time and O(1) auxiliary space plus C runtime buffers. Thus a blanket O(n)-space claim for every implementation is misleading.

In our example the best window is sAndrq: s→S and A→a each cost 5, q→o costs 5, total 15. The text sANDRO costs 30; zZZZZZ costs the maximum 60. Tests cover first/last possible windows, maximum length and both letter/case fees. An independent shortest-path oracle on the 52-letter operation graph verifies individual edits before checking complete texts; it does not assume the fee formula.

## Optimized solutions

All five teaching sources and substantive comments remain. Optimized C++ uses bounded scanf("%200s") and the fixed 201-byte array; ASCII-only case checks use comparison with 'Z' and an offset of 'a'−'A'. Accepted #11304276 is 0.015 s / 120 KB versus base #11304047 at 0.015 s / 380 KB (68.42% less memory). Java uses the same ASCII cost checks and reads bytes directly from System.in, retaining its StringBuilder: #11304277 is 0.078 s / 392 KB versus #11304048 at 0.109 s / 1576 KB (28.44% less time, 75.13% less memory).

Python creates one 256-byte lookup table per target position. For legal ASCII letters, bit32 distinguishes case and OR32 normalizes case; table values are 0,5,10. Translating the text then slicing offset..offset+windows aligns exactly one cost from each target position. Summing columns covers all n−5 windows. #11325470 is 0.078 s / 400 KB versus base #11304049 at 0.109 s / 408 KB; no forced interpreter exit is used.

Rust reads through C getchar and retains the last six letters in a ring. After size increments, (size+offset)%6 points to the oldest letter then its successors. Each complete window gets six independent cost checks. C putchar and a fixed 20-byte decimal scratch emit the answer; returning normally from the C entry flushes runtime output. #11325109 is 0.062 s / 64 KB versus base #11289809 at 0.031 s / 216 KB: slower, with less memory. These are paired measurements, not a combined run or an admission based on percentage reduction.

## Language notes

Apply the shared [criteria](../../RATING_CRITERIA.md): top 10 OR top 15% in all families, time alone below 1024 KB; for 1–10 exact-compiler foreign entries, use the prescribed sparse reference and the larger relative/one-tick time allowance. Exclude foreign times below 0.015 s. First place and 30% resource reductions are not separate admission conditions.

Cached C++ has 87 peers: both versions time 1/88 pass. Java has 83: optimized time 1/84 passes, while the teaching base fails time 19/84 and memory 47/84. Python has 31 current-family peers (15 CPython,16 PyPy): optimized time 2/32 passes, base time20/32 does not; both use less than1024 KB, so memory is ignored. Go has THREE exact peers: the third reference #9181619 at 0.031 s / 1012 KB gives limits 0.046 s / 1163.80 KB. Its single readable source 0.031 s / 1088 KB passes BOTH, despite memory rank4/4.

Rust has no current-compiler foreign entry, but the same-language fallback contains one Rust1.25 result. Both current sources have time rank2/2 and pass the rank rule in this fallback, with memory ignored below1024 KB. The sparse exact-compiler reference rule does not apply to that older-compiler fallback. Rust admission is therefore numeric, not unknown or based on memory reduction; no manual exception or duplicate base is needed. All ranks are cached observations and leave the actual Accepted pairs unchanged.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1786_strings.cpp](1786_strings.cpp) | G++ 13.2 x64 | strings | O(n) | AC | 0.015 s | 380 KB | 11304047 |
| [1786_strings.go](1786_strings.go) | Go 1.14 x64 | strings | O(n) | AC | 0.031 s | 1088 KB | 11289804 |
| [1786_strings.java](1786_strings.java) | Java 1.8 | strings | O(n) | AC | 0.109 s | 1576 KB | 11304048 |
| [1786_strings.py](1786_strings.py) | Python 3.12 x64 | strings | O(n^2) | AC | 0.109 s | 408 KB | 11304049 |
| [1786_strings.rs](1786_strings.rs) | Rust 1.75 x64 | strings | O(n) | AC | 0.031 s | 216 KB | 11289809 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1786_strings_optimized.cpp](1786_strings_optimized.cpp) | G++ 13.2 x64 | strings | O(n) | AC | 0.015 s | 120 KB | 11304276 |
| [1786_strings_optimized.java](1786_strings_optimized.java) | Java 1.8 | strings | O(n) | AC | 0.078 s | 392 KB | 11304277 |
| [1786_strings_optimized.rs](1786_strings_optimized.rs) | Rust 1.75 x64 | strings | O(N) | AC | 0.062 s | 64 KB | 11325109 |
| [1786_strings_optimized.py](1786_strings_optimized.py) | Python 3.12 x64 | strings | O(L) time; O(L) space | AC | 0.078 s | 400 KB | 11325470 |
