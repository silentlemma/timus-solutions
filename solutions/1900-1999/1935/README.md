# 1935. Minimum Sheets with Reorderable Clearances

[Timus 1935](https://acm.timus.ru/problem.aspx?space=1&num=1935) · difficulty 80 · greedy

Original problem from Open Ural FU Championship 2012 | by Tatiana Sharypova (prepared by Oleg Dolgorukov).

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

Place n thin objects between the sheets of a book, in any order.
Object i requires at least a_i sheets between itself and each neighboring
object or cover. The same gap must satisfy both adjacent objects.
Find the minimum total number of sheets. Limits: 1 second, 64 MB.

## Input

The first line contains n, 1≤n≤100. The next line contains n integers
a_i, 1≤a_i≤100. The input order does not restrict placement order.

## Output

One integer: the minimum sufficient sheet count.

## Checking

Outputs are compared token by token.

## Examples

```
4
2 7 3 6
```

```
25
```

## Solution

The answer is the sum of all requirements plus the largest one, S + M.

It cannot be less: take an object with the largest requirement M. Each
object to its left needs its own gap on its left side, each object to
its right needs its own gap on its right side, and the largest object
needs both of its gaps. These are n + 1 different gaps, and together
they hold at least S + M sheets.

It is enough: sort the requirements a₁ ≤ … ≤ aₙ and put the objects in
this order with a₁ sheets before the first, a_(i+1) sheets between
objects i and i + 1, and aₙ after the last. Every gap holds what the
larger of its neighbours needs, and the total is S + M. `O(n)`; the
program does not need to sort.

Pitfalls:

- neighbours share a gap: it needs the larger requirement, not the sum;
- the order of the input does not matter: 100, 1, 100 needs 301 sheets,
  not 400;
- one object needs 2a₁ sheets.

## Optimized solutions

optimized Java implementation keeps the sum-plus-maximum formula but replaces the simple version's Scanner with a custom 512-byte refillable decimal reader. It also writes the nonnegative result directly into a 21-byte array of digits and a newline instead of using general integer text formatting. This contrasts both input and output with the simple Java file; it is not merely an output change. Time is O(L + n), with fixed auxiliary buffers. Since n and each requirement are at most 100, the answer is at most 10100 and fits an int; the output array has ample capacity. Two concise source comments explain these I/O choices.

The C++ alternative reads with scanf rather than iostream and computes the sum and maximum incrementally, avoiding a requirements array. It retains the same sum-plus-maximum formula.

## Language notes

No sorting is performed: the formula uses O(n) numerical work and O(1) accumulator state. Basic C++/Go retain n requirements, O(n) space. Basic Python stores the parsed integer list and a requirements slice; Rust retains input String and a vector, O(I+n) total space for I input bytes. Basic Java accumulates while reading, with O(1) numerical state plus its Scanner token buffer. The C++/Java alternatives use fixed buffers and O(1) auxiliary space. Including physical parsing, time is O(I+n).

The readable basic implementations already provide source-verified qualifying coverage for Python; a separate fast file is not required for those families. The current solution tables retain each remaining implementation's own Accepted and paired measurements.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|------------|
| [1935_greedy.cpp](1935_greedy.cpp) | G++ 13.2 x64 | greedy | O(n) | AC | 0.015 s | 428 KB | 11291786 |
| [1935_greedy.go](1935_greedy.go) | Go 1.14 x64 | greedy | O(n) | AC | 0.015 s | 1092 KB | 11291790 |
| [1935_greedy.java](1935_greedy.java) | Java 1.8 | greedy | O(n) | AC | 0.109 s | 1720 KB | 11303361 |
| [1935_greedy.py](1935_greedy.py) | Python 3.12 x64 | greedy | O(n) | AC | 0.078 s | 332 KB | 11291793 |
| [1935_greedy.rs](1935_greedy.rs) | Rust 1.75 x64 | greedy | O(n) | AC | 0.015 s | 236 KB | 11291800 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|------------|
| [1935_greedy_optimized.cpp](1935_greedy_optimized.cpp) | G++ 13.2 x64 | greedy | O(n) | AC | 0.015 s | 124 KB | 11303651 |
| [1935_greedy_optimized.java](1935_greedy_optimized.java) | Java 1.8 | greedy | O(N) time; fixed buffers | AC | 0.078 s | 356 KB | 11334109 |
