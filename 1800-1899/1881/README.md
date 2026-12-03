# 1881. Packing Words into Pages

[Timus 1881](https://acm.timus.ru/problem.aspx?space=1&num=1881) · difficulty 62 · simulation

Original problem by Fedor Fominykh, from the Ural Regional Team Programming Contest 2011.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

**Current comment-revision Accepted.** `1881_simulation_optimized.java` — #11335695, 0.093 s / 360 KB; `1881_simulation_optimized.rs` — #11335686, 0.046 s / 216 KB. Executable algorithms are unchanged. Each time/memory pair belongs to that exact source-matched submission; earlier comparisons below are historical.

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

The manifest uses tokens. The runner compares whitespace-separated token sequences literally: one page-count token; surrounding whitespace is allowed, extra tokens or a different spelling are rejected. Independent validation constructs the actual rendered lines as word strings, groups them into pages of at most h lines and counts those pages.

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

Independent checks build literal rendered lines and page lists for exhaustive small length sequences, random words, maximum word count and total length, buffer boundaries, CRLF and final EOF. The expected answer does not reuse the implementations' occupied-width recurrence.

## Optimized solutions

C++ counts word characters with getchar and stores no word strings: O(B) time and O(1) auxiliary state, including fixed library buffers. Its exact-source #11303646 is 0.031 s / 128 KB; basic #11291031 is 0.015 s / 404 KB. The compact source uses less memory but has a higher recorded time, not equal time. This is a paired observation, not a stable speed claim.

**Historical measurements before the comment-only resubmission.** Java counts word bytes directly in its 1024-byte input array. A word may span refills or end at EOF; no word String or joined text is stored. It retains the greedy width/line counters and formats the at-most-10000 answer through fixed 1024-byte output and 10-byte digit buffers. Total O(B) time, O(1) auxiliary space. Accepted #11327457 is 0.109 s / 356 KB; basic #11291035 is 0.109 s / 1336 KB. Older optimized #11303783 at 0.125 s / 408 KB is a separate historical pair, not the current source measurement.

Python's generator consumes binary input line by line and splits only the current line. It needs O(B) time and O(M) space, not a fixed chunk buffer. M includes the header and word lines. Each word line has length at most w; the header length must be included separately even without padding. #11303784 is 0.093 s / 488 KB, while basic #11291034 is 0.078 s / 656 KB: smaller recorded memory, higher recorded time.

**Historical measurements before the comment-only resubmission.** Compact Rust reads the whole input into `Vec<u8>`. Its `Input.word` returns byte slices; only the first three fields are parsed numerically into `u64`. The remaining fields are words and are measured by slice length, not numeric tokens. It simulates wrapping with `used == 0` for an empty line, then formats one bounded integer into a 64-byte stack buffer and calls `stdout().lock().write_all`. This is word-wrap simulation, not a mathematical recurrence with only numeric input. O(B) time and O(B) storage remain necessary for the input Vec. #11328605 is 0.015 s / 220 KB, compared with basic #11291036 at 0.031 s / 256 KB.

## Language notes

Current exact-source Java #11335695 (0.093 s / 360 KB) qualifies by time. Fast Rust coverage comes from the retained basic source #11291036 (0.031 s / 256 KB). The distinct compact Rust #11335686 (0.046 s / 216 KB) keeps its asterisk because its time limit is 0.031 s. Both Rust measurements are below 1024 KB, so this classification uses time only.

All nine sources implement the same wrapping rule and preserve word order. ASCII input makes byte length equal character length in C++, Go, Java, Python and Rust. Basic Java uses BufferedReader/StringBuilder/StringTokenizer, not Scanner. Word lengths ≤100, used width ≤100, lines/pages ≤n≤10000, so the counters and bounded output buffers are sufficient. All readable versions and distinct compact versions remain unchanged.

The [shared criteria](../../RATING_CRITERIA.md) govern all families without a separate first-place goal. Strictly below 1024 KB only time matters; otherwise both metrics matter. Rival times below 0.015 s are excluded; exact-version sparse groups use the reference override with at least one displayed tick. Any old-compiler fallback must be explicit.

**Historical measurements before the comment-only resubmission.** Saved C++ has 170 current rivals after exclusions: basic time 1/171 qualifies; compact time 143/171 fails and keeps its marker despite memory rank 1/171. Go has one exact-version rival #9065627 at 0.046 s / 1724 KB, allowing 0.062 s / 1982.60 KB: basic 0.031 s / 1236 KB meets both. Java has 201 rivals, time 21/202. Compact 356 KB therefore qualifies within ceil(15% of 202)=31; basic 1336 KB requires memory too, and its rank 43 fails, so it remains teaching material. The Java row correctly has no asterisk.

**Historical measurements before the comment-only resubmission.** Python has 77 exact CPython rivals among 102 current-family rivals: basic time 1/103 qualifies at 656 KB; compact time 18/103 exceeds both top 10 and ceil(15% of 103)=16 and keeps its marker. Rust has two exact rivals, second reference #10543794 at 0.015 s/508 KB permits 0.031 s; basic 0.031 s/256 KB and compact 0.015 s/220 KB both pass on time alone. These are cached comparisons, not live rankings. No Accepted ID combines measurements from different runs.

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
