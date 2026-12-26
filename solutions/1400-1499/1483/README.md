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

One line containing integer N (1 ≤ N ≤ 1000).

## Output

Print two integers on one line separated by a space: the minimum possible score of a first-place team, followed by the maximum possible score of a last-place team.

## Checking

Tests compare the complete output text after normalizing CRLF/LF and removing whitespace at the end of the output. Internal spaces, line boundaries, case and punctuation remain significant.

## Examples

### Example 1

Input:

```
5
```

Output:

```
4 6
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

Go keeps the same formulas. It reads the team count into a small byte buffer and reuses a byte buffer to format both answers, avoiding general formatted input and output. Standard handles are accessed through syscall.Read and syscall.Write, with interrupted-call retries and partial-write completion.

Java keeps the formulas and replaces Scanner with FastInput backed by a fixed byte buffer. This avoids Scanner's regular-expression and locale machinery. Only the integer team count is needed here; the extra generic token methods do not change the arithmetic algorithm.

The optimized entries have their own source-matched Accepted receipts. The readable basic versions remain for study; a qualifying basic version supplies its language family without a duplicate source.

## Language notes

The arithmetic uses O(1) auxiliary state: the team count and two results, with no tournament matrix. A version retaining its full input additionally uses O(I) input bytes; fixed parser buffers are separate. Both output integers have at most four digits under N≤1000.

The current paired measurements are listed only in the tables. Apply the shared [rating criteria](../../../docs/RATING_CRITERIA.md), including exact-compiler sparse cohorts, the displayed time tick, and the memory exemption strictly below 1024 KB. Separate teaching sources need Accepted correctness; each implementation used for fast coverage must meet the applicable criteria.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1483_math.cpp](1483_math.cpp) | G++ 13.2 x64 | math | O(1) | AC | 0.015 s | 108 KB | 11345755 |
| [1483_math.go](1483_math.go) | Go 1.14 x64 | math | O(1) | AC | 0.031 s | 1148 KB | 11345756 |
| [1483_math.java](1483_math.java) | Java 1.8 | math | O(1) | AC | 0.109 s | 1552 KB | 11345757 |
| [1483_math.py](1483_math.py) | Python 3.12 x64 | math | O(1) | AC | 0.062 s | 352 KB | 11345763 |
| [1483_math.rs](1483_math.rs) | Rust 1.75 x64 | math | O(1) | AC | 0.015 s | 236 KB | 11345770 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1483_math_optimized.go](1483_math_optimized.go) | Go 1.14 x64 | math | O(1) | AC | 0.015 s | 268 KB | 11311199 |
| [1483_math_optimized.java](1483_math_optimized.java) | Java 1.8 | math | O(1) | AC | 0.093 s | 444 KB | 11345766 |
