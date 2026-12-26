# 1873. Counting Contest Appearances

[Timus 1873](https://acm.timus.ru/problem.aspx?space=1&num=1873) · difficulty 365 · implementation

Original problem by Mikhail Rubinchik, from the Ural Regional Team Programming Contest 2011.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

The statement tells the long history of the team Alarm, later
Team.GOV, contest by contest, with every change of its line-up. The
players are numbered from 0 to 13. Given a player's number, print how
many contests that player played for the team. The warm-up round of
the last Ural championship does not count.

Time limit: 0.5 seconds. Memory limit: 64 MB.

## Input

One integer from 0 to 13: the player identifier.

## Output

The number of contests the player played for the team.

## Checking

Repository tests compare the output tokens exactly; whitespace between tokens is insignificant.

## Examples

### Example 1

Input:

```
2
```

Output:

```
12
```

### Example 2

Input:

```
7
```

Output:

```
1
```

## Solution

All the work is in reading the story carefully; the program only looks
up a table. The contests and their line-ups, in order:

| Contests | Players |
| --- | --- |
| Alarm: university, quarterfinal, semifinal, Ural, Tatarstan | 0, 1, 2 |
| university, autumn 2008 | 1, 2 |
| quarterfinal | 1, 2, 3 |
| semifinal | 1, 2, 4 |
| selection for the Ural championship | 1, 2, 5 |
| Ural championship | 1, 5 |
| quarterfinal, university, semifinal | 1, 2, 6 |
| Battle of Generations | 1, 6, 7 |
| selection for the Ural championship | 5, 6 |
| Ural championship | 1, 5, 6 |
| university, quarterfinal, All-Siberian, semifinal | 1, 8, 9 |
| the last Ural championship | 1, 3, 10 |
| SWERC | 1, 12, 13 |

Summing up gives 5, 21, 12, 2, 1, 4, 6, 1, 4, 4, 1, 0, 1, 1 contests
for players 0 to 13. `O(1)`.

Pitfalls:

- player 11 only took part in the warm-up round, so the answer is 0;
- some contests were played by two people: the 2008 university
  championship without player 3, a Ural championship without player 2,
  and a selection round without player 1;
- the SWERC contest from the end of the story counts too.

The thirteen grouped rows above expand to 22 counted contests. Counting each player occurrence gives 63 player appearances and the fourteen-entry answer table; player 11 has no counted appearance. This includes SWERC and excludes the last warm-up. Tests enumerate every identifier 0..13, so the original example identifiers also occur as unavoidable members of the full domain, rather than being the displayed examples. Our own displayed identifiers are 2 (12 contests) and 7 (one contest).

Table lookup, table storage and output take O(1) work and space. Parsing I input bytes takes O(I) time. Basic Python reads a whole line, Rust the whole input, and Java Scanner can retain an input-sized token buffer, so these versions can require O(I) input space. C++ and Go use bounded parsing state. Optimized Go reuses 16 bytes, and optimized Java has a 1024-byte refill buffer. The answers come directly from counting contests in the statement, without an offline search.

## Optimized solutions

All versions use the same fourteen-entry table. Optimized Java replaces Scanner with a 1024-byte refill buffer and parses the identifier directly. Only nextInt and nextLong are used by this task; the other general parser helpers are unused. Optimized Go reads through syscall.Read into 16 bytes, carries digits across partial reads and retries EINTR. It reuses the buffer for output, completing partial and interrupted writes. The recorded Go and Java runs improve both time and memory over their basic counterparts. Individual judge runs do not establish a repeatable speedup.

## Language notes

Basic C++, Go, Python and Rust already cover their required families. Basic Java remains the readable version, and optimized Java supplies its qualifying run. Optimized Go supplies a distinct faster alternative. Compare the paired measurements in the tables using the shared [rating criteria](../../../docs/RATING_CRITERIA.md), including the time tick and the memory exception strictly below 1024 KB. The slower PyPy alternative is preserved in the private archive.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1873_implementation.cpp](1873_implementation.cpp) | G++ 13.2 x64 | implementation | O(I) | AC | 0.015 s | 112 KB | 11325583 |
| [1873_implementation.go](1873_implementation.go) | Go 1.14 x64 | implementation | O(I) | AC | 0.031 s | 1072 KB | 11290961 |
| [1873_implementation.java](1873_implementation.java) | Java 1.8 | implementation | O(I) | AC | 0.109 s | 1584 KB | 11290964 |
| [1873_implementation.py](1873_implementation.py) | Python 3.12 x64 | implementation | O(I) | AC | 0.078 s | 388 KB | 11290962 |
| [1873_implementation.rs](1873_implementation.rs) | Rust 1.75 x64 | implementation | O(I) | AC | 0.015 s | 240 KB | 11290966 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1873_implementation_optimized.go](1873_implementation_optimized.go) | Go 1.14 x64 | implementation | O(I) | AC | 0.015 s | 288 KB | 11311200 |
| [1873_implementation_optimized.java](1873_implementation_optimized.java) | Java 1.8 | implementation | O(I) | AC | 0.093 s | 460 KB | 11324804 |
