# 1470. UFOs

[Timus 1470](https://acm.timus.ru/problem.aspx?space=1&num=1470) · difficulty 253 · fenwick

Original problem by Dmitry Zhukov, from the contest of the Ural State University and Orel State Technical University at the Petrozavodsk Summer Training Camp, August 2006.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

A cube of N × N × N unit sectors (1 ≤ N ≤ 128, coordinates from 0 to
N − 1) starts empty. Records arrive one per line. "1 x y z K" changes
the number of objects in sector (x, y, z) by K (−20000 ≤ K ≤ 20000);
no sector ever goes below zero. "2 x1 y1 z1 x2 y2 z2" asks how many
objects lie in the box x1 ≤ x ≤ x2, y1 ≤ y ≤ y2, z1 ≤ z ≤ z2. "3"
ends the input. There are at most 100002 records.

Time limit: 2 seconds. Memory limit: 64 MB.

## Input

N, then the records, the last of them "3".

## Output

The answer to each question on its own line.

## Checking

Compare the complete output exactly after removing trailing whitespace only. Leading whitespace, internal spaces, line breaks, case and extra tokens remain significant.

## Examples

### Example 1

Input:

```
2
2 1 1 1 1 1 1
1 0 0 0 1
1 0 1 0 3
2 0 0 0 0 0 0
2 0 0 0 0 1 0
1 0 1 0 -2
2 0 0 0 1 1 1
3
```

Output:

```
0
1
4
2
```

## Solution

A Fenwick tree works in any number of dimensions: cell (i, j, w) holds
the sum over the block of sectors whose indices end at i, j and w and
are as long as their lowest set bits. A change walks i upwards and,
inside it, j and w upwards; a prefix sum over [1, x] × [1, y] × [1, z]
walks all three downwards. Each walk has at most 8 steps per axis, so an
update or prefix sum costs at most 8³ cell visits. The sum over a box comes from
inclusion and exclusion over its eight corners, the corners on the
lower side shifted by one. The tree takes (N + 1)³ 64-bit cells, about
17 MB. `O(log³ N)` per record.

Pitfalls:

- the coordinates start at 0, while a Fenwick tree starts at 1, so
  every index moves up by one (tests 03, 04);
- the counts in all sectors together reach 2·10⁹, and the partial sums
  of the eight-corner formula go past the 32-bit range, so sums are
  64-bit (gen4);
- questions may come before any change and a change may be 0 (tests
  01, 02).

## Optimized solutions

The C++ revision keeps the flat signed 32-bit Fenwick cells and wide inclusion–exclusion totals. Fixed 16 KB numeric input/output buffers replace scanf and per-answer printf. Update/query ranges, signs and the existing overflow bounds are unchanged.

Exact-source Accepted (G++ 13.2 x64, #11326644: 0.062 s / 8124 KB); teaching base `1470_fenwick.cpp`: 0.375 s / 16552 KB. The previous optimized measurement was 0.359 s / 8144 KB. In the saved 20 November 2026 comparison, time place is 1/90, memory place 1/90; below 1 MiB the policy evaluates the time rank only.

Keep the three-dimensional Fenwick tree but store node sums in 32-bit cells. Nonnegative sector values imply each node is at most the total legal mass, which is below the signed 32-bit maximum. Prefix totals and intermediate inclusion–exclusion expressions still use sufficiently wide arithmetic. This reduces tree storage without changing update ranges or query signs. Python additionally reads one operation at a time instead of retaining all input tokens and answers.

- `1470_fenwick_optimized.cpp`: time reduction +83.47%; memory reduction +50.92%; base: `1470_fenwick.cpp`.
- `1470_fenwick_optimized.go`: 0.140 s / 10320 KB; base `1470_fenwick.go`: 0.156 s / 20044 KB; relative change: time -10.3%, memory -48.5%.
- `1470_fenwick_optimized.java`: 0.187 s / 12064 KB; base `1470_fenwick.java`: 0.281 s / 20908 KB; relative change: time -33.5%, memory -42.3%.
- `1470_fenwick_optimized.py`: 0.734 s / 16836 KB; base `1470_fenwick.py`: 0.890 s / 61120 KB; relative change: time -17.5%, memory -72.5%.
- `1470_fenwick_optimized.rs`: 0.046 s / 11476 KB; base `1470_fenwick.rs`: 0.125 s / 19804 KB; relative change: time -63.2%, memory -42.1%.

## Language notes

Tree storage is O(N³), but it is not the complete auxiliary-space bound for every source. Simple Python retains split input and Q answers plus final output; simple and optimized Rust retain I input bytes and O output characters; Java accumulates output. Thus add O(I+Q+O) where those buffers are retained. Streaming variants need only bounded buffers beyond the tree; optimized Python processes one record at a time and writes answers incrementally. Initialization costs O(N³), followed by O(log³N) per operation.

The shared [criteria](../../RATING_CRITERIA.md) apply; no separate first-place or 30%-improvement rule, and empty samples do not imply numeric admission. Only strictly below 1024 KB can memory be ignored; every listed optimized version here exceeds that threshold and must satisfy both metrics.

Saved optimized comparisons: C++ time/memory 1/90 and 1/90; Go 1/3 and 1/3 in its recorded cohort; Java 1/50 and 1/50. PyPy has four exact-version rivals and passes selected-reference limits 1.65255 s / 36298.60 KB with 0.734 s / 16836 KB. Rust has two exact-version rivals and passes 0.32315 s / 20815.00 KB with 0.046 s / 11476 KB. Small exact cohorts use reference/jitter/tick rules, not an alternative ordinary top-ten test. Teaching versions and paired historical measurements remain.

## Solutions

The simple table includes the preferred teaching sources and preserved Accepted alternatives. The language notes identify the preferred base for each family.

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1470_fenwick.cpp](1470_fenwick.cpp) | G++ 13.2 x64 | fenwick | O(log^3 N) per record | AC | 0.375 s | 16552 KB | 11286549 |
| [1470_fenwick.go](1470_fenwick.go) | Go 1.14 x64 | fenwick | O(log^3 N) per record | AC | 0.156 s | 20044 KB | 11286550 |
| [1470_fenwick.java](1470_fenwick.java) | Java 1.8 | fenwick | O(log^3 N) per record | AC | 0.281 s | 20908 KB | 11286552 |
| [1470_fenwick.py](1470_fenwick.py) | PyPy 3.10 x64 | fenwick | O(log^3 N) per record | AC | 0.890 s | 61120 KB | 11286551 |
| [1470_fenwick.rs](1470_fenwick.rs) | Rust 1.75 x64 | fenwick | O(log^3 N) per record | AC | 0.125 s | 19804 KB | 11286553 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1470_fenwick_optimized.cpp](1470_fenwick_optimized.cpp) | G++ 13.2 x64 | fenwick | O(log^3 N) per operation | AC | 0.062 s | 8124 KB | 11326644 |
| [1470_fenwick_optimized.go](1470_fenwick_optimized.go) | Go 1.14 x64 | fenwick | O(log^3 N) per operation | AC | 0.140 s | 10320 KB | 11308810 |
| [1470_fenwick_optimized.java](1470_fenwick_optimized.java) | Java 1.8 | fenwick | O(log^3 N) per operation | AC | 0.187 s | 12064 KB | 11308811 |
| [1470_fenwick_optimized.py](1470_fenwick_optimized.py) | PyPy 3.10 x64 | fenwick | O(log^3 N) per operation | AC | 0.734 s | 16836 KB | 11308813 |
| [1470_fenwick_optimized.rs](1470_fenwick_optimized.rs) | Rust 1.75 x64 | fenwick | O(log^3 N) per operation | AC | 0.046 s | 11476 KB | 11308812 |
