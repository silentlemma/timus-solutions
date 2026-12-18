# 1628. Count maximal white row and column segments

[Timus 1628](https://acm.timus.ru/problem.aspx?space=1&num=1628) · difficulty 164 · implementation

Original problem by Alexander Ipatov, from the Thirteenth Ural State University Open Team Programming Championship.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

An m-by-n grid contains k distinct black cells; all other cells are white. Count all inclusion-maximal all-white segments of shape 1-by-l or l-by-1, for positive integer l. Maximality is among segments of either orientation: an isolated singleton is counted once, while a singleton that extends vertically or horizontally is not maximal. Different maximal segments may intersect.

Time limit: 1 second. Memory limit: 64 MB.

## Input

The first line contains integers m,n,k, with 1≤m,n≤30000 and 0≤k≤60000. Each of the next k lines gives integer coordinates (x,y) of one black cell, where 1≤x≤m and 1≤y≤n. No cell is listed twice. x is the row, y the column.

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

Black cells split each row and column into maximal white runs. Every run of length at least two is already a maximal allowed segment: a vertical segment cannot contain two different columns, or vice versa. A one-cell run counts only if it cannot extend in the other orientation either. Count row runs of length at least two, plus row singletons whose vertical neighbours are black or outside the grid; then add only column runs of length at least two. This counts every maximal segment exactly once, including isolated cells and one-dimensional grids.

The readable grouped method stores black coordinates by row and column, sorts each group, and scans gaps between black coordinates and boundary sentinels. C++ tests occupied neighbours in an ordered set; the other readable versions use hash sets. Comparison sorts with a worst-case guarantee sort all groups in O(k log(k+1)); this is only a typical bound for Java 8 primitive sorts; ordered membership adds at most O((m+k) log(k+1)), while hashing assumes expected/amortized lookup cost. Containers and black coordinates require O(m+n+k), never O(mn).

The alternative ordered method packs row-major keys x(n+2)+y and column-major keys y(m+2)+x, sorts two flat arrays and scans each dimension. Binary search in the row array tests singleton neighbours without a hash table. These keys preserve order and remain below 901 million even for computed boundary neighbours, fitting signed 32-bit integers. It uses O(k+1) total working storage with bounded refill buffers; deterministic sorting implementations give O(m+n+(m+k) log(k+1)) work, with Java's primitive-sort qualification below. Hashing the packed row keys instead gives expected O(m+n+k log(k+1)) work and O(k+1) storage.

There are at most m+k horizontal gaps and n+k vertical gaps, so the count is at most m+n+2k≤180000 and fits signed 32-bit integers. With k=0 and both dimensions above one, the answer is m+n; a nonempty one-dimensional all-white grid contributes one segment. No pregenerated answer data are used.

## Optimized solutions

C++, Go and Rust retain the flat ordered scans, bounded four-KiB readers and binary membership. C++/Go improve both recorded metrics against their grouped bases; Rust has equal displayed time and lower memory. Java's flat ordered method and CPython's bisect method have lower recorded memory but slower time than their respective grouped bases. They remain explicitly named basic alternatives because ordered membership is a useful deterministic contrast to hashing, not optimized claims.

The sole optimized Python row uses PyPy and a set of packed row keys, while retaining both sorted scans. It is faster than both recorded CPython variants; its memory is below the grouped CPython base but above the ordered CPython alternative. The interpreter changes too, so this is not an isolated measurement of hash versus binary search. All actual source bodies and receipt pairs are preserved, including three byte-preserving role renames. Exact filenames and paired measurements appear only in tables.

## Language notes

All five families have source-matched qualifying coverage under the shared [rating criteria](../../RATING_CRITERIA.md). Readable Java already covers its family without a separate optimized copy. Only strictly below 1024 KB is memory excluded; otherwise both metrics apply. Each useful algorithm retains its own honest table role.

Let I be physical input bytes. Reading physical input adds O(I) time to the bounds above. Grouped Python/Rust also retain full input, adding O(I) to their O(m+n+k) storage; Python defaultdict scans create empty lists even for unblocked rows/columns. Java retains row/column counts, coordinate arrays, boxed keys and per-line array objects. Flat programs store only O(k) keys plus fixed buffers and loop state. The hashed PyPy source is additionally tested under PyPy 3.10, not inferred from a CPython run.

Java 8 [Arrays.sort documentation](https://docs.oracle.com/javase/8/docs/api/java/util/Arrays.html) describes primitive dual-pivot quicksort and performance on many datasets rather than an unconditional worst-case guarantee. Its table bounds are typical; a conservative bound for both grouped and ordered Java replaces sorting by O(k²), giving O(I+m+n+k²+(m+k)log(k+1)). Expected hash bounds assume ordinary collision behaviour.

`tests/test_maximal.py` independently enumerates every white segment and removes proper subsets, then checks the actual readable Python for every black-cell mask on dimensions 1..3 by 1..3. Small stored expected answers are checked by the same definition; large all-white/all-black cases use direct formulas. Full suites run every program against all stored/generated cases under the matching toolchain.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1628_implementation.cpp](1628_implementation.cpp) | G++ 13.2 x64 | implementation | O(I+m+n+(m+k) log(k+1)) time; O(m+n+k) space | AC | 0.109 s | 6528 KB | 11288406 |
| [1628_implementation.go](1628_implementation.go) | Go 1.14 x64 | implementation | Expected O(I+m+n+k log(k+1)) time; O(m+n+k) space | AC | 0.125 s | 13204 KB | 11288407 |
| [1628_implementation.java](1628_implementation.java) | Java 1.8 | implementation | Typical/expected O(I+m+n+k log(k+1)) time; O(m+n+k) space | AC | 0.109 s | 10240 KB | 11288409 |
| [1628_implementation.py](1628_implementation.py) | Python 3.12 x64 | implementation | Expected O(I+m+n+k log(k+1)) time; O(I+m+n+k) space | AC | 0.218 s | 25760 KB | 11288408 |
| [1628_implementation.rs](1628_implementation.rs) | Rust 1.75 x64 | implementation | Expected O(I+m+n+k log(k+1)) time; O(I+m+n+k) space | AC | 0.031 s | 9440 KB | 11304016 |
| [1628_sorting_implementation.java](1628_sorting_implementation.java) | Java 1.8 | implementation, sorting | Typical O(I+m+n+(m+k) log(k+1)) time; O(k+1) space | AC | 0.125 s | 1364 KB | 11307223 |
| [1628_sorting_implementation.py](1628_sorting_implementation.py) | Python 3.12 x64 | implementation, sorting | O(I+m+n+(m+k) log(k+1)) time; O(k+1) space | AC | 0.234 s | 6352 KB | 11307226 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1628_implementation_optimized.cpp](1628_implementation_optimized.cpp) | G++ 13.2 x64 | implementation | O(I+m+n+(m+k) log(k+1)) time; O(k+1) space | AC | 0.015 s | 604 KB | 11307222 |
| [1628_implementation_optimized.go](1628_implementation_optimized.go) | Go 1.14 x64 | implementation | O(I+m+n+(m+k) log(k+1)) time; O(k+1) space | AC | 0.046 s | 1988 KB | 11307224 |
| [1628_hashing_implementation_optimized.py](1628_hashing_implementation_optimized.py) | PyPy 3.10 x64 | hashing, implementation | Expected O(I+m+n+k log(k+1)) time; O(k+1) space | AC | 0.171 s | 12384 KB | 11326710 |
| [1628_implementation_optimized.rs](1628_implementation_optimized.rs) | Rust 1.75 x64 | implementation | O(I+m+n+(m+k) log(k+1)) time; O(k+1) space | AC | 0.031 s | 664 KB | 11307225 |

