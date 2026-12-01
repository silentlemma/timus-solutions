# 1572. Yekaterinozavodsk Great Well

[Timus 1572](https://acm.timus.ru/problem.aspx?space=1&num=1572) · difficulty 146 · geometry

Original problem by Alexander Ipatov and Alex Samsonov, from the USU Junior Contest (the Fourteenth Open Team Programming Contest for Schoolchildren of the Sverdlovsk Region), October 2007.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

The opening of a well and up to 100 manhole covers are each a circle
(type 1, size = radius), a square (type 2) or an equilateral triangle
(type 3, size = side), with integer sizes 1 … 100. A flat cover may be
turned and moved in space in any way. Count the covers that can be
dropped into the well.

Time limit: 1 second. Memory limit: 64 MB.

## Input

The type and size of the well, then N (1 ≤ N ≤ 100) and the type and
size of each cover.

## Output

The number of covers that fit through.

## Checking

Repository tests compare the complete output text, ignoring only trailing whitespace. Preserve meaningful spaces, line breaks, case and punctuation.

## Examples

### Example 1

Input:

```
2 10
3
3 20
1 5
2 11
```

Output:

```
2
```

### Example 2

Input:

```
1 5
2
2 10
1 6
```

Output:

```
1
```

## Solution

A cover held upright and pushed straight down meets the plane of the
opening along parallel chords of itself, so it passes when, in some
direction, its longest chord fits into the opening. The cover's best
direction gives a circle's diameter 2 r, a square's side a and a
triangle's height a·√3/2 (the chords parallel to a height). The opening
holds segments up to its longest one: a circle's diameter 2 R, a
square's diagonal A·√2 and a triangle's side A.

Squared and multiplied by 4, all these lengths are integers: 16 r², 4 a²
and 3 a² for the covers, 16 R², 8 A² and 4 A² for the well, so the
comparison is exact and a cover that just touches still passes. `O(N)`.
The answers agree with an independent program for every pair of a well
and a cover of any shape and size.

Pitfalls:

- the size of a circle is its radius, not its diameter;
- a triangle passes by its height, not by its side, so a triangle of
  side 16 still goes into a square well of side 10 (test 06);
- equal sizes pass: a square of side 10 goes through a circle of
  radius 5 (the second example), so floating-point comparisons need care.

Geometric work is O(N) with O(1) numeric state: one scaled hole value, one cover pair and an answer count. Simple C++/Go/Java process covers as they arrive, with ordinary input buffers. Simple Python additionally retains all input tokens and an N-pair covers list, O(I+N) storage; simple Rust retains the input String and parsed numeric Vec, also O(I+N). Optimized Rust discards each parsed cover and keeps bounded buffers. Optimized Python likewise discards covers and tokenizes in 4096-byte chunks; its storage is O(B+T) for fixed chunk size B and the pending token length T, separate from constant geometric state. No source needs an N-cell geometric DP table.

## Optimized solutions

`1572_geometry_optimized.py` remains byte-identical. Its exact CPython 3.12 Accepted #11325457 is 0.078 s / 720 KB. The saved 20 November 2026 comparison recorded time 4/28 and memory 18/28; memory below 1024 KB leaves time alone, so the top-ten target passes and there is no Python marker. The earlier PyPy 3.10 run #11325701 at 0.140 s / 264 KB is retained as a separate historical runtime comparison. These pairs belong to separate runs and are never combined; all teaching sources remain.

`1572_geometry_optimized.py`. Keep exact squared-chord comparisons using NARROWEST/WIDEST shape coefficients, including equality. Read each cover, test its scaled integer square, then discard it instead of retaining the covers list. O(n) time and constant geometric state plus token buffers. Flush the single answer before direct interpreter exit; the simple geometric derivation remains.

Compared with `1572_geometry.py`: selected CPython time 0.093 s → 0.078 s; memory 384 KB → 720 KB. Time is lower by 16.13%, while memory increases by 87.5%; this run qualifies by its time rank, not a 30% improvement. The earlier 0.14 s / 264 KB PyPy measurement is retained above as a memory tradeoff.

`1572_geometry_optimized.rs`. Keep the same exact squared-chord comparison using NARROWEST and WIDEST shape factors, including equality. Read each cover directly, compare its u64 scaled square with the hole and discard it, instead of retaining the whole parsed vector. Direct output replaces formatting. O(n) time and O(1) auxiliary space; the readable geometric derivation and basic source remain.

Compared with `1572_geometry.rs`: time 0.031 s → 0.046 s; memory 228 KB → 60 KB.

The optimized Java solution parses the numbers by hand from a 4 KB
buffer filled from `System.in` instead of creating a `Scanner`, so the
JVM does not load the scanner and its regular expressions; the
comparison of the squared lengths is the same:
{1572_geometry_optimized.java}.

### Measured gains

Paired measurements describe each implementation’s own observed tradeoff. Current admission follows the shared rating policy, including time-only comparison below 1024 KB; a universal 30% gain is not required. The selected Python result meets its time target, and the Java percentages below retain their own comparison pairs. Negative reduction denotes increased cost.

- `1572_geometry_optimized.java`: time reduction +44.29%; memory
  reduction +80.86%; base: `1572_geometry.java`.

## Language notes

Use the shared [rating criteria](../../RATING_CRITERIA.md): top ten or top 15% for all five families; below 1024 KB compare time only. With 1–10 eligible rivals on the exact compiler, replace ranks by the robust first/second/third reference and the 15% allowance, with at least one displayed timer tick for time. Rival runs below 0.015 s are excluded before cohort selection; a candidate time below 0.015 s is instead floored to 0.015 s. Ties share a rank. A 30% improvement or a separate first-place language target is not a current admission route.

Current qualifying coverage uses unchanged simple C++/Go/Rust and distinct optimized Java/Python. Separate teaching Java/Python remain even though their own metrics miss the target. Rust has eligible numerical same-family evidence in the current audit; the old no-rival/improvement admission claim is obsolete. All source hashes, example/test bytes and Accepted measurement pairs remain unchanged.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1572_geometry.cpp](1572_geometry.cpp) | G++ 13.2 x64 | geometry | O(N) | AC | 0.015 s | 128 KB | 11287799 |
| [1572_geometry.go](1572_geometry.go) | Go 1.14 x64 | geometry | O(N) | AC | 0.031 s | 1072 KB | 11287801 |
| [1572_geometry.java](1572_geometry.java) | Java 1.8 | geometry | O(N) | AC | 0.140 s | 1776 KB | 11287805 |
| [1572_geometry.py](1572_geometry.py) | Python 3.12 x64 | geometry | O(N) | AC | 0.093 s | 384 KB | 11287803 |
| [1572_geometry.rs](1572_geometry.rs) | Rust 1.75 x64 | geometry | O(N) | AC | 0.031 s | 228 KB | 11287810 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1572_geometry_optimized.java](1572_geometry_optimized.java) | Java 1.8 | geometry | O(N) | AC | 0.078 s | 340 KB | 11304529 |
| [1572_geometry_optimized.rs](1572_geometry_optimized.rs) | Rust 1.75 x64 | geometry | O(n) time; O(1) space | AC | 0.046 s | 60 KB | 11325506 |
| [1572_geometry_optimized.py](1572_geometry_optimized.py) | Python 3.12 x64 | geometry | O(n) time; O(1) state plus bounded token buffers | AC | 0.078 s | 720 KB | 11325457 |
