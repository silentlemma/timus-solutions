# 1427. SMS

[Timus 1427](https://acm.timus.ru/problem.aspx?space=1&num=1427) · difficulty 364 · greedy

Original problem by Dmitry Kovalioff, Nikita Rybak and Ilya Grebnov, from Timus Top Coders: First Challenge.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

A text of up to 100 000 characters (Latin letters, spaces, digits and
the marks . , ; : ! ? - ") is cut into consecutive SMS messages. A
message of only letters and spaces may be up to M characters long; any
other message only up to N (1 ≤ N ≤ M ≤ 10 000). Find the smallest
number of messages.

Time limit: 0.5 seconds. Memory limit: 64 MB.

## Input

Line 1 contains N and M, 1≤N≤M≤10000. Line 2 contains the text, of length 1≤L≤100000, followed by a line ending. Leading and trailing spaces are meaningful and must be preserved.

## Output

The smallest number of messages.

## Checking

Repository tests compare the complete output text, ignoring only trailing whitespace. Preserve meaningful spaces, line breaks, case and punctuation.

## Examples

### Example 1

Input:

```
10 15
On the 11-th of February, 2006 the contest "Timus Top Coders: First Challenge" is held!
```

Output:

```
8
```

## Solution

Let run(i) be the number of letters and spaces starting at position i.
A message starting at i can end anywhere up to i + max(N, min(M,
run(i))). This farthest end never moves back as i grows (i + N and the
end of the run of letters both only grow), and with such a monotone
reach the greedy that always sends the longest possible message is
optimal: any other plan is at each step no farther ahead. The runs are
counted from the end of the text. `O(L)`.

Pitfalls:

- the text may start with spaces, so the second line must be read whole
  and not after skipping whitespace (test 04);
- digits do not count as letters (tests 03, 06);
- a message of letters may be shorter than N anyway; the long form only
  helps when the run is longer than N (test 05).

## Optimized solutions

`1427_greedy_optimized.cpp`. Keep the exact streaming longest-message greedy rule and ASCII letter/space classification. A 4 KiB fread buffer replaces one locked input call per byte. Discard only the header remainder and terminal CR/LF, preserving leading/trailing spaces and punctuation in the text. The current length/plain-text flag still determines whether the next byte starts a new message. Time O(L), fixed auxiliary storage; no complete text string is retained.

Exact-source Accepted #11326989: 0.015 s / 88 KB. Saved G++ 13.2 sample, 2026-11-20: time rank 1/67, memory rank 1/67. Teaching sources remain unchanged.

`1427_greedy_optimized.py`. Keep the same farthest-reach greedy message count and Unicode isalpha semantics. Instead of precomputing a length-L suffix-run array, scan only the letters/spaces consumed by the current message, up to the maximum length. Every scanned character is consumed before the next iteration, so total scanning is O(L). The UTF-8 text line itself is retained: O(L) input storage, with O(1) additional state. Strip only CR/LF, preserving meaningful spaces and punctuation.

Compared with `1427_greedy.py`: time 0.093 s → 0.14 s; memory 4392 KB → 1 852 KB.

C++ and Go extend the current message while reading the text. Keep its length and whether every character so far is a letter or space. Once the next character would exceed the applicable limit, finish the current message and use that character to start the next. This implements the same longest-message rule in O(L) time with O(1) extra space.

The current fast set reuses simple Java and selects optimized C++, Go, Python and Rust. Simple Go/Rust remain for teaching but fail their required memory limits; they are not qualifying fast sources. No identical copies are needed. The shared criteria, not separate language-first-place targets, determine qualification.

### Accepted source update

The entries below use the shared [rating criteria](../../RATING_CRITERIA.md) and exact-source Accepted evidence. Earlier performance discussions describe historical runs and snapshots, not a separate current admission rule. Meaningful simple versions and earlier distinct implementations remain available.

`1427_greedy_implementation_optimized.go`. Reduce the reader refill buffer to 8192 bytes and store suffix-run lengths as uint32. ReadString still reads complete lines of arbitrary allowed length, including leading spaces; the greedy jump rule is unchanged. Specialize token conversion and numeric output to the types actually used, removing unused generic branches while retaining the algorithm and comments.

Accepted #11329094 (Go 1.14 x64): **0.015 s / 1668 KB**. Archived comparison: `1427_greedy.go` (Go 1.14 x64) — 0.031 s / 3196 KB (#11286186).

### Accepted source update

The entries below use the shared [rating criteria](../../RATING_CRITERIA.md) and exact-source Accepted evidence. Earlier performance discussions describe historical runs and snapshots, not a separate current admission rule. Meaningful simple versions and earlier distinct implementations remain available.

`1427_greedy_implementation_parsing_optimized.rs` keeps the suffix-run greedy. Run lengths use u32, while the two header values are parsed into usize (unsigned), not signed integers. Native reads use a bounded refill buffer, but native_read_all and the UTF-8 String retain the complete input; the suffix array is also O(L). Line-sensitive handling preserves the whole text and meaningful spaces. Binary Windows descriptors, the C entry and complete native output writes retain the original stream behavior.

Accepted #11329172 (Rust 1.75 x64): **0.015 s / 708 KB**. Archived comparison: `1427_greedy.rs` (Rust 1.75 x64) — 0.031 s / 1252 KB (#11286189).

## Language notes

All simple versions retain the complete text and an L+1 suffix-run array: O(L) auxiliary storage. Go’s simple reader also has a fixed 1 MiB buffer; Java/C++ arrays use int, simple Go/Rust machine-width entries, and Python integer references. Optimized C++ and the streaming Go file retain only bounded buffers/state, O(1). Optimized Python retains O(L) text but no suffix array. The later Go/Rust revisions still retain O(L) text and u32 runs; bounded native reads do not make their total storage constant. On the allowed ASCII domain Python isalpha agrees with the letter/space classification.

Shared [criteria](../../RATING_CRITERIA.md) ignore memory only strictly below 1024 KB. Rival times below 0.015 s are excluded; only our time is floored. C++ optimized passes time 1/67; simple time 42/67 fails. Java simple passes both ranks 1/28 and 10/28. Go’s one exact rival gives limits 0.031 s / 2277 KB: simple 3196 KB fails, streaming 912 KB passes time-only, and later 1668 KB passes both. Python optimized PyPy passes six-exact-rival third-reference limits 0.1610 s / 2359.80 KB; simple CPython fails its separate 878.60 KB memory limit. Rust optimized 708 KB passes time-only limit 0.031 s; simple 1252 KB fails memory 892.40 KB. There is no first-place or 30%-improvement exception; historical pairs remain observations.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1427_greedy.cpp](1427_greedy.cpp) | G++ 13.2 x64 | greedy | O(L) | AC | 0.031 s | 924 KB | 11286185 |
| [1427_greedy.go](1427_greedy.go) | Go 1.14 x64 | greedy | O(L) | AC | 0.031 s | 3196 KB | 11286186 |
| [1427_greedy.java](1427_greedy.java) | Java 1.8 | greedy | O(L) | AC | 0.093 s | 1612 KB | 11286188 |
| [1427_greedy.py](1427_greedy.py) | Python 3.12 x64 | greedy | O(L) | AC | 0.093 s | 4392 KB | 11286187 |
| [1427_greedy.rs](1427_greedy.rs) | Rust 1.75 x64 | greedy | O(L) | AC | 0.031 s | 1252 KB | 11286189 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1427_greedy_optimized.cpp](1427_greedy_optimized.cpp) | G++ 13.2 x64 | greedy | O(L) | AC | 0.015 s | 88 KB | 11326989 |
| [1427_greedy_optimized.go](1427_greedy_optimized.go) | Go 1.14 x64 | greedy | O(L) | AC | 0.031 s | 912 KB | 11310457 |
| [1427_greedy_optimized.py](1427_greedy_optimized.py) | PyPy 3.10 x64 | greedy | O(L) time; O(L) input space | AC | 0.14 s | 1852 KB | 11325485 |
| [1427_greedy_implementation_optimized.go](1427_greedy_implementation_optimized.go) | Go 1.14 x64 | greedy, implementation | O(L) | AC | 0.015 s | 1668 KB | 11329094 |
| [1427_greedy_implementation_parsing_optimized.rs](1427_greedy_implementation_parsing_optimized.rs) | Rust 1.75 x64 | greedy, implementation, parsing | O(L) | AC | 0.015 s | 708 KB | 11329172 |
