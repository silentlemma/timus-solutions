# 1786. Minimum cost of a target substring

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

The C++/Go/Java/Rust bases take O(n) time and retain O(n) text. Basic Python copies text[start:] for every window, Θ(n²) total copied characters and O(n) peak live suffix storage in addition to the retained original text. Its counters and iterators are constant-size, as is the working state of the other bases beyond their text. Python/Rust whole-input reading also retains O(I) input bytes when padding is counted separately.

Alternative C++ uses a fixed 201-byte array and O(1) auxiliary storage under the stated 200-letter bound. Alternative Java still retains a StringBuilder, O(n) space. Alternative Python translates the text with six 256-byte tables into six aligned cost streams: O(n) time and O(n) retained cost/input space plus constant tables. Rust alternative retains just a six-byte ring and fixed decimal scratch, O(n) time and O(1) auxiliary space plus C runtime buffers. Thus a blanket O(n)-space claim for every implementation is misleading.

In the example, the best window is sAndrq: s→S and A→a each cost 5, q→o costs 5, total 15. The text sANDRO costs 30; zZZZZZ costs 60. Stored answers cover these charges, first/last windows and maximum length. Generated cases are compared against the readable C++ reference. A shortest-path search on the 52-letter operation graph is another possible independent oracle, not an executed check claimed by this suite.

## Optimized solutions

Optimized C++ reads at most200 characters into a201-byte array and uses ASCII case comparisons and offsets. Java applies the same independent letter/case charges while reading bytes directly from System.in and retaining its StringBuilder. The readable versions remain.

Python builds one256-byte cost table for each target position. On legal ASCII letters, bit32 distinguishes case and OR32 normalizes it; entries are0,5 or10. Translating and slicing aligned windows provides one cost from each of the six positions, whose sum evaluates every window. The tables are computed at runtime from the target, not pregenerated answers; normal interpreter exit is used.

Rust reads with C getchar and retains the last six letters in a ring. After increasing the size, (size+offset)%6 identifies the oldest letter and its successors. Each complete window performs six independent cost checks; C putchar and a fixed20-byte decimal scratch produce the answer. Returning normally from the C entry flushes runtime output.

## Language notes

Apply the shared [criteria](../../RATING_CRITERIA.md): top 10 OR top 15% in all families, time alone below 1024 KB; for 1–10 exact-compiler foreign entries, use the prescribed sparse reference and the larger relative/one-tick time allowance. Exclude foreign times below 0.015 s. First place and 30% resource reductions are not separate admission conditions.

Rust has no current-compiler foreign entry, but the same-language fallback contains one Rust1.25 result. Both current sources have time rank2/2 and pass the rank rule in this fallback, with memory ignored below1024 KB. The sparse exact-compiler reference rule does not apply to that older-compiler fallback. Rust admission is therefore numeric, not unknown or based on memory reduction; no manual exception or duplicate base is needed. All ranks are cached observations and leave the actual Accepted pairs unchanged.

Current table roles follow the [implementation policy](../../IMPLEMENTATION_POLICY.md). The basic table preserves readable solutions and useful different algorithms; a qualifying basic already closes its language. Separate optimized rows are selected by recorded time first and lower memory at equal time. Historical tuning names do not override the table roles.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1786_strings.cpp](1786_strings.cpp) | G++ 13.2 x64 | strings | O(n) | AC | 0.015 s | 380 KB | 11304047 |
| [1786_strings.go](1786_strings.go) | Go 1.14 x64 | strings | O(n) | AC | 0.031 s | 1088 KB | 11289804 |
| [1786_strings.java](1786_strings.java) | Java 1.8 | strings | O(n) | AC | 0.109 s | 1576 KB | 11304048 |
| [1786_strings.py](1786_strings.py) | Python 3.12 x64 | strings | O(n^2) | AC | 0.109 s | 408 KB | 11304049 |
| [1786_strings.rs](1786_strings.rs) | Rust 1.75 x64 | strings | O(n) | AC | 0.031 s | 216 KB | 11289809 |
| [1786_strings_optimized.rs](1786_strings_optimized.rs) | Rust 1.75 x64 | strings | O(N) | AC | 0.046 s | 60 KB | 11338276 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1786_strings_optimized.cpp](1786_strings_optimized.cpp) | G++ 13.2 x64 | strings | O(n) | AC | 0.015 s | 120 KB | 11304276 |
| [1786_strings_optimized.java](1786_strings_optimized.java) | Java 1.8 | strings | O(n) | AC | 0.078 s | 392 KB | 11304277 |
| [1786_strings_optimized.py](1786_strings_optimized.py) | Python 3.12 x64 | strings | O(L) time; O(L) space | AC | 0.093 s | 380 KB | 11338275 |
