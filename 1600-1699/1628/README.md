# 1628. White Streaks

[Timus 1628](https://acm.timus.ru/problem.aspx?space=1&num=1628) · difficulty 164 · implementation

Original problem by Alexander Ipatov, from the Thirteenth Ural State University Open Team Programming Championship.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

A calendar is an m × n table: row i is a week, column j a day of the
week. Some k cells are painted black (the bad days), the rest are white.
A segment is a 1 × l or l × 1 rectangle of cells. Count the white
streaks: the white segments maximal by inclusion.

Time limit: 1 second. Memory limit: 64 MB.

## Input

The first line holds m, n and k (1 ≤ m, n ≤ 30000, 0 ≤ k ≤ 60000).
Each of the next k lines holds a black cell x y (1 ≤ x ≤ m, 1 ≤ y ≤ n);
the cells are distinct.

## Output

The number of white streaks.

## Checking

Local `judging: tokens` compares whitespace-separated output tokens as strings. Print one decimal integer, the number of maximal white segments. Leading/trailing whitespace is ignored; another value, extra/missing tokens or a different integer spelling such as leading zeros is rejected. Singletons count once only when no white neighbour extends them in either direction. There is no custom witness checker or floating tolerance.

## Examples

### Example 1

Input:

```
3 4 3
1 2
2 4
3 1
```

Output:

```
6
```

### Example 2

Input:

```
1 7 2
1 2
1 6
```

Output:

```
3
```

## Solution

In every row, the black cells split the row into white runs, and so do
they in every column. A run of length 2 or more is a streak. A single
white cell is different: it is a 1 × 1 segment in both directions, so it
is counted once, and only if it cannot grow either way, that is, when
its row neighbours and its column neighbours are all black or off the
table. Otherwise the cell already lies in a longer streak.

So the rows count their runs of length at least 2 plus their single
cells closed above and below, and the columns count only their runs of
length at least 2. Each row and column sorts its own black cells, and a
set checks neighbours: C++ uses an ordered set, the others hash sets.
C++ uses O(m+n+(m+k)log(k+1)) time with ordered membership. For the hash-based teaching files the usual bound is expected/amortized O(m+n+k log(k+1)), assuming ordinary hash behaviour and O(t log(t+1)) sorting of t coordinates; this is not an unconditional worst-case guarantee. The k+1 form includes k=0. Hash collisions can add a conservative O((m+k)k) term. The Java 8 primitive-sort qualification is described in Language notes.

Pitfalls:

- a single white cell must not be counted twice, once per direction
  (test 05);
- with one row or one column, every white cell is closed by the border
  in the other direction (the second example);
- an all-white table with m, n > 1 has m + n streaks, so rows and
  columns without black cells still count (test 06).

The answers match an independent accepted implementation on 120 random
calendars and the largest one.

## Optimized solutions

`1628_hashing_implementation.py`. Keep the row-major and column-major packed coordinate scans and the exact rules for singleton white cells. This additional variant resolves occupied-neighbour membership with a set of full integer row keys instead of bisect_left in the sorted row array. Hash collisions still use exact integer equality; the row/column sorted lists remain for scanning. For K blocked cells on M rows and N columns, time is expected O(K log K+M+N), state O(K) plus the fixed input buffer; hashing has no worst-case constant-time guarantee. The existing binary-search 1628_implementation_optimized.py and readable base remain unchanged. Prior CPython: 0.234 s / 6352 KB; new PyPy: 0.171 s / 12384 KB. The hash-lookup name identifies this method, and the lower-memory ordered version keeps its own receipt.

Exact-source PyPy 3.10 Accepted #11326710: 0.171 s / 12384 KB. Comparison saved 2026-11-20 on the current language-family compiler cohort: time rank 3/82, memory rank 2/82. At least 1024 KB: both strict metrics are required and pass.

- `1628_hashing_implementation.py`: 0.171 s / 12384 KB; retained teaching base `1628_implementation.py` (Python 3.12 x64): 0.218 s / 25760 KB; time change -21.6%; memory change -51.9%.

The optimized C++ solution keeps two flat arrays of keys instead of a
`vector` per row and per column and a `set` of pairs: `x · (n + 2) + y`
orders the black cells row by row, `y · (m + 2) + x` column by column.
After sorting, one pass over each array walks all rows or all columns,
and a single white cell is checked above and below by binary search for
the keys of its neighbours in the row array. The keys stay below
`30000 · 30002 + 30001 < 2³¹`, since m, n ≤ 30000, so they fit in `int`.
The numbers are parsed by hand from a 4 KB buffer refilled with `fread`:
[1628_implementation_optimized.cpp](1628_implementation_optimized.cpp).

The optimized Go solution keeps two flat slices of keys instead of a
slice per row and per column and a hash set of cells: `x · (n + 2) + y`
orders the black cells row by row, `y · (m + 2) + x` column by column.
After sorting, one pass over each slice walks all rows or all columns,
and a single white cell is checked above and below by binary search for
the keys of its neighbours in the row slice. The numbers are parsed by
hand from a 4 KB buffer instead of `fmt.Fscan`:
[1628_implementation_optimized.go](1628_implementation_optimized.go).

The optimized Java solution keeps two flat `int` arrays of keys instead
of an array per row and per column and a `HashSet` of `Long` keys:
`x · (n + 2) + y` orders the black cells row by row, `y · (m + 2) + x`
column by column. After sorting, one pass over each array walks all rows
or all columns, and a single white cell is checked above and below by
binary search for the keys of its neighbours in the row array. The keys
stay below `30000 · 30002 + 30001 < 2³¹`, since m, n ≤ 30000, so they
fit in `int`. The numbers are parsed by hand from 4 KB blocks of the
input: [1628_implementation_optimized.java](1628_implementation_optimized.java).

The optimized Python solution keeps two flat lists of integer keys
instead of a list per row and per column and a set of coordinate tuples:
`x · (n + 2) + y` orders the black cells row by row, `y · (m + 2) + x`
column by column. After sorting, one pass over each list walks all rows
or all columns, and a single white cell is checked above and below with
`bisect_left` for the keys of its neighbours in the row list. The input
is read in 4 KB chunks instead of all at once:
[1628_implementation_optimized.py](1628_implementation_optimized.py).

The optimized Rust solution keeps two flat vectors of `i32` keys instead
of a vector per row and per column and a hash set of cells:
`x · (n + 2) + y` orders the black cells row by row, `y · (m + 2) + x`
column by column. After sorting, one pass over each vector walks all
rows or all columns, and a single white cell is checked above and below
by binary search for the keys of its neighbours in the row vector. The
keys stay below `30000 · 30002 + 30001 < 2³¹`, since m, n ≤ 30000, so
they fit in `i32`. The numbers are parsed by hand from a 4 KB buffer
instead of reading the whole input into a `String`:
[1628_implementation_optimized.rs](1628_implementation_optimized.rs).

### Measured gains

Each optimized version has Accepted and reduces time or memory by at
least 30% against the base version in the same language. The base
sources are retained. Negative reduction means increased cost. The
asterisk concerns the rating target only.

- `1628_implementation_optimized.cpp`: time reduction +86.24%; memory
  reduction +90.75%; base: `1628_implementation.cpp`.

- `1628_implementation_optimized.go`: time reduction +63.20%; memory
  reduction +84.94%; base: `1628_implementation.go`.

- `1628_implementation_optimized.java`: time reduction -14.68%; memory
  reduction +86.68%; base: `1628_implementation.java`.

- `1628_implementation_optimized.py`: time reduction -7.34%; memory
  reduction +75.34%; base: `1628_implementation.py`.

- `1628_implementation_optimized.rs`: time reduction +0.00%; memory
  reduction +92.97%; base: `1628_implementation.rs`.

## Language notes

Every teaching version stores black cells, row/column containers and their coordinate lists: O(m+n+k) numeric/container storage, not O(mn). C++/Rust append row/column sentinels; Go also needs the outer slice headers even for empty rows. Java additionally keeps xs/ys, row/column counts, boxed Long set entries and one array object per row/column. Python’s defaultdict reads rows[x]/cols[y] during the full scan, creating empty lists for all m+n indices even when k=0; its whole split input adds O(I) bytes/tokens, where I is raw text length. Teaching Rust also retains O(I) input. Temporary sorting storage and allocation overhead are included in these bounds; no complete grid is allocated.

The flat ordered variants keep two k-key arrays/lists and bounded 4096-byte refills instead of m+n containers: O(k) numeric/sort storage plus the fixed input chunk. Row keys x(n+2)+y and column keys y(m+2)+x are unique and preserve both scan orders; even the maximum computed sentinel key stays below 2^31. Scans visit O(m+n+k) gaps and perform at most O(m+k) singleton-neighbour lookups. With O(k log(k+1)) sorting, binary membership gives O(m+n+(m+k)log(k+1)) time. Hashing Python retains both sorted lists plus a full-integer-key set: still O(k) space and expected O(m+n+k log(k+1)) time, with no worst-case constant hash lookup claim. In its older notation M=m,N=n,K=k.

Java 8 [Arrays.sort documentation](https://docs.oracle.com/javase/8/docs/api/java/util/Arrays.html) describes dual-pivot quicksort for int arrays, rather than promising an unconditional O(k log k) bound. We label its ordered row typical and use the conservative sorting upper bound O(k²) when considering worst cases; combined with binary lookups that is O(m+n+k²+(m+k)log(k+1)). This is a conservative analysis, not a reproduced slow judge case. The other stated hash bounds also explicitly assume their average/amortized cost model.

The current cached audit qualifies ordered C++/Go/Java/Rust and hashing PyPy #11326710; the separate lower-memory CPython ordered version remains marked because its time misses the threshold. Go/Java/Rust teaching versions also qualify; all teaching files are retained. Apply the shared [rating criteria](../../RATING_CRITERIA.md), with time only when memory is strictly below 1024 KB. Archived 2026-11-20 PyPy places 3/82 by time and 2/82 by memory remain historical observations. The measured reduction percentages are paired Accepted observations, not a separate 30% admission rule. All eleven sources, meaningful comments and compiler/Accepted/time/memory pairs are unchanged. There are at most m+n+2 k≤180000 candidate gaps, so the final count fits a signed 32-bit integer.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1628_implementation.cpp](1628_implementation.cpp) | G++ 13.2 x64 | implementation | O(m + n + (m + k) log(k + 1)) | AC | 0.109 s | 6528 KB | 11288406 |
| [1628_implementation.go](1628_implementation.go) | Go 1.14 x64 | implementation | Expected O(m+n+k log(k+1)) | AC | 0.125 s | 13204 KB | 11288407 |
| [1628_implementation.java](1628_implementation.java) | Java 1.8 | implementation | Expected O(m+n+k log(k+1)) | AC | 0.109 s | 10240 KB | 11288409 |
| [1628_implementation.py](1628_implementation.py) | Python 3.12 x64 | implementation | Expected O(m+n+k log(k+1)) | AC | 0.218 s | 25760 KB | 11288408 |
| [1628_implementation.rs](1628_implementation.rs) | Rust 1.75 x64 | implementation | Expected O(m+n+k log(k+1)) | AC | 0.031 s | 9440 KB | 11304016 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1628_implementation_optimized.cpp](1628_implementation_optimized.cpp) | G++ 13.2 x64 | implementation | O(m + n + (m + k) log(k + 1)) | AC | 0.015 s | 604 KB | 11307222 |
| [1628_implementation_optimized.go](1628_implementation_optimized.go) | Go 1.14 x64 | implementation | O(m + n + (m + k) log(k + 1)) | AC | 0.046 s | 1988 KB | 11307224 |
| [1628_implementation_optimized.java](1628_implementation_optimized.java) | Java 1.8 | implementation | Typical O(m+n+(m+k) log(k+1)) | AC | 0.125 s | 1364 KB | 11307223 |
| [1628_hashing_implementation.py](1628_hashing_implementation.py) | PyPy 3.10 x64 | hashing, implementation | Expected O(k log(k+1)+m+n) time; O(k) space | AC | 0.171 s | 12384 KB | 11326710 |
| [1628_implementation_optimized.py](1628_implementation_optimized.py) \* | Python 3.12 x64 | implementation | O(m + n + (m + k) log(k + 1)) | AC | 0.234 s | 6352 KB | 11307226 |
| [1628_implementation_optimized.rs](1628_implementation_optimized.rs) | Rust 1.75 x64 | implementation | O(m + n + (m + k) log(k + 1)) | AC | 0.031 s | 664 KB | 11307225 |

\* Accepted; the rating target is not yet met. This version may be optimized further.
