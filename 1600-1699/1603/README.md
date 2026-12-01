# 1603. Erudite

[Timus 1603](https://acm.timus.ru/problem.aspx?space=1&num=1603) · difficulty 255 · implementation

Original problem by Vladimir Yakovlev, from the Ninth Ural State University Open Personal Contest, March 1, 2008.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

A 4 × 4 grid holds lowercase letters. A word can be written in it along a
path of horizontally or vertically neighbouring cells that may turn at
right angles anywhere but never uses a cell twice. For each of up to 100
words of 1 to 16 letters, say whether it can be found.

Time limit: 1 second. Memory limit: 64 MB.

## Input

The first four lines contain four lowercase Latin letters `a`–`z` each. Then comes the dictionary size n≤100 and n lines of lowercase Latin words, each of length 1..16. A word may occur more than once; retain every occurrence in output.

## Output

`word: YES` or `word: NO` for each word.

## Checking

Repository `exact` mode compares the whole output after stripping trailing whitespace only. Leading/internal spaces, line breaks, word spelling and uppercase `YES`/`NO` remain significant. Output one `word: YES` or `word: NO` line for every input occurrence, in the original order, including duplicate words.

## Examples

### Example 1

Input:

```
abcd
efgh
ijkl
mnop
5
abcg
af
abca
abcdhgfeijklponm
abcg
```

Output:

```
abcg: YES
af: NO
abca: NO
abcdhgfeijklponm: YES
abcg: YES
```

The path `abcg` turns downward at c; `af` is diagonal, `abca` would reuse a, and the 16-letter word follows a snake through every cell. The duplicate is reported again. The former published example remains as test 08.

## Solution

Search depth-first from every cell holding the first letter, stepping to
an unused neighbouring cell with the next letter. The cells used so far
form a 16-bit mask. Repeated letters can make the search revisit the
same situation many times: the same set of used cells ending in the
same cell, with the same rest of the word ahead. So a failed pair
(mask, cell) is remembered and never searched again; at most 16·2¹⁶
such pairs exist, and in practice far fewer are reachable. A quick check
first rejects a word that needs more of some letter than the grid has.

The results were compared with an independent implementation on
generated grids, including grids of one repeated letter with long words.

Pitfalls:

- letter counts can reject a word before any search: fifteen `a` cells
  cannot supply sixteen `a` letters, and the single `b` cell cannot be
  used for both ends of a word (test 04);
- repeated letters can lead to repeated search states, so remember failed
  (mask, cell) pairs; test 07 has fourteen `a` cells and distinct `b` and
  `c` cells, and its longest word passes the letter-count check;
- such a NO can come from parity alone: the grid is coloured like a
  chessboard, a path of 16 cells always ends on the other colour, so a
  word starting and ending in cells of one colour cannot use all 16
  cells (test 07);
- a cell must not be used twice, and steps are only horizontal or
  vertical (test 03).

Let C=16, L≤16, n≤100, D be the number of distinct query strings, I the input/output text size, and S=C·2^C. The teaching versions search every occurrence independently: O(I+nS) expected time with expected O(1) hash-set operations, and O(S) memo entries plus recursion depth at most L. This is an exponential subset bound, not polynomial in C. Java/Python and teaching Rust also buffer O(nL) output, while Python/Rust retain O(I) whole input. Board/letter/adjacency storage is fixed here. These are live-search storage bounds, not a guarantee about delayed garbage collection.

The teaching Python recursive closure refers to itself, so its discarded failed-state set can survive in an unreachable cycle until cyclic garbage collection runs. If collection is delayed, retained memo storage can grow to O(nS) even though the current search needs O(S). The optimized Python file instead shares one large table between searches; old recursive closures do not capture separate large tables. The teaching file is preserved.

## Optimized solutions

The optimized searches may reverse a word to start at the rarer endpoint letter: the grid is undirected, so reversing a valid path preserves existence. Checkerboard letter capacities reject impossible parity demands. Backward suffix domains allow reuse while testing adjacency, so they are only a necessary pruning condition; the final DFS still forbids reuse. Failed states are reset for each uncached word. C++/Go/Java/Rust pack the known-present endpoint out of the visited mask: 16·2^15 bits = 65536 bytes. Python uses 65536 unsigned 16-bit endpoint masks = 131072 bytes, shared between searches; its reset temporarily allocates another such array. Recursion remains at most L.

Duplicate lookup is not free. C++, Java and Rust linearly scan earlier query strings, costing O(n²L) in the worst case and retaining at most n strings/results (C++ reserves 100 slots). Go/Python use result hash maps, normally O(nL) expected hashing/equality work, with a conservative O(n²L) collision bound. Each distinct word is searched once; dense-table allocation/reset and DFS cost O((D+1)S). Thus O(I+(D+1)S+n²L) bounds the complete optimized batch, including duplicate lookup and output. Extra storage is O(S+nL+I), with the concrete packed-table sizes above; S is reused, not multiplied by D. Test 09 repeats both successful and failed words, while test 10 has 100 distinct length-16 words with a common 14-letter prefix.

- `1603_implementation_optimized.cpp`: 0.015 s / 176 KB; base `1603_implementation.cpp`: 0.031 s / 452 KB; relative change: time -51.6%, memory -61.1%.
- `1603_implementation_optimized.go`: 0.031 s / 988 KB; base `1603_implementation.go`: 0.031 s / 5708 KB; relative change: time -0.0%, memory -82.7%.
- `1603_implementation_optimized.java`: 0.093 s / 620 KB; base `1603_implementation.java`: 0.109 s / 5228 KB; relative change: time -14.7%, memory -88.1%.
- `1603_implementation_optimized.py`: 0.093 s / 1128 KB; base `1603_implementation.py`: 0.359 s / 21264 KB; relative change: time -74.1%, memory -94.7%.
- `1603_implementation_optimized.rs`: 0.031 s / 292 KB; base `1603_implementation.rs`: 0.062 s / 420 KB; relative change: time -50.0%, memory -30.5%.

## Language notes

All five optimized exact Accepted sources meet the current shared [rating criteria](../../RATING_CRITERIA.md); C++ teaching also qualifies. The other teaching sources remain for correctness and explanation, without a requirement to reach fast rankings. In particular Go is covered by `1603_implementation_optimized.go` (#11309252, 0.031 s / 988 KB), not its teaching source (#11288126, 0.031 s / 5708 KB): their measured time is equal, but only the optimized candidate is below 1024 KB and therefore assessed by time alone. The Python optimized row at 1128 KB still requires both applicable metrics. No family has a separate first-place requirement and an empty sample does not prove numerical admission.

Historical snapshot, 1–2 November 2026: the former time/memory place pairs were C++ 1/1 (59/59 other-author entries), Go 1/1 (0/0), Java 1/2 (2/2), Python 1/1 (3/3), Rust 1/1 (1/1). These are archived observations under the former profile, not current ranks or admission rules; the empty historical Go cohort is not evidence for its current covering source. All original source/compiler/Accepted measurement pairs in the tables remain unchanged.

## Solutions

The simple table includes the preferred teaching sources and preserved Accepted alternatives. The language notes identify the preferred base for each family.

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1603_implementation.cpp](1603_implementation.cpp) | G++ 13.2 x64 | implementation | O(I + nS), expected | AC | 0.031 s | 452 KB | 11288124 |
| [1603_implementation.go](1603_implementation.go) | Go 1.14 x64 | implementation | O(I + nS), expected | AC | 0.031 s | 5708 KB | 11288126 |
| [1603_implementation.java](1603_implementation.java) | Java 1.8 | implementation | O(I + nS), expected | AC | 0.109 s | 5228 KB | 11288130 |
| [1603_implementation.py](1603_implementation.py) | Python 3.12 x64 | implementation | O(I + nS), expected | AC | 0.359 s | 21264 KB | 11288128 |
| [1603_implementation.rs](1603_implementation.rs) | Rust 1.75 x64 | implementation | O(I + nS), expected | AC | 0.062 s | 420 KB | 11288131 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1603_implementation_optimized.cpp](1603_implementation_optimized.cpp) | G++ 13.2 x64 | implementation | O(I + (D+1)S + n²L) | AC | 0.015 s | 176 KB | 11309250 |
| [1603_implementation_optimized.go](1603_implementation_optimized.go) | Go 1.14 x64 | implementation | O(I + (D+1)S + n²L) | AC | 0.031 s | 988 KB | 11309252 |
| [1603_implementation_optimized.java](1603_implementation_optimized.java) | Java 1.8 | implementation | O(I + (D+1)S + n²L) | AC | 0.093 s | 620 KB | 11309251 |
| [1603_implementation_optimized.py](1603_implementation_optimized.py) | Python 3.12 x64 | implementation | O(I + (D+1)S + n²L) | AC | 0.093 s | 1128 KB | 11309249 |
| [1603_implementation_optimized.rs](1603_implementation_optimized.rs) | Rust 1.75 x64 | implementation | O(I + (D+1)S + n²L) | AC | 0.031 s | 292 KB | 11309253 |
