# 1483. Table Football

[Timus 1483](https://acm.timus.ru/problem.aspx?space=1&num=1483) · difficulty 384 · math

Original problem by Sergey Pupyrev, from the Ural State University Championship, October 7, 2006.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

N teams (1 ≤ N ≤ 1000) play a round robin: every pair meets once, a
win gives 3 points, a draw 1 and a loss 0. Teams with equal points
share a place. One team finished first and another last. Find the
smallest number of points the first team could have and the largest
number the last team could have.

Time limit: 1 second. Memory limit: 64 MB.

## Input

N.

## Output

The two numbers.

## Checking

Repository tests compare the complete output text, ignoring only trailing whitespace. Preserve meaningful spaces, line breaks, case and punctuation.

## Examples

### Example 1

Input:

```
2
```

Output:

```
1 1
```

## Solution

Every match gives out at least 2 points, as a draw, and at most 3, as a
win. So the teams share at least N(N − 1) points and the leader has at
least the average N − 1; if every match is drawn, every team has
exactly N − 1.

The teams share at most 3·N(N − 1)/2 points, so the last team has at
most ⌊3(N − 1)/2⌋. For odd N every team can win exactly half of its
N − 1 matches, which gives everyone 3(N − 1)/2. For even N, let the
teams draw in pairs, one draw each, and split the remaining matches so
that every team wins half of its other N − 2: everyone gets
3(N − 2)/2 + 1 = ⌊3(N − 1)/2⌋. `O(1)`.

Pitfalls:

- with one team there are no matches: 0 and 0 (test 02);
- for even N the bound needs one draw per team, since all-decisive
  results give multiples of 3 (test 04);
- the two answers are optimised separately, not in one tournament
  (test 03).

## Optimized solutions

Go keeps the same two formulas n−1 and floor(3(n−1)/2). It reads the team count into a small byte buffer and reuses that buffer to format both answers, avoiding general formatted input and output. It uses the standard handles through syscall.Read and syscall.Write, retrying interrupted calls and completing partial writes.

The C++, Python and Rust bases qualify and are reused without duplicate files, but under the shared [criteria](../../RATING_CRITERIA.md), including time only strictly below 1024 KB. Python at 320 KB passes time 6/22; Rust at 232 KB passes its single-rival tick-adjusted time limit 0.031 s. Java base is a teaching version: time 6/14 passes but required memory 11/14 fails. Java coverage therefore uses `1483_math_optimized.java`, 0.078 s / 456 KB, passing time 1/14. Both Go implementations pass their recorded comparison.

`1483_math_optimized.java`. Java retains the algorithm and its data structures described for the simple version. A fixed byte buffer and FastInput replace Scanner and its regular-expression and locale machinery. Integer tokens are parsed directly; strings still use UTF-8 decoding when requested, and decimal tokens retain explicit numeric conversion. Lookahead keeps a token only when needed. The output algorithm is unchanged. This removes general-purpose parsing overhead; the table describes algorithmic work, with input scanning linear in the number of bytes and a bounded input buffer.

Compared with `1483_math.java`: time 0.093 s → 0.078 s; memory 1588 KB → 456 KB.

## Language notes

Auxiliary algorithm state is O(1): the team count and two arithmetic results, with no tournament matrix or list. A source that retains its input text additionally uses I input bytes; parser buffers are separate. Output has two bounded integers (at most four digits each for N<=1000), so it is constant size on this domain.

Simple teaching rows are not marked for performance; removing their stars does not make Java base qualify. C++ and Python qualify by ordinary time ranks 1/33 and 6/22; Rust uses its one-exact-rival reference/tick limit. Memory below 1024 KB is ignored. Historical Java paired measurements remain observations and each table row retains its own Accepted source evidence; no metrics are combined.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1483_math.cpp](1483_math.cpp) | G++ 13.2 x64 | math | O(1) | AC | 0.001 s | 128 KB | 11286749 |
| [1483_math.go](1483_math.go) | Go 1.14 x64 | math | O(1) | AC | 0.015 s | 1084 KB | 11286751 |
| [1483_math.java](1483_math.java) | Java 1.8 | math | O(1) | AC | 0.093 s | 1588 KB | 11286754 |
| [1483_math.py](1483_math.py) | Python 3.12 x64 | math | O(1) | AC | 0.078 s | 320 KB | 11286753 |
| [1483_math.rs](1483_math.rs) | Rust 1.75 x64 | math | O(1) | AC | 0.015 s | 232 KB | 11286756 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1483_math_optimized.go](1483_math_optimized.go) | Go 1.14 x64 | math | O(1) | AC | 0.015 s | 268 KB | 11311199 |
| [1483_math_optimized.java](1483_math_optimized.java) | Java 1.8 | math | O(1) | AC | 0.078 s | 456 KB | 11324807 |
