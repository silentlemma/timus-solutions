# 1650. Billionaires

[Timus 1650](https://acm.timus.ru/problem.aspx?space=1&num=1650) · difficulty 174 · segment_tree

Original problem by Pavel Atnashev, from the NEERC 2008 Eastern Subregional Quarterfinal.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

n billionaires with known fortunes start in given cities. Over m days
they travel: a trip on day d leaves in the evening and arrives the next
morning, so it counts from day d + 1. For each city, count the days on
which its billionaires together were strictly the richest of all
cities, and list the cities with at least one such day, sorted by name.

Time limit: 3 seconds. Memory limit: 64 MB.

## Input

n (1 ≤ n ≤ 10000), then n lines "name city fortune" (fortunes from 1 to
10¹¹). Then m and k (1 ≤ m ≤ 50000, 0 ≤ k ≤ 50000) and k lines "day name
destination" (1 ≤ day ≤ m − 1) in nondecreasing day order; several people may move on the same day, but
each person travels at most once a day. Names and cities are up to 20 Latin
letters, case-sensitive.

## Output

"city days" for every city that led on at least one day, in plain
character order (ABC…Zabc…z).

## Examples

### Example 1

Input:

```
3
Ada Alpha 10
Ben Beta 10
Cyd Gamma 5
5 3
1 Cyd Alpha
2 Ada Beta
4 Ben Gamma
```

Output:

```
Alpha 1
Beta 2
```

## Solution

Give every city that ever appears an index and keep a segment tree over
the city totals. Each node stores the largest total below it, how many
leaves reach it, and one of those leaves, so the root tells at once
whether one city is strictly ahead and which. A trip is two point
updates: the fortune leaves one city and joins another.

Between two travel days the leader does not change, so the days are
counted in blocks: before applying the trips of day d, the current
leader (if it is unique) gets the days from the last counted day to d;
after the last trip it gets the days up to m. Totals reach 10¹⁵, so
they are 64-bit. `O((n+k)log(C+1))` for C cities.

Pitfalls:

- a tie at the top means nobody leads that day (test 03), so the input
  may produce no output at all;
- trips on day d still leave day d to the old city;
- the order is by character codes, so uppercase names come before all
  lowercase ones (test 05).

Let C be the number of distinct cities actually appearing, C0 the initial number, and I the raw input bytes. The teaching files collect all trips and then size their tree to C. Their expected time, including name sorting, is O(I+(n+k)log(C+1)), and storage is O(n+k+C) records plus retained input/name/output bytes. Positive total wealth ensures that unused zero-valued leaves cannot win. Fortune sums are at most 10^15, city IDs are below 60000, and every day count is at most 50000.

The streaming trees instead reserve S leaves, where S is the smallest power of two at least C0+k. Thus S≤65536, but it may be large even if repeated moves keep actual C small. Bottom-up initialization costs O(S); each move needs at most two O(log(S+1)) updates, even with early stopping. Including final sorting, expected time is O(I+n+S+k·log(S+1)+C·log(C+1)), storage O(n+C+S) records plus names/output. Using log C alone for these reserved trees hides both their build cost and their true height. Map bounds are expected, not deterministic worst-case hash bounds.

## Checking

The repository uses `judging: tokens`: city/day pairs must match exactly in case, numeric spelling and sorted order. Whitespace layout is ignored, so line breaks are not enforced locally. Omit cities with zero leading days; when no city ever leads, the expected output has zero tokens. Extra/missing pairs, wrong case, leading-zero counts and reordered cities fail. Same-day moves take effect together the next morning: intermediate update states receive no days. A move to the current city leaves its total unchanged. An independent oracle simulates each day and sums fortunes directly, without a tree, heap or event-block formula. The original published sample is retained as test 09. Generator sets are sorted before seeded shuffle/selection; identical arguments were reproduced across different PYTHONHASHSEED processes.

## Optimized solutions

The C++/Go/Java/Python streaming segment trees store a maximum and a unique-city ID, or -1 for a tie, instead of the teaching multiplicity array. Bottom-up construction and an unchanged (maximum,winner) pair permit early stopping without affecting ancestors. Moves are streamed, but tree allocation is S as defined above, not actual C. The Go tree uses Scanner words; Java reads tokens from BufferedReader lines; streaming Python expects one record per line. C++ uses fixed 21-byte name keys with full strcmp equality and ordering, so hash collisions cannot merge names. Its #11326653 pair is 0.187 s / 8912 KB versus teaching #11304018 at 0.125 s / 20700 KB: less memory but slower displayed time. The earlier optimized 0.187 s / 10156 KB is historical.

`1650_segment_tree_parsing_optimized.go` changes only where and days arrays to int32. Person.city, map city IDs, day/today, counters, size and tree indices remain Go int; wealth and best remain int64. The 65536-leaf maximum ID and 50000-day count fit int32. Specialized output handles the string and int cases actually passed. #11328883 is 0.093 s / 15588 KB, versus predecessor #11307269 at 0.093 s / 18224 KB: equal displayed time and about 14.46% less memory, without a required 30% gain.

`1650_greedy.py` uses a lazy maximum heap and a frequency map of current city totals. Packing (-wealth,city) into one integer is valid because city<60000 fits 16 low bits, even for negative keys. Stale maxima are discarded; valid duplicates after return trips do not create a tie because frequency counts cities. Rebuild when heap length exceeds 3C+1024, bounding retained entries and amortizing cleanup. Expected/amortized time is O(I+(n+k)log(C+1)+C log(C+1)); storage O(n+C+1024) records plus names/output. It reads records by line and writes the complete byte answer with a partial-write loop before _exit(0). Selected Accepted #11327774 is 0.39 s / 14828 KB; current source comparison is verified after line-ending normalization, not a newly claimed byte-exact receipt. Teaching Python is 1.062 s / 27776 KB; the retained streaming-tree #11307267 is 1.046 s / 16232 KB, a separate pair.

### Measured gains

The following reductions describe only their named historical base/version pairs, not an admission rule. Negative reduction means a measured increase. The newer Go refinement versus its immediate predecessor reduces memory by about 14.46% at equal displayed time; it is admitted by current ranking criteria, not a required 30% gain. Do not combine measurements from separate runs.
- `1650_segment_tree_optimized.cpp`: time reduction -49.60%; memory reduction +56.95%; base: `1650_segment_tree.cpp`.

- `1650_segment_tree_optimized.go`: time reduction +45.61%; memory
  reduction +1.04%; base: `1650_segment_tree.go`.

- `1650_segment_tree_optimized.java`: time reduction -15.27%; memory
  reduction +46.58%; base: `1650_segment_tree.java`.

- `1650_segment_tree_optimized.py`: time reduction +1.51%; memory
  reduction +41.56%; base: `1650_segment_tree.py`.

## Language notes

Offline teaching C++/Go keep move arrays and maps, Java additionally retains its input StringBuilder/StringTokenizer and boxed maps, Rust keeps raw String plus borrowed names/move records, and Python retains all split bytes and reference-list slices. Streaming versions replace separate home/wealth maps with person records, but names, maps, S-sized arrays and final output remain. Heap Python keeps packed arbitrary-precision integer keys, not a fixed-width 64-bit key. The wealth bound fits 64 bits; the packed key can require about 66 magnitude bits. At most 20 ASCII letters per name makes byte/strcmp/Java/String ordering agree.

All families follow the shared [rating criteria](../../RATING_CRITERIA.md), including the strict under-1024-KB time exception and sparse exact-compiler/tick rules. Every current version here exceeds 1024 KB, so both metrics matter. C++ optimized passes the top-15% rule; Java optimized and heap Python pass top ten; Rust base and the newer Go pass their sparse-reference checks. Preserve all teaching sources for clarity/correctness without a speed requirement. The stars on old Go #11307269 and streaming Python #11307267 remain: Go memory 18224 KB exceeds its sparse limit 18220.60 KB, while Python time rank 45/49 misses both targets. They do not refer to first place. New Go #11328883 at 15588 KB and heap Python #11327774 qualify and have no stars. No 30% relative-gain admission rule applies. All eleven source files and paired Accepted/compiler/time/memory values are preserved.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1650_segment_tree.cpp](1650_segment_tree.cpp) | G++ 13.2 x64 | segment_tree | Expected O(I+(n+k)log(C+1)); O(n+k+C) records plus retained input/names/output | AC | 0.125 s | 20700 KB | 11304018 |
| [1650_segment_tree.go](1650_segment_tree.go) | Go 1.14 x64 | segment_tree | Expected O(I+(n+k)log(C+1)); O(n+k+C) records plus retained input/names/output | AC | 0.171 s | 18416 KB | 11288517 |
| [1650_segment_tree.java](1650_segment_tree.java) | Java 1.8 | segment_tree | Expected O(I+(n+k)log(C+1)); O(n+k+C) records plus retained input/names/output | AC | 0.203 s | 27324 KB | 11288519 |
| [1650_segment_tree.py](1650_segment_tree.py) | Python 3.12 x64 | segment_tree | Expected O(I+(n+k)log(C+1)); O(n+k+C) records plus retained input/names/output | AC | 1.062 s | 27776 KB | 11288518 |
| [1650_segment_tree.rs](1650_segment_tree.rs) | Rust 1.75 x64 | segment_tree | Expected O(I+(n+k)log(C+1)); O(n+k+C) records plus retained input/names/output | AC | 0.046 s | 13036 KB | 11304019 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1650_segment_tree_optimized.cpp](1650_segment_tree_optimized.cpp) | G++ 13.2 x64 | segment_tree | Expected O(I+n+S+k log(S+1)+C log(C+1)); O(n+C+S) records plus names/output | AC | 0.187 s | 8912 KB | 11326653 |
| [1650_segment_tree_optimized.go](1650_segment_tree_optimized.go) \* | Go 1.14 x64 | segment_tree | Expected O(I+n+S+k log(S+1)+C log(C+1)); O(n+C+S) records plus names/output | AC | 0.093 s | 18224 KB | 11307269 |
| [1650_segment_tree_optimized.java](1650_segment_tree_optimized.java) | Java 1.8 | segment_tree | Expected O(I+n+S+k log(S+1)+C log(C+1)); O(n+C+S) records plus names/output | AC | 0.234 s | 14596 KB | 11307271 |
| [1650_segment_tree_optimized.py](1650_segment_tree_optimized.py) \* | Python 3.12 x64 | segment_tree | Expected O(I+n+S+k log(S+1)+C log(C+1)); O(n+C+S) records plus names/output | AC | 1.046 s | 16232 KB | 11307267 |
| [1650_greedy.py](1650_greedy.py) | Python 3.12 x64 | greedy | Expected/amortized O(I+(n+k)log(C+1)+C log(C+1)); O(n+C+1024) records plus names/output | AC | 0.39 s | 14828 KB | 11327774 |
| [1650_segment_tree_parsing_optimized.go](1650_segment_tree_parsing_optimized.go) | Go 1.14 x64 | segment_tree, parsing | Expected O(I+n+S+k log(S+1)+C log(C+1)); O(n+C+S) records plus names/output | AC | 0.093 s | 15588 KB | 11328883 |

\* Accepted; the rating target under [RATING_CRITERIA.md](../../RATING_CRITERIA.md) is not yet met. This version may be optimized further.
