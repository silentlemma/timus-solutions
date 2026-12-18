# 2023. Walking between three destinations

[Timus 2023](https://acm.timus.ru/problem.aspx?space=1&num=2023) · difficulty 40 · implementation

Original problem by Alex Samsonov, from the NEERC 2014 Eastern Subregional Contest.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

Three destinations occupy consecutive positions 0, 1 and 2 on a line.
Each recipient label belongs to exactly one destination according to
this complete table:

| Position | Recipient labels |
| --- | --- |
| 0 | Alice, Ariel, Aurora, Phil, Peter, Olaf, Phoebus, Ralph, Robin |
| 1 | Bambi, Belle, Bolt, Mulan, Mowgli, Mickey, Silver, Simba, Stitch |
| 2 | Dumbo, Genie, Jiminy, Kuzko, Kida, Kenai, Tarzan, Tiana, Winnie |

Process a sequence of `n` labels in its given order, starting at
position 0. Moving to an adjacent position costs one step; processing a
label at its destination costs nothing. Find the total steps needed. The
route ends at the final destination: there is no required return to
position 0. Labels may repeat. Limits: `1 ≤ n ≤ 1000`, 1 second, 64 MB.

## Input

The first line contains `n`. Each of the following `n` lines contains
one label from the table, with exactly the displayed spelling and
capitalization. The line order is the processing order. All labels
contain only letters and have length at most seven.

## Output

Print one integer: the total number of steps, between 0 and `2n` inclusive.

## Checking

Outputs are compared token by token.

## Examples

```
6
Dumbo
Bambi
Alice
Winnie
Tiana
Mulan
```

```
7
```

## Solution

Look up the position of every label in the table and walk there: going
from position p to position q takes |p − q| steps. Add up these
distances, starting at position 0. `O(n)`.

The scan takes O(n) time. The distance accumulator itself needs O(1) state. The fixed 27-label dictionary and names of at most seven letters are constant-size data: both C++ files, Go, both Java files and the streaming ordinary-entry Rust basic process input incrementally and use O(1) auxiliary space, including their bounded input buffers. Both Python files retain the whole input and split tokens; basic Rust implementation retains an input String, and the optimized C-entry Rust implementation retains a byte Vec. These four implementations therefore use O(n) auxiliary space, since label lengths are bounded. Scanning that retained input byte by byte does not make its storage constant.

In the example the positions are 0 → 2 → 1 → 0 → 2 → 2 → 1, and the steps are
2 + 1 + 1 + 2 + 0 + 1 = 7.

Pitfalls:

- the walk starts at position 0 before the first label;
- there is no walk back after the last label.

## Optimized solutions

The optimized C++ and Java solutions read input byte by byte without storing names. A label has just one capital, its initial. A, P, O and R identify position 0; B, M and S position 1; the other initials position 2. The digits of n contain no capitals, so each capital in the input starts the next label.

The ordinary-entry alternative Rust implementation recognizes capital initials while streaming bytes, rather than retaining names and a lookup map. Both Rust algorithms take O(n) time. The separate C-entry version retains the complete byte input, so its O(n) input buffer must be distinguished from the streaming version.

The entries below use the shared [rating criteria](../../RATING_CRITERIA.md) and exact-source Accepted evidence. Earlier performance discussions describe historical runs and snapshots, not a separate current admission rule. Meaningful simple versions and earlier distinct implementations remain available.

alternative Rust implementation. The C entry calls the solver directly and flushes Rust output before returning; the archived ordinary-entry implementation remains available.

## Language notes

No language needs anything special.

The optimized Python version identifies the cabinet from the first byte of each name, using the same three groups of initials.

Current table roles follow the [implementation policy](../../IMPLEMENTATION_POLICY.md). The basic table preserves readable solutions and useful different algorithms; a qualifying basic already closes its language. Separate optimized rows are selected by recorded time first and lower memory at equal time. Historical tuning names do not override the table roles.

Current paired comparisons with the shared time floor: C++: equal comparison time with lower recorded memory; Java: lower recorded time and memory; Python: lower recorded time with equal memory; Rust (against both basic variants): lower recorded time and memory. These are whole-process observations, separate from the asymptotic storage bounds above; they do not establish causal or repeatable general speedups.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [2023_implementation.cpp](2023_implementation.cpp) | G++ 13.2 x64 | implementation | O(n) | AC | 0.015 s | 400 KB | 11303356 |
| [2023_implementation.go](2023_implementation.go) | Go 1.14 x64 | implementation | O(n) | AC | 0.015 s | 1156 KB | 11303357 |
| [2023_implementation.java](2023_implementation.java) | Java 1.8 | implementation | O(n) | AC | 0.140 s | 1964 KB | 11303358 |
| [2023_implementation.py](2023_implementation.py) | Python 3.12 x64 | implementation | O(n) | AC | 0.078 s | 400 KB | 11303359 |
| [2023_implementation.rs](2023_implementation.rs) | Rust 1.75 x64 | implementation | O(n) | AC | 0.046 s | 424 KB | 11303360 |
| [2023_implementation_parsing.rs](2023_implementation_parsing.rs) | Rust 1.75 x64 | implementation | O(n) | AC | 0.031 s | 232 KB | 11303793 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [2023_implementation_optimized.cpp](2023_implementation_optimized.cpp) | G++ 13.2 x64 | implementation | O(n) | AC | 0.015 s | 100 KB | 11303660 |
| [2023_implementation_optimized.java](2023_implementation_optimized.java) | Java 1.8 | implementation | O(n) | AC | 0.078 s | 344 KB | 11303663 |
| [2023_implementation_optimized.py](2023_implementation_optimized.py) | Python 3.12 x64 | implementation | O(n) | AC | 0.062 s | 400 KB | 11335449 |
| [2023_implementation_parsing_optimized.rs](2023_implementation_parsing_optimized.rs) | Rust 1.75 x64 | implementation, parsing | O(n) | AC | 0.015 s | 176 KB | 11328981 |
