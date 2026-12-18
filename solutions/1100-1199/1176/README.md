# 1176. Laying every missing one-way channel in one round trip

[Timus 1176](https://acm.timus.ru/problem.aspx?space=1&num=1176) · difficulty 335 · graphs

Original problem by Pavel Atnashev, from the Third USU Personal Programming Contest, Ekaterinburg, February 16, 2002.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

`N ≤ 1000` planets have some one-way channels, given as an adjacency
matrix. Every ordered pair of different planets must get a channel. A
builder starts at planet `A`, can only move by laying a new channel, must
lay exactly the missing ones and must return to `A`. At most 32,000
channels are missing, and a solution is guaranteed. Print the channels in
the order they are laid.

Time limit: 1 second. Memory limit: 64 MB.

## Input

First line: integers N and A, 1<=A<=N<=1000. The next N rows
contain N binary integers each. Entry (i,j)=1 means the channel
i→j already exists, 0 means absent. Only off-diagonal zeros must
be built; diagonal entries are ignored. Labels run from 1 to N.
At most 32000 directed channels are missing and the requested
closed route from A is guaranteed to exist.

## Output

The laid channels, one `from to` pair per line.

## Checking

Any order is accepted if it is a walk from `A` back to `A` that uses
every missing channel exactly once and nothing else.

## Examples

### Example 1

Input:

```
5 3
0 0 1 1 1
1 0 0 1 1
0 1 0 0 1
1 1 1 0 0
1 1 0 1 0
```

Output:

```
3 1
1 2
2 3
3 4
4 5
5 3
```

## Solution

The builder's route is a closed walk through all missing channels, each
once: an Euler circuit of the graph of missing channels. A solution is
promised, so every planet has as many missing channels out as in, and
the ones with any are reachable from `A`.

Hierholzer's algorithm builds the circuit with an explicit stack. Keep
walking along unused channels from the planet on top of the stack. When a
planet has none left, pop it onto the answer. Popped planets come out in
reverse order of the circuit, with every side loop spliced in where it
was found. `O(N² + M)`, where reading the matrix dominates.

Let M be the missing-channel count and I input bytes. Adjacency
lists use O(N+M) words, next-edge indices O(N), and Hierholzer
may keep M+1 vertices on its stack. The bases also retain an
O(M) circuit; this is not an O(N)-stack algorithm. Python retains
the full input with O(N²) token references plus I bytes; simple
Rust retains its input String. Other native readers need no full
matrix storage. Buffered output strings/lists may hold O(M) records
or O(M log(N+1)) characters; N<=1000 bounds each label to four
digits. Optimized native reverse-graph versions emit immediately
with bounded output buffers and no final circuit array, but still
need O(N+M) graph/stack words. Input-byte work is O(I+N+M); the
usual O(N²+M) notation counts the binary matrix entries.

Pitfalls:

- a million matrix entries require buffered I/O; keeping the whole
  input in memory is an implementation choice, not a requirement;
- the diagonal is not a missing channel;
- if nothing is missing, the answer is empty;
- a recursive walk could go 32,000 levels deep, hence the explicit stack.

Every printed route was checked against the missing channels on 100
random small empires and on generated ones with a thousand planets and
32,000 missing channels.

## Optimized solutions

The C++, Go and Rust variants build lists of incoming missing channels and run Hierholzer’s algorithm on the reversed graph. Popping the stack reverses the circuit of that graph, so successive popped planets already give the route in the required direction. Each channel can be printed immediately. Planet numbers in the lists and stack fit in 16 bits. Reading the matrix and constructing the route still take O(N² + M) time.

Use the shared [rating criteria](../../RATING_CRITERIA.md). The
source-bound cache confirms the Java/Python bases, both Go/Rust
sources and optimized C++. Simple C++ remains a teaching version
despite missing time. Python at 18940 KB passes both time and
memory under its exact-version small-cohort comparison, not an
ordinary rank-only admission. Java and Go/Rust bases also require
both metrics; versions below 1024 KB use time only. Retained simple
rows are unstarred; qualifying bases are reused without copies.

## Language notes

These notes describe the simple implementations.

- C++ and Rust read the matrix with their usual parsers, Go with a
  word scanner, Java with a hand-written byte reader, and Python by
  splitting the whole input once.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1176_graphs.cpp](1176_graphs.cpp) | G++ 13.2 x64 | graphs | O(N² + M) | AC | 0.531 s | 368 KB | 11283205 |
| [1176_graphs.go](1176_graphs.go) | Go 1.14 x64 | graphs | O(N² + M) | AC | 0.062 s | 5968 KB | 11283209 |
| [1176_graphs.java](1176_graphs.java) | Java 1.8 | graphs | O(N² + M) | AC | 0.156 s | 2608 KB | 11283233 |
| [1176_graphs.py](1176_graphs.py) | Python 3.12 x64 | graphs | O(N² + M) | AC | 0.203 s | 18940 KB | 11283224 |
| [1176_graphs.rs](1176_graphs.rs) | Rust 1.75 x64 | graphs | O(N² + M) | AC | 0.031 s | 3560 KB | 11283239 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1176_graphs_optimized.cpp](1176_graphs_optimized.cpp) | G++ 13.2 x64 | graphs | O(N² + M) | AC | 0.062 s | 340 KB | 11310387 |
| [1176_graphs_optimized.go](1176_graphs_optimized.go) | Go 1.14 x64 | graphs | O(N² + M) | AC | 0.031 s | 1180 KB | 11310389 |
| [1176_graphs_optimized.rs](1176_graphs_optimized.rs) | Rust 1.75 x64 | graphs | O(N² + M) | AC | 0.031 s | 364 KB | 11310388 |
