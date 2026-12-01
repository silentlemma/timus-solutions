# 2149. Turning ASCII pigeons into a neat pattern

[Timus 2149](https://acm.timus.ru/problem.aspx?space=1&num=2149) · difficulty 148 · implementation

Original problem by Kirill Borozdin, from the Ural Team Programming Contest 2019.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

n pigeons sit in a row, n even, each looking left or right, and they are
drawn as ASCII art. The row is neat when the left half looks one way and
the right half the other, or when the pigeons at even positions look one
way and those at odd positions the other. Find the fewest pigeons to turn
around. The limits are 0.5 seconds and 256 MB.

## Input

n, 2 ≤ n ≤ 100, then three lines of 5n − 1 characters with the pigeons:
`<@..`, `.OO=`, `./\.` for a pigeon looking left and `..@>`, `=OO.`,
`./\.` for one looking right, separated by columns of dots.

## Output

The fewest turns.

## Checking

The manifest uses exact comparison: the runner compares complete output strings after rstrip() on both. Trailing whitespace is ignored; leading whitespace, leading zeroes, extra tokens and altered numeric spelling are not ignored. Print the single minimum as an ordinary decimal integer.

## Examples

### Example 1

Input:

```
10
..@>...@>...@>...@>...@>...@>...@>...@>...@>.<@..
=OO..=OO..=OO..=OO..=OO..=OO..=OO..=OO..=OO...OO=
./\.../\.../\.../\.../\.../\.../\.../\.../\.../\.
```

Output:

```
4
```

### Example 2

Input:

```
6
<@.....@>.<@.....@>...@>...@>
.OO=.=OO...OO=.=OO..=OO..=OO.
./\.../\.../\.../\.../\.../\.
```

Output:

```
1
```

## Solution

Only the first line is needed: with zero-based indices, pigeon i looks
left exactly when the character at position 5i is `<`. Check four
candidate neat patterns, in two pairs of opposites. Count the pigeons
that differ from "left half looks left, right half looks right"; its
opposite pattern differs at exactly the other pigeons, so it needs n
minus that count. The same holds for "even positions look left, odd ones
right". The answer is the smallest of the four numbers, found in O(n).

Let I be input bytes. Full time is O(I+n), O(n) for the canonical four-line drawing. The orientation counters use O(1) words, but storing input is additional: basic C++/Go/Java/Python retain the top row in O(n) space; Rust retains the complete input String in O(I). Optimized Python retains the top bytes row and creates row[::10], so its peak storage is O(n), not constant. Optimized C++ actually allocates row[500] and row_format[16]: O(MAX_N) fixed-capacity storage with MAX_N=100, constant under this task cap. Optimized Java uses a 4096-byte refill buffer and a 21-byte numeric-output array, with O(1) working space independent of n. Arbitrary prefix whitespace may affect bytes read; it is not an extra pigeon. None of these storage bounds removes the input scan.

The own first example has ten pigeons and minimum four turns. The second has six pigeons; one of the last two positions breaks a suitable neat pattern, so its minimum is one. Both examples were constructed here, and their exact drawings are stored with the tests.

## Optimized solutions

All implementations solve the same four Hamming-distance targets. Optimized C++ replaces iostream/string with scanf into a 500-byte fixed array, sufficient for at most 499 row characters plus NUL. It explicitly consumes both lower rows; basic C++/Go/Java/Python use only the top row, while Rust reads all input. Optimized Java reads the top row directly with a real 4096-byte refill buffer, advancing five columns between first characters and four after the last pigeon. It avoids Scanner, top-row String and formatted numeric output. It need not explicitly drain the lower rows; buffering may already have read them.

Optimized Python counts L left-facing pigeons, F in the first half and E at even zero-based positions. With h=n/2, costs for the half-pattern pair have minimum h−|2F−L|; the alternating pair similarly gives h−|2E−L|. Thus answer=h−max(|2F−L|,|2E−L|). The stride slice row[::10] selects every other first character; the canonical top line has no other less-than sign. These are arithmetic/counting differences, not a claim that PyPy is inherently faster.

Accepted pairs remain unchanged: C++ base#11304075 0.015 s/392 KB and optimized#11304538 0.015 s/104 KB; Java base#11304076 0.125 s/1576 KB and optimized#11327419 0.093 s/360 KB. The older Java optimized#11304539 0.14 s/392 KB remains a separate historical observation, not the current source receipt. Python basic#11295006 0.078 s/412 KB uses CPython 3.12, while optimized#11323575 0.125 s/244 KB uses PyPy 3.10. Cross-runtime memory differences do not prove an implementation speedup or a current admission rule. The old 30% rule is removed. All five readable bases and three distinct variants remain.

## Language notes

Every family uses the shared [rating criteria](../../RATING_CRITERIA.md), with no separate language or first-place target. Ordinary top 10 OR top 15%, shared ties and percentages rounded up. If the exact compiler has 1–10 eligible foreign submissions, reference first/second/third replaces ranks, allowing 15% regression and at least one displayed time tick; our memory below 1024 KB is waived, otherwise BOTH metrics apply. Foreign times below 0.015 s and our author are excluded before cohort selection; only our faster times are floored. No 30%-gain or missing-peer admission shortcut.

Current cached C++ basic and optimized both pass time 1/134, memory waived despite basic memory 66/134. Java optimized passes time 1/54; basic time 7/54 passes but memory 14/54 fails both top10 and top15%, so the base is retained for teaching. Python basic passes time 2/79 with memory waived; PyPy variant time 64/79 fails despite memory 1/79, so its existing asterisk remains. Basic CPython already closes this family; no duplicate is needed. Go has THREE exact 1.14 rivals: third#10538521 at 0.031 s/1064 KB gives limits 0.046 s/1223.60 KB, admitting our 0.015 s/1100 KB in BOTH metrics. Rust has ONE exact 1.75 rival#11187940 at 0.046 s/464 KB, with time limit 0.062 s; our 0.046 s/240 KB passes time only. These are cached cohort observations, not live ranks or proof of portable speed.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [2149_implementation.cpp](2149_implementation.cpp) | G++ 13.2 x64 | implementation | O(I+n) | AC | 0.015 s | 392 KB | 11304075 |
| [2149_implementation.go](2149_implementation.go) | Go 1.14 x64 | implementation | O(I+n) | AC | 0.015 s | 1100 KB | 11295005 |
| [2149_implementation.java](2149_implementation.java) | Java 1.8 | implementation | O(I+n) | AC | 0.125 s | 1576 KB | 11304076 |
| [2149_implementation.py](2149_implementation.py) | Python 3.12 x64 | implementation | O(I+n) | AC | 0.078 s | 412 KB | 11295006 |
| [2149_implementation.rs](2149_implementation.rs) | Rust 1.75 x64 | implementation | O(I+n) | AC | 0.046 s | 240 KB | 11295008 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [2149_implementation_optimized.cpp](2149_implementation_optimized.cpp) | G++ 13.2 x64 | implementation | O(I+n) | AC | 0.015 s | 104 KB | 11304538 |
| [2149_implementation_optimized.java](2149_implementation_optimized.java) | Java 1.8 | implementation | O(I+n) | AC | 0.093 s | 360 KB | 11327419 |
| [2149_implementation_optimized.py](2149_implementation_optimized.py) \* | PyPy 3.10 x64 | implementation | O(I+n) | AC | 0.125 s | 244 KB | 11323575 |

\* Accepted; the rating target is not yet met. This version may be optimized further.
