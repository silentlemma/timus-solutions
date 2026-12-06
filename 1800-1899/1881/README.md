# 1881. Packing Words into Pages

[Timus 1881](https://acm.timus.ru/problem.aspx?space=1&num=1881) · difficulty 62 · simulation

Original problem by Fedor Fominykh, from the Ural Regional Team Programming Contest 2011.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

A page has h lines of w characters. Words on a line are separated by
single spaces, and a word that does not fit on the current line starts
a new one; words are never split. How many pages does a text of n
words take?

Time limit: 0.5 seconds. Memory limit: 64 MB. The first input line contains the three integers h, w, n; the following n lines contain one word each.

## Input

h, w and n (1 ≤ h, w ≤ 100, 1 ≤ n ≤ 10 000), then n words, one per line,
each at most w characters long; their total length is at most 10 000.
Words are nonempty and contain only uppercase and lowercase English
letters and the punctuation marks `.,!?`.

## Output

The number of pages.

## Checking

The manifest uses tokens. The runner compares whitespace-separated sequences literally: one page-count token, allowing outer whitespace but rejecting extra tokens and different spellings. Fixed fixtures have saved expected answers; generated cases use the declared basic C++ reference.

## Examples

### Example 1

Input:

```
2 7 5
Read
it
then
write
code!
```

Output:

```
2
```

## Solution

Process words in their given order. Append a word to the current line if the whole word, with one separating space when needed, fits. Otherwise start a new line with it. The nonempty word fits a new line because its length is at most w. The used-width sentinel −1 removes the separator before a line's first word; Rust's compact port instead tests `used == 0` explicitly. The number of pages is ceil(lines/h), with no blank trailing page.

This implements the required wrapping rule directly. It also minimizes the number of lines for the fixed word order: after each line, greedy has consumed at least as many words as any valid competing layout with that many lines. An earlier break cannot make later words start earlier. Exact equality with w fits; only a strictly larger candidate starts a line.

Let B be the input byte count, L the sum of word lengths and M the longest input line. All ports scan characters in O(B) time and perform O(n) wrapping updates. Since every word is nonempty and has at most 100 ASCII characters, O(n) describes the bounded-width word work, but O(B) includes reading and any header whitespace.

Basic C++ and Go keep only the current word and fixed library buffers: O(w + 1) live auxiliary storage, or conservatively O(M + 1) including an unusually long header token. Basic Java builds a StringBuilder for the entire text and tokenizes a copy; Python reads and splits the entire text; Rust keeps a complete input String. These three use O(B) storage, although the wrapping state itself is constant.

Our example renders Read it / then / write / code!: four lines, with two lines per page, give two pages. Read it exactly fills width 7. The words then and write cannot share a line. Each punctuation mark counts as one character, just like a letter; letter case does not change the character count.

A separate validation method is to construct literal rendered lines, group them into pages of at most h lines and count those pages. Small length sequences, random words, bounds and refill boundaries are useful cases for that independent method. It is not a separate oracle executed by the bundled runner.

## Optimized solutions

C++ counts word characters with getchar and stores no word strings: O(B) time and O(1) auxiliary state, including fixed library buffers.

Java counts word bytes directly in its 1024-byte input array. A word may span refills or end at EOF; no word String or joined text is stored. It retains the greedy width/line counters and formats the at-most-10000 answer through fixed 1024-byte output and 10-byte digit buffers. Total O(B) time, O(1) auxiliary space.

Python's generator consumes binary input line by line and splits only the current line. It needs O(B) time and O(M) space, not a fixed chunk buffer. M includes the header and word lines. Each word line has length at most w; the header length must be included separately even without padding.

Compact Rust reads the whole input into `Vec<u8>`. Its `Input.word` returns byte slices; only the first three fields are parsed numerically into `u64`. The remaining fields are words and are measured by slice length, not numeric tokens. It simulates wrapping with `used == 0` for an empty line, then formats one bounded integer into a 64-byte stack buffer and calls `stdout().lock().write_all`. This is word-wrap simulation, not a mathematical recurrence with only numeric input. O(B) time and O(B) storage remain necessary for the input Vec.

## Language notes

The current Java alternative qualifies by time. Fast C++, Python and Rust coverage comes from their retained basic sources; the distinct compact alternatives remain Accepted but starred because they do not meet the shared time target. Go also qualifies, with both time and memory considered. Measurements and receipt identifiers are listed only in the tables.

All nine sources implement the same wrapping rule and preserve word order. ASCII input makes byte length equal character length in C++, Go, Java, Python and Rust. Basic Java uses BufferedReader/StringBuilder/StringTokenizer, not Scanner. Word lengths ≤100, used width ≤100, lines/pages ≤n≤10000, so the counters and bounded output buffers are sufficient. All readable versions and distinct compact versions remain unchanged.

The [shared criteria](../../RATING_CRITERIA.md) govern all families without a separate first-place goal. Strictly below 1024 KB only time matters; otherwise both metrics matter. Rival times below 0.015 s are excluded; exact-version sparse groups use the reference override with at least one displayed tick. Any old-compiler fallback must be explicit.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|------------|
| [1881_simulation.cpp](1881_simulation.cpp) | G++ 13.2 x64 | simulation | O(B) time; O(w + 1), conservatively O(M + 1) space | AC | 0.015 s | 404 KB | 11291031 |
| [1881_simulation.go](1881_simulation.go) | Go 1.14 x64 | simulation | O(B) time; O(w + 1), conservatively O(M + 1) space | AC | 0.031 s | 1236 KB | 11291032 |
| [1881_simulation.java](1881_simulation.java) | Java 1.8 | simulation | O(B) time; O(B) space | AC | 0.109 s | 1336 KB | 11291035 |
| [1881_simulation.py](1881_simulation.py) | Python 3.12 x64 | simulation | O(B) time; O(B) space | AC | 0.078 s | 656 KB | 11291034 |
| [1881_simulation.rs](1881_simulation.rs) | Rust 1.75 x64 | simulation | O(B) time; O(B) space | AC | 0.031 s | 256 KB | 11291036 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|------------|
| [1881_simulation_optimized.cpp](1881_simulation_optimized.cpp) \* | G++ 13.2 x64 | simulation | O(B) time; O(1) space | AC | 0.031 s | 128 KB | 11303646 |
| [1881_simulation_optimized.java](1881_simulation_optimized.java) | Java 1.8 | simulation | O(B) time; O(1) space | AC | 0.093 s | 360 KB | 11335695 |
| [1881_simulation_optimized.py](1881_simulation_optimized.py) \* | Python 3.12 x64 | simulation | O(B) time; O(M) space | AC | 0.093 s | 488 KB | 11303784 |
| [1881_simulation_optimized.rs](1881_simulation_optimized.rs) \* | Rust 1.75 x64 | simulation | O(B) time; O(B) space | AC | 0.046 s | 216 KB | 11335686 |

\* Accepted; the rating target under [RATING_CRITERIA.md](../../RATING_CRITERIA.md) is not yet met. This version may be optimized further.
