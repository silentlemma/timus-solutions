# 1873. GOV Chronicles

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

The table lookup, table storage and at most two output digits take O(1) work and storage. Counting I input bytes, complete parsing takes O(I) time, as reflected in the tables. Basic Python reads one whole line, basic Rust reads the whole input, and compact PyPy reads the whole input as bytes: each can use O(I) input storage. C++/Go use bounded conversion state; compact Go has a 16-byte reused array and compact Java a 1024-byte buffer, O(1) auxiliary storage for this bounded token. Scanner may retain an input-sized delimiter/token buffer, so a safe bound for basic Java is O(I). No offline search or inferred unknown table entries are involved: the source comments identify the statement story as the data source.

## Optimized solutions

All versions use the same fourteen-entry table. Compact Java replaces Scanner with FastInput and its 1024-byte buffer. Main calls only nextInt→nextLong, which skips whitespace and accumulates the bounded integer directly; UTF-8/string/decimal/lookahead helpers are present but unused by this task. Output remains System.out.println of the selected count. The recorded pair is 0.109 s/1584 KB→0.093 s/460 KB.

Compact Go reads with syscall.Read into 16 bytes, carries the identifier across partial reads, retries EINTR, then reuses the array for at most two digits and a newline. writeAll handles partial writes and interrupted calls. Its pair is 0.031 s/1072 KB→0.015 s/288 KB. Compact PyPy opens standard descriptors as unbuffered binary streams, reads all input, and selects a pre-encoded answer. It retains O(I) bytes and its accepted 0.140 s/208 KB run is smaller but slower than the basic CPython 0.078 s/388 KB run; this is not proof of acceleration across interpreters.

Basic C++, Go, Python and Rust already meet their applicable current targets, so the same files cover those families without identical copies. Basic Java is retained for clarity; the distinct compact Java source supplies its qualifying version. The optional compact PyPy source remains a smaller historical alternative with a known missed time target. Teaching-only basic Java is not an optimization task; its asterisk is removed. Rust is a combined basic/qualifying file and passes its exact-compiler rule, so its obsolete asterisk is removed too.

## Language notes

Use the shared [rating criteria](../../RATING_CRITERIA.md): top ten OR top 15% for all families; strictly below 1024 KB compare only time. For 1–10 exact-compiler rivals use the prescribed first/second/third reference with 15% tolerance and at least one displayed time tick. Exclude foreign times below 0.015 s before selecting cohorts; disclose old-compiler fallback. The previous first-place/non-C++ and 30%-improvement wording was a historical profile, not the present rule; all historical Accepted pairs and IDs stay unchanged.

The saved data have 34 current C++ rivals, giving time 1/35 at 112 KB (time alone). Go has 0 current and one Go 1.3 rival: ordinary fallback gives base time 2/2 and memory 1/2 at 1072 KB; compact time 1/2 at 288 KB. Both qualify. Java has 27 current rivals: base time 15/28 and memory 22/28 at 1584 KB fails; compact time 4/28 at 460 KB passes time alone. Its memory 1/28 is descriptive, not a required comparison below 1024 KB.

CPython has seven exact rivals; the third 11230519 at 0.078 s/380 KB gives a 0.093 s tick-based cap. Base 0.078 s/388 KB passes time alone. PyPy has 17 exact rivals, so the ordinary rule applies: compact time 21/25 in the current combined family snapshot misses both top ten and top 15%; memory 1/25 cannot waive that. Rust has two exact Rust 1.75 rivals; the second 10823345 at 0.015 s/240 KB gives a 0.031 s time cap. Base 0.015 s/240 KB passes time alone; memory rank 2/3 does not disqualify it. No separate optimized Rust copy is needed. These are cached cohorts, not a claimed newly fetched 18 November calendar slice.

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
| [1873_implementation_optimized.py](1873_implementation_optimized.py) \* | PyPy 3.10 x64 | implementation | O(I) | AC | 0.14 s | 208 KB | 11311240 |
| [1873_implementation_optimized.java](1873_implementation_optimized.java) | Java 1.8 | implementation | O(I) | AC | 0.093 s | 460 KB | 11324804 |

\* The optional compact PyPy version is Accepted but misses its numerical time target. The separate simple CPython source already covers this language family; basic Java is retained for teaching and compact Java qualifies.
