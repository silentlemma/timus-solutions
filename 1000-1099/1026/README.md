# 1026. The k-th smallest element of a database

[Timus 1026](https://acm.timus.ru/problem.aspx?space=1&num=1026) · difficulty 156 · sorting, prefix_sums

Original problem by Leonid Volkov, from the Second Team Programming Contest for Schoolchildren of the Sverdlovsk Region, October 7, 2000.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

A database holds `N` integers (`N ≤ 100 000`, each from 1 to 5000, in any
order, with repeats). Answer `K` queries (`1 ≤ K ≤ 100`): for a given `i`
(`1 ≤ i ≤ N`), print the `i`-th smallest element, counting repeats.

Time limit: 1 second. Memory limit: 64 MB.

## Input

`N`, then the `N` numbers, one per line; then a line `###`; then `K` and
the `K` queries, one per line.

## Output

`K` lines: the answers to the queries in order.

## Checking

The output is compared token by token; extra whitespace does not matter.

## Examples

### Example 1

Input:

```
6
42
7
5000
7
1
300
###
5
1
2
3
6
4
```

Output:

```
1
7
7
5000
42
```

### Example 2

Input:

```
1
3000
###
1
1
```

Output:

```
3000
```

## Solution

**Sorting.** Sort the database once; the answer to a query `i` is the
element at position `i` (counting from 1). `O(N log N + K)`.

**Counting.** The values are small, so count how many times each value
`v ≤ 5000` occurs and take prefix sums: `atMost[v]` is the number of
elements not greater than `v`. The `i`-th smallest element is the smallest
`v` with `atMost[v] ≥ i`, found by binary search over the non-decreasing
array. `O(N + V + K log V)` with `V = 5000`.

Sorting retains `O(N)` database values; counting retains `O(V)` counters,
with `V = 5000`, and needs no database array. Retained queries/answers add
`O(K)` storage in implementations that accumulate them. Versions reading
the complete input also require `O(I)` bytes for input preparation, with
`I` the input length. Streaming counting versions need the counters plus
fixed I/O buffers or a reused current-line buffer; line length is separate
from the counter array.

Pitfalls:

- repeated values occupy several positions: if a value occurs twice and exactly c entries are smaller,
  it occupies ranks c+1 and c+2;
- the separator line `###` must be skipped, not parsed as a number;
- read the input quickly: `10^5` lines.

The sorting bound describes comparison sorting in general. Java 8 uses Arrays.sort on a primitive int array: O(N log N + K) is typical, but the dual-pivot quicksort implementation has no guaranteed worst-case O(N log N) bound; O(N² + K) is a conservative bound for that teaching program.

The basic Rust counting solution counts the values in a fixed array of 5001
`u32` while it reads the input line by line into one reused `String`,
then answers each query by binary search over the prefix sums instead of
sorting; it keeps neither the whole input nor the database.

## Optimized solutions

The optimized C++ solution counts the values like the simple counting
solution, but keeps the counts in a global array of 5001 `int`, parses
the numbers by hand from a 4 KB buffer refilled with `fread` (the `###`
line is skipped with the other non-digits) and prints with `printf`
instead of `iostream`.

The optimized Go solution counts instead of sorting: it keeps only how
many times each value from 1 to 5000 occurs, takes prefix sums and
answers each query by binary search with `sort.SearchInts`, so the
database is neither stored nor sorted. It also parses the digits by hand
from the `bufio` reader instead of `fmt.Fscan`.

The optimized Java solution counts instead of sorting as well: the
frequencies of the values up to 5000, their prefix sums and a binary
search per query. It reads the input in 4 KB blocks and parses the
digits by hand, skipping the `###` line, instead of making a `String` of
every line.

The optimized Python solution counts instead of sorting too. It reads
the database line by line, since every value is on its own line, counts
each value in a list of 5001 frequencies, takes prefix sums and answers
each query with `bisect_left`; neither the list of all tokens nor the
sorted list of `N` numbers is kept.


### Measured gains

The buffered C++ counting program has a smaller measured memory footprint than the readable counting program. The historical sub-tick C++ time is retained in the table; both C++ times are floored to 0.015 s for rating comparison, so the recorded difference is not evidence of a stable speedup. Go and Python counting have lower recorded time and memory than sorting. Java counting has the same displayed time and lower memory. Rust counting is slower in its paired measurements but much lighter: sorting does not meet the applicable memory target, while streaming counting does. Both genuinely different Rust algorithms remain in the basic table.

## Language notes

All five languages include sorting and frequency-prefix counting alternatives. The C++ basic table contains both algorithms. Go, Java and Python retain readable sorting programs beside their qualifying counting implementations. Both Rust algorithms are basic alternatives; streaming counting supplies qualifying Rust coverage without being labelled faster. Python sorting reads and splits the whole input, whereas Python counting reads one value per line. The precise Accepted pairs are listed only in the tables.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1026_prefix_sums.cpp](1026_prefix_sums.cpp) | G++ 13.2 x64 | prefix_sums | O(N + V + K log V), V = 5000 | AC | 0.015 s | 440 KB | 11278309 |
| [1026_sorting.cpp](1026_sorting.cpp) | G++ 13.2 x64 | sorting | O(N log N + K) | AC | 0.015 s | 816 KB | 11278308 |
| [1026_sorting.go](1026_sorting.go) | Go 1.14 x64 | sorting | O(N log N + K) | AC | 0.046 s | 2324 KB | 11278311 |
| [1026_sorting.java](1026_sorting.java) | Java 1.8 | sorting | typical O(N log N + K); conservative worst O(N² + K) | AC | 0.109 s | 5112 KB | 11278313 |
| [1026_sorting.py](1026_sorting.py) | Python 3.12 x64 | sorting | O(N log N + K) | AC | 0.109 s | 11668 KB | 11278312 |
| [1026_sorting.rs](1026_sorting.rs) | Rust 1.75 x64 | sorting | O(N log N + K) | AC | 0.031 s | 2128 KB | 11278314 |
| [1026_prefix_sums.rs](1026_prefix_sums.rs) | Rust 1.75 x64 | prefix_sums | O(N + V + K log V), V = 5000 | AC | 0.046 s | 232 KB | 11305916 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1026_prefix_sums_optimized.cpp](1026_prefix_sums_optimized.cpp) | G++ 13.2 x64 | prefix_sums | O(N + V + K log V), V = 5000 | AC | 0.001 s | 104 KB | 11305903 |
| [1026_prefix_sums_optimized.go](1026_prefix_sums_optimized.go) | Go 1.14 x64 | prefix_sums | O(N + V + K log V), V = 5000 | AC | 0.015 s | 1072 KB | 11305908 |
| [1026_prefix_sums_optimized.java](1026_prefix_sums_optimized.java) | Java 1.8 | prefix_sums | O(N + V + K log V), V = 5000 | AC | 0.109 s | 396 KB | 11305911 |
| [1026_prefix_sums_optimized.py](1026_prefix_sums_optimized.py) | Python 3.12 x64 | prefix_sums | O(N + V + K log V), V = 5000 | AC | 0.093 s | 564 KB | 11305912 |
