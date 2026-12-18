# 1542. Autocompletion

[Timus 1542](https://acm.timus.ru/problem.aspx?space=1&num=1542) · difficulty 624 · sorting

Original problem by Den Raskovalov, from the Eleventh Ural Collegiate Team Programming Championship, Ekaterinburg, April 21, 2007.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

A dictionary holds N distinct words (N ≤ 10⁵, at most 15 lowercase
letters each) with their frequencies (up to 10⁶). For each of M ≤ 15000
typed prefixes, list at most ten words that start with it, the most
frequent first and equal frequencies alphabetically.

Time limit: 2 seconds. Memory limit: 64 MB.

## Input

The first line contains 1 ≤ N ≤ 100000. Each of the next N lines gives a distinct nonempty lowercase Latin word of length at most 15 and an integer frequency from 1 to 1000000. Next comes 1 ≤ M ≤ 15000, followed by M nonempty lowercase Latin prefixes of length at most 15, one per line. Queries may repeat.

## Output

For each prefix, its suggestions, one per line; the lists of
consecutive prefixes are separated by an empty line.

## Checking

Repository tests compare the complete text after stripping trailing whitespace only. Keep suggestion order and one empty separator line between consecutive query blocks, including an empty block before a later nonempty block. Trailing whitespace at the end alone is ignored; leading or internal blank lines and additional words are significant.

## Examples

### Example 1

Input:

```
8
maple 12
mango 12
marble 4
mask 7
meadow 3
melon 7
mint 2
zinnia 12
6
m
ma
mel
zz
ma
z
```

Output:

```
mango
maple
mask
melon
marble
meadow
mint

mango
maple
mask
marble

melon


mango
maple
mask
marble

zinnia
```

## Solution

Sort the words once by decreasing frequency and then alphabetically.
Put every distinct query into a hash table with an empty list. Then go
through the sorted words; for each of a word's at most 15 prefixes that
is a query, append the word to that query's list unless it already has
ten. As the words come in the required order, each list ends up exactly
as the answer. Total time is `O(I + N log N + 15N + M + Z)`; repeated queries
reuse the same list.

Pitfalls:

- a prefix with no words still takes its place in the output: an empty
  block, also at the very start or end (test 02);
- equal frequencies go alphabetically, so a comes before ab (test 03);
- a query may equal a whole word, or be longer than every word
  (test 05).

The hash-table bound is expected, not a deterministic worst-case guarantee. Let U ≤ M be the number of distinct queries, I the input bytes and Z the emitted bytes; word/prefix length is bounded by 15. Expected total time is O(I + N log N + 15N + M + Z), including output. Dictionary, queries and at most ten references or short words per distinct query use O(15N + 15M + 150U) storage. Add O(I) where the whole input is retained and O(Z) where the whole output is buffered. Streaming output avoids that O(Z) buffer; repeated queries still emit repeated blocks.

## Optimized solutions

Python packs the inverted frequency into three big-endian bytes ahead of each word. Sorting these byte strings gives the required ranking without tuples, and the scan checks only prefix lengths that occur in queries. Submission 11317220 took 0.562 s and used 17632 KB, versus 0.656 s and 33184 KB for the base.

Rust packs frequency and letters into a 128-bit sorting key, scans only queried prefix lengths, and stores completed suggestions as bytes. Submission 11317222 took 0.062 s and used 9652 KB, versus 0.109 s and 15020 KB for the base.

**Timus submissions for the simple versions**

G++ 13.2 x64 №11321809 · Go 1.14 x64 №11321811 · Java 1.8 №11321814 · Python 3.12 x64 №11322065 · Rust 1.75 x64 №11322067.

C++ stores words in fixed-size records, looks up only queried prefix lengths by string view, and streams the suggestions. G++ 13.2 x64, submission 11322388. Time 0.171 → 0.093 s, memory 11168 → 4104 KB.

Go stores words in fixed-size records, looks up only queried prefix lengths by string view, and streams the suggestions. Go 1.14 x64, submission 11322389. Time 0.187 → 0.109 s, memory 11308 → 10108 KB.

### Accepted source update

The entries below use the shared [rating criteria](../../RATING_CRITERIA.md) and exact-source Accepted evidence. Earlier performance discussions describe historical runs and snapshots, not a separate current admission rule. Meaningful simple versions and earlier distinct implementations remain available.

`1542_sorting_optimized.java` preserves the ranking algorithm and boxed-index sort. The simple source uses StreamTokenizer over BufferedReader, not Scanner. The distinct source uses a 4096-byte input buffer and BufferedWriter for word lines and block separators, instead of accumulating the entire output in StringBuilder. There is no numeric output to format. Its recorded 0.531 s / 23760 KB trades lower memory for higher time than the simple source’s 0.484 s / 36648 KB; both measurement pairs remain unchanged.

Accepted #11328642 (Java 1.8): **0.531 s / 23760 KB**. Archived comparison: `1542_sorting.java` (Java 1.8) — 0.484 s / 36648 KB (#11321814).

## Language notes

Use the shared [rating criteria](../../RATING_CRITERIA.md): top ten or top 15% for all five families; below 1024 KB compare time only. With 1–10 eligible rivals on the exact compiler, replace ranks by the robust first/second/third reference and the 15% allowance, with at least one displayed timer tick for time. Rival runs below 0.015 s are excluded before cohort selection; a candidate time below 0.015 s is instead floored to 0.015 s. Ties share a rank. A 30% improvement or a separate first-place language target is not a current admission route.

All versions sort once by frequency and alphabetic ties, then build top-ten lists only for queried prefixes. The distinct Python and Rust use packed sort keys; C++ and Go use fixed-size word records and only requested prefix lengths. Java keeps the same index-sort/hash-map algorithm, with the I/O change described above. Each family has qualifying exact-source coverage; separate teaching versions remain even when their own metrics miss the fast target. The ranking rule does not promise deterministic hash-table performance.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|---|
| [1542_sorting.cpp](1542_sorting.cpp) | G++ 13.2 x64 | sorting | O(I + N log N + 15N + M + Z) | AC | 0.171 s | 11168 KB | 11321809 |
| [1542_sorting.go](1542_sorting.go) | Go 1.14 x64 | sorting | O(I + N log N + 15N + M + Z) | AC | 0.187 s | 11308 KB | 11321811 |
| [1542_sorting.java](1542_sorting.java) | Java 1.8 | sorting | O(I + N log N + 15N + M + Z) | AC | 0.484 s | 36648 KB | 11321814 |
| [1542_sorting.py](1542_sorting.py) | Python 3.12 x64 | sorting | O(I + N log N + 15N + M + Z) | AC | 0.656 s | 33184 KB | 11322065 |
| [1542_sorting.rs](1542_sorting.rs) | Rust 1.75 x64 | sorting | O(I + N log N + 15N + M + Z) | AC | 0.109 s | 15020 KB | 11322067 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|---|
| [1542_sorting_optimized.py](1542_sorting_optimized.py) | Python 3.12 x64 | sorting | O(I + N log N + 15N + M + Z) | AC | 0.562 s | 17632 KB | 11317220 |
| [1542_sorting_optimized.rs](1542_sorting_optimized.rs) | Rust 1.75 x64 | sorting | O(I + N log N + 15N + M + Z) | AC | 0.062 s | 9652 KB | 11317222 |
| [1542_sorting_optimized.cpp](1542_sorting_optimized.cpp) | G++ 13.2 x64 | sorting | O(I + N log N + 15N + M + Z) | AC | 0.093 s | 4104 KB | 11322388 |
| [1542_sorting_optimized.go](1542_sorting_optimized.go) | Go 1.14 x64 | sorting | O(I + N log N + 15N + M + Z) | AC | 0.109 s | 10108 KB | 11322389 |
| [1542_sorting_optimized.java](1542_sorting_optimized.java) | Java 1.8 | sorting | O(I + N log N + 15N + M + Z) | AC | 0.531 s | 23760 KB | 11328642 |
