# 1427. Fewest messages under two length limits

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
3 6
Hello 12!
```

Output:

```
2
```

## Solution

Let L be the text length and run(i) the number of consecutive letters and spaces from zero-based position i. The farthest exclusive end of a message is min(L, i + max(N, min(M, run(i)))). A loop can advance beyond L on its last step because it counts the final partial message once and stops. As i increases, none of i + N, i + M and i + run(i) decreases. Taking minima and maxima preserves this property. By induction the longest valid message leaves the greedy plan at least as far along as any other plan after the same number of messages. Computing run lengths backwards and scanning the text takes O(L) time.

Pitfalls:

- the text may start with spaces, so the second line must be read whole
  and not after skipping whitespace (test 04);
- digits do not count as letters (tests 03, 06);
- the long form can help only if M > N and more than N consecutive characters are letters or spaces (tests 01 and 07). Test 05 has equal limits.

## Optimized solutions

C++ grows a message as it reads, starting another when the next character exceeds the applicable limit. Python marks letters and spaces with one byte per character. If N = M it divides the length into fixed-capacity blocks. Otherwise it searches from the current position for the first run of at least N+1 marked bytes. Before its start only N-character steps can help. Rounding the distance up to a multiple of N lands inside that run because the overshoot is at most N−1. Take full M-character messages there, then cover any remainder with one message of capacity at least N. If no such run exists, finish in blocks of N. The searches consume disjoint runs, and the pattern length is charged to each match, giving O(L) work with linear byte searches.

Compared with the basic versions in the tables, the recorded runs show these differences. A single timing tick does not establish a repeatable speedup.

- **C++** — less time, less memory.
- **Python** — less time, less memory.
- **Go** — less time, less memory.
- **Rust** — less time, less memory.

## Language notes

The basic C++ version stores the text and a vector of run lengths. The optimized one processes the stream with fixed buffers. Go and Rust retain the text but narrow the run lengths from 64 to 32 bits on x64. Optimized Go uses an 8 KiB reader instead of 1 MiB and replaces formatted I/O with direct conversion. Optimized Rust parses bytes using native reads and writes. Optimized Python replaces the basic run array with a byte mask and flushes before immediate exit. Leading and trailing spaces count in every version.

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
| [1427_greedy_optimized.cpp](1427_greedy_optimized.cpp) | G++ 13.2 x64 | greedy | O(L) | AC | 0.015 s | 88 KB | 11344257 |
| [1427_greedy_optimized.py](1427_greedy_optimized.py) | Python 3.12 x64 | greedy | O(L) time; O(L) input space | AC | 0.078 s | 972 KB | 11344161 |
| [1427_greedy_implementation_optimized.go](1427_greedy_implementation_optimized.go) | Go 1.14 x64 | greedy, implementation | O(L) | AC | 0.015 s | 1668 KB | 11329094 |
| [1427_greedy_implementation_parsing_optimized.rs](1427_greedy_implementation_parsing_optimized.rs) | Rust 1.75 x64 | greedy, implementation, parsing | O(L) | AC | 0.015 s | 708 KB | 11329172 |
