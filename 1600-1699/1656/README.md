# 1656. Far Away Kingdom's Army

[Timus 1656](https://acm.timus.ru/problem.aspx?space=1&num=1656) · difficulty 206 · constructive

Original problem by Vladimir Yakovlev (idea by Magaz Asanov), from the NEERC 2008 Eastern Subregional Quarterfinal.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

Arrange n² soldiers of given heights in an n × n square so that in every
row and every column the tallest stands in the middle and heights never
grow from the middle towards either end.

Time limit: 1 second. Memory limit: 64 MB.

## Input

The first line contains odd integer n, 3≤n≤9. Each of the next n² lines contains one integer height from 170 to 200 inclusive. Equal heights are allowed.

## Output

The square, n rows of n heights. Any valid arrangement is accepted.

## Checking

The repository uses `judging: checker`, accepting any arrangement with the exact input multiset and the required row/column inequalities. The checker splits output into exactly n² digit-only integer tokens and groups them in row-major order; it does not enforce physical line breaks. Leading zeros are accepted after integer conversion, but plus/minus signs and decimal points are rejected by the digit-only test. Empty, extra, missing or changed-height output fails. Equal heights and nonsymmetric mirror positions are legal: on each side separately, values must never increase with distance from that row/column centre. The reference-output argument is unused. The displayed arrangement is one example; the former published example is retained as test 09.

## Examples

### Example 1

Input:

```
3
178
170
177
171
176
172
175
173
174
```

Output:

```
173 177 172
176 178 175
171 174 170
```

## Solution

Rank the cells by the pair (nearer, farther) of their distances from the
centre row and the centre column, and give the tallest soldiers to the
lowest ranks. Along a row at distance a from the centre, a cell at
distance b has rank (b, a) while b < a and (a, b) from then on: either
way the rank grows as b grows, so on each side of the middle the heights
never increase outwards. Columns are the same by symmetry. Cells with
equal rank are mirror images, never on the same side of one line.
`O(n² log n)`; Go’s stable sort: `O(n² log² n)`.

Pitfalls:

- "never grow towards the ends" allows equal heights (test 02);
- many arrangements are valid, so a checker verifies the rules and the
  set of heights.

The constructions are checked by direct multiset equality and all comparable cell pairs on each outward row/column ray, independently of their assignment order. Both Python constructions and the actual checker are exercised on exhaustive small height multisets and random inputs; all allowed square sizes are covered.

## Optimized solutions

C++ `1656_constructive_optimized.cpp` and Java `1656_constructive_optimized.java` count the H=31 possible heights and enumerate the same lexicographic (near,far) distance keys as the teaching algorithm, not Manhattan-distance levels. For each key they emit its sign-reflected cells and, if near≠far, the transposed offsets. Zero-offset signs and equal-offset transposes are skipped, so every cell is filled exactly once. Equal-key cells cannot lie at different outward distances along one ray of a row or column; arbitrary height order within that key is safe. The height pointer only decreases H times in total. Time O(n²+H); C++ uses fixed int counts[31] and grid[9][9], 448 bytes of array elements even at n=3, before scalar/stdio storage. Java uses counts[31] and an actual n×n int grid plus object headers/I/O/output builder.

Only Python `1656_constructive_optimized.py` uses Manhattan levels r=|row-mid|+|column-mid|. An outward step increases r, so consuming a descending height interval per level is also correct. Level sizes are 1 for r=0, 4 r for 1≤r≤mid, and 4(n−r) beyond mid. Their prefix offsets partition all n² heights. The program keeps a bytearray of n² expanded heights, H integer counts and n offsets, and prints row by row without a full grid. Input expects one height per line. It takes O(n²+H) time and O(n²+H+n) records/bytes. This distinct construction need not produce the same grid as C++/Java.

Rust `1656_constructive_sorting.rs` uses the (near,far) keys, but scans all n² cells for each of O(n²) keys. Thus O(n⁴+H) time, not the C++/Java emission bound. Its fixed arrays are 31 u8 counts plus 81 u8 grid elements (112 payload bytes), with a 20-byte number buffer and C I/O storage. Frequencies≤81 and heights≤200 fit u8. For n≤9 there are at most 15 keys and 1215 cell tests. It keeps the simple comparison-sort source. The raw paired Rust measurements remain 0.031 s / 220 KB → 0.001 s / 44 KB.

Newer Go `1656_constructive_parsing_optimized.go` keeps the original stable coordinate sort; its change is specialized int parsing/output, not Manhattan enumeration or a new asymptotic algorithm. Unlike fmt-based teaching input, its fastScan retains the entire raw input via ioutil.ReadAll. Its #11328887 pair is 0.015 s / 980 KB, compared with teaching #11288581 at 0.031 s / 1152 KB. All comments and distinct teaching versions are retained.

- `1656_constructive_optimized.cpp`: 0.001 s / 108 KB; base `1656_constructive.cpp`: 0.001 s / 180 KB; relative change: time -0.0%, memory -40.0%.
- `1656_constructive_optimized.java`: 0.078 s / 472 KB; base `1656_constructive.java`: 0.156 s / 4188 KB; relative change: time -50.0%, memory -88.7%.
- `1656_constructive_optimized.py`: 0.109 s / 268 KB; base `1656_constructive.py`: 0.046 s / 436 KB; relative change: time +137.0%, memory -38.5%.

## Language notes

Current coverage uses the shared [rating criteria](../../RATING_CRITERIA.md), including time only strictly below 1024 KB, exact-compiler sparse references and timer ticks. There is no separate first-place or 30% improvement admission, and empty rivals never prove a rank. Raw Accepted times below 0.015 s remain in the table; the audit floors our time to 0.015 and excludes faster rival rows. The preserved snapshot below is historical policy/measurements, not the current decision.

Current covering sources: C++ teaching `1656_constructive.cpp` (its counted alternative also qualifies); Go `1656_constructive_parsing_optimized.go`; Java `1656_constructive_optimized.java`; Python CPython teaching `1656_constructive.py`; Rust teaching `1656_constructive.rs` (counting alternative also qualifies). Keep separate teaching Go/Java for correctness and clarity despite their speed/metric misses. No duplicate fast files are needed. Go has one eligible exact-version rival #10218734 at 0.015 s / 976 KB. Teaching 0.031 s / 1152 KB meets the one-tick time limit but exceeds the 1122.40 KB memory limit; newer 0.015 s / 980 KB is below 1024 KB, so only time matters and it passes.

CPython has seven exact-version rivals: third #11125724 at 0.046 s / 1088 KB gives time limit 0.062 s. Teaching #11308832 at 0.046 s / 436 KB passes time-only. The retained PyPy #11309461 at 0.109 s / 268 KB has eleven exact-version rivals, uses ordinary ranking and time place 12/19: it misses top ten and top 15%, so its existing star remains. It does not supply current Python coverage. Its displayed time is slower than the CPython base while using less memory; the interpreter differs, so this is not a controlled algorithm speed comparison. Rust has no eligible current-version rival but one older Rust 1.58 rival after same-language fallback; ordinary rank comparison applies, not a same-version sparse reference or empty-sample coverage. All ten source files, comments and paired Accepted/compiler/time/memory fields are unchanged.

### Historical snapshot: 1–2 November 2026

The following entries preserve the old report and its measurements. At that time the report used top-ten/top-15%-both-metrics for C++ and first place for other families, and treated empty samples as formal coverage. Those rules and then-named covering sources are obsolete; use the current mapping above.

- C++: preferred teaching base `1656_constructive.cpp`; covering source `1656_constructive.cpp`; time/memory places 1/1, other-author entries 48/48.

- Go: preferred teaching base `1656_constructive.go`; covering source `1656_constructive.go`; time/memory places 1/1, other-author entries 0/0.

- Java: preferred teaching base `1656_constructive.java`; covering source `1656_constructive_optimized.java`; time/memory places 1/1, other-author entries 2/2.

- Python/PyPy: preferred teaching base `1656_constructive.py`; covering source `1656_constructive_optimized.py`; time/memory places 9/2, other-author entries 13/13.

- Rust: preferred teaching base `1656_constructive.rs`; covering source `1656_constructive.rs`; time/memory places 1/1, other-author entries 0/0.

## Solutions

The simple table includes the preferred teaching sources and preserved Accepted alternatives. The language notes identify the preferred base for each family.

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1656_constructive.cpp](1656_constructive.cpp) | G++ 13.2 x64 | constructive | O(n² log n) | AC | 0.001 s | 180 KB | 11308831 |
| [1656_constructive.go](1656_constructive.go) | Go 1.14 x64 | constructive | O(n² log² n) | AC | 0.031 s | 1152 KB | 11288581 |
| [1656_constructive.java](1656_constructive.java) | Java 1.8 | constructive | O(n² log n) | AC | 0.156 s | 4188 KB | 11288583 |
| [1656_constructive.py](1656_constructive.py) | Python 3.12 x64 | constructive | O(n² log n) | AC | 0.046 s | 436 KB | 11308832 |
| [1656_constructive.rs](1656_constructive.rs) | Rust 1.75 x64 | constructive | O(n² log n) | AC | 0.031 s | 220 KB | 11308833 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1656_constructive_optimized.cpp](1656_constructive_optimized.cpp) | G++ 13.2 x64 | constructive | O(N^2+H) | AC | 0.001 s | 108 KB | 11308068 |
| [1656_constructive_optimized.java](1656_constructive_optimized.java) | Java 1.8 | constructive | O(N^2+H) | AC | 0.078 s | 472 KB | 11308073 |
| [1656_constructive_optimized.py](1656_constructive_optimized.py) \* | PyPy 3.10 x64 | constructive | O(N^2+H) time, O(N^2+H+N) compact bytes/counts; H31 | AC | 0.109 s | 268 KB | 11309461 |
| [1656_constructive_sorting.rs](1656_constructive_sorting.rs) | Rust 1.75 x64 | constructive, sorting | O(n⁴+H) time; O(n²+H) space | AC | 0.001 s | 44 KB | 11325532 |
| [1656_constructive_parsing_optimized.go](1656_constructive_parsing_optimized.go) | Go 1.14 x64 | constructive, parsing | O(n² log² n) | AC | 0.015 s | 980 KB | 11328887 |

\* Accepted; the rating target under [RATING_CRITERIA.md](../../RATING_CRITERIA.md) is not yet met. This version may be optimized further.
