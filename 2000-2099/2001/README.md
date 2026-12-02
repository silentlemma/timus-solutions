# 2001. Mass Without Containers

[Timus 2001](https://acm.timus.ru/problem.aspx?space=1&num=2001) · difficulty 22 · math

Original problem by Oleg Merkurev, prepared by Kirill Devyatkin; Ural Regional Team Programming Contest 2013.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

**Current Accepted receipts.** These revised files now have their own source-matched Accepted: `2001_math_optimized.java` — #11334947, 0.078 s / 364 KB. The tables use the time and memory from each single listed submission. Comparisons and rank observations labelled historical below refer to earlier receipts and do not override the current tables. Readable basic versions remain.

**Current rating check (saved cohorts).** Covered language families: cpp, go, java, python, rust. Memory below 1024 KB is ignored; at or above 1024 KB both time and memory are checked. Basic teaching versions are retained regardless of speed when another source covers the language.

## Task

Two baskets are weighed three times. Initially each contains its own
berries. Next all berries from the second basket are transferred into
the first, and both baskets are weighed. Finally all berries in the
first are moved into the second, and both are weighed again. Recover the
original berry mass in each basket; the baskets themselves keep their
mass throughout.

## Input

Three input lines contain `a1 b1`, `a2 b2` and `a3 b3`, respectively,
in chronological order. Each reading is an integer from 0 to 10000.
The readings describe the stated transfers. Time 0.5 seconds, memory 64 MB.

## Output

Output one line containing two space-separated integers: the original mass
of berries in the first and second basket, in that order.

## Checking

Outputs are compared token by token.

## Examples

```
10 7
12 5
3 14
```

```
7 2
```

In this own example the empty baskets weigh 3 and 5, and their original berry masses are 7 and 2. The first readings are therefore 10 and 7. Moving all berries to the first gives 12 and 5; moving them all to the second gives 3 and 14. Subtract the empty-basket readings from the original ones to recover 7 and 2. Every weighing totals 17.

## Solution

Let the empty baskets weigh c and d and the berries x and y. The first
weighing gives a1 = c + x and b1 = d + y. After the second basket is
emptied into the first, b2 = d; after the first is emptied into the
second, a3 = c. So x = a1 − a3 and y = b1 − b2; the readings a2 and b3
are not needed. `O(1)`.

## Optimized solutions

`2001_math_optimized.java`. Keep the two exact differences a1−a3 and b1−b2 after reading all six values. O(1) arithmetic and fixed buffers. All numeric fields used by the computation are consumed before output. Reuse one 256-byte array for input and then output, reserving twelve bytes per signed int; reverse only its newly written digits. This removes separate input/output/digit arrays without overwriting any value still needed by the algorithm. Time for parsing/output is linear in consumed bytes; buffer storage is fixed.

**Historical measurements.** Exact-source Java 1.8 Accepted #11327769: 0.078 s / 364 KB. The saved compiler-cohort comparison of 20 November 2026 gives time rank 3/1109 and memory rank 7/1109. Below 1024 KB only time is required; rank 3 passes the shared top-ten or top-15% rule and the row correctly has no asterisk. There is no separate first-place target. Earlier optimized run #11303655 (0.125 s / 344 KB) is retained as a separate historical pair, not this source’s previous measurement. Teaching sources remain unchanged.

- `2001_math_optimized.java`: 0.078 s / 364 KB; retained teaching base `2001_math.java`: 0.156 s / 1608 KB.

Historical previous-revision description and measurements: The optimized solutions (C++, Java) compute the same two differences.
C++ skips the readings a2 and b3 with `%*d` in `scanf` instead of using
`iostream`: 124 KB instead of 396 KB, with the same time. Java parses
the numbers by hand from `System.in` instead of using `Scanner`: 0.125 s
instead of 0.156 s and 344 KB instead of 1608 KB.

`2001_math_optimized.go` keeps the two differences but replaces fmt scanning with a 64-byte bufio.Reader and manual decimal conversion, then writes through a 32-byte slice using strconv.AppendInt. It reads all six fields, discarding the two combined readings. Accepted #11301801 is 0.015 s / 916 KB; the retained simple Go is 0.031 s / 1088 KB. These are observed pairs, not a new asymptotic algorithm.

`2001_math_optimized.py` and `2001_math.py` both use the same sys.stdin.buffer.read().split(), map(int, ...) and six-value unpacking. The optimized file prints a1−a3 and b1−b2 directly at module scope; the simple file calls main and a helper returning the two differences. Input handling and arithmetic are the same. Accepted #11301805 is 0.078 s / 364 KB versus the simple file’s 0.093 s / 384 KB; a one-tick observed difference does not prove that removing those calls caused the timing change.

## Language notes

C++ simple uses iostream and a pair-returning helper; optimized C++ uses scanf with %*d for a2 and b3, still consuming those fields without assigning variables. Simple Go uses fmt with a buffered reader; its separate byte parser/output slice is described above. Simple Java uses Scanner; optimized Java consumes all six values before reusing its single 256-byte input array for output, reserving twelve bytes per signed int and reversing only newly written digits. Python’s two files share the same read/split/map/unpack input; the direct-print version changes only constant work. Rust reads a String, parses the four useful fields as i32 and skips the two unused tokens; the unchanged simple Rust also covers the fast set without a copy. Every reading and valid berry mass is at most 10000, safely within these native integer types.

There are always six readings and two subtractions, so arithmetic storage and work are O(1). If I counts input bytes including whitespace, reading is O(I); Python and Rust retain the whole input, while the optimized Go/Java byte buffers have fixed size. The table’s O(1) refers to the fixed number of bounded readings, not to zero input/output cost.

Current admission uses the shared [rating criteria](../../RATING_CRITERIA.md), including the sub-1024 KB memory waiver, exact-compiler small-cohort reference comparison and tick-aware time allowance. Separate simple sources are retained for clarity even when they do not cover the fast set. Historical measurements above do not define another admission rule.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|------------|
| [2001_math.cpp](2001_math.cpp) | G++ 13.2 x64 | math | O(1) | AC | 0.015 s | 396 KB | 11292438 |
| [2001_math.go](2001_math.go) | Go 1.14 x64 | math | O(1) | AC | 0.031 s | 1088 KB | 11292439 |
| [2001_math.java](2001_math.java) | Java 1.8 | math | O(1) | AC | 0.156 s | 1608 KB | 11303362 |
| [2001_math.py](2001_math.py) | Python 3.12 x64 | math | O(1) | AC | 0.093 s | 384 KB | 11292440 |
| [2001_math.rs](2001_math.rs) | Rust 1.75 x64 | math | O(1) | AC | 0.015 s | 228 KB | 11292442 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|------------|
| [2001_math_optimized.cpp](2001_math_optimized.cpp) | G++ 13.2 x64 | math | O(1) | AC | 0.015 s | 124 KB | 11303653 |
| [2001_math_optimized.java](2001_math_optimized.java) | Java 1.8 | math | O(1) | AC | 0.078 s | 364 KB | 11334947 |
| [2001_math_optimized.go](2001_math_optimized.go) | Go 1.14 x64 | math | O(1) | AC | 0.015 s | 916 KB | 11301801 |
| [2001_math_optimized.py](2001_math_optimized.py) | Python 3.12 x64 | math | O(1) | AC | 0.078 s | 364 KB | 11301805 |
