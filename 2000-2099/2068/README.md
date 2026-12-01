# 2068. Parity of the number of splits

[Timus 2068](https://acm.timus.ru/problem.aspx?space=1&num=2068) · difficulty 108 · games

Original problem by Alexey Danilyuk, from the Ural Regional Team Programming Contest 2015.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

There are n heaps of nuts, each with an odd number of nuts. Two players
take turns; a move splits one heap into three non-empty heaps, each again
with an odd number of nuts. A player who cannot move loses. Daenerys
moves first, then Stannis. Find the winner under optimal play. The limits
are 1 second and 64 MB.

## Input

An odd n, 1 ≤ n ≤ 777, then n odd heap sizes from 1 to 54321.

## Output

`Daenerys` if she wins, otherwise `Stannis`.

## Checking

Repository tests compare the complete output text, ignoring only trailing whitespace. Preserve meaningful spaces, line breaks, case and punctuation.

## Examples

### Example 1

Input:

```
1
7
```

Output:

```
Daenerys
```

### Example 2

Input:

```
3
3 5 7
```

Output:

```
Stannis
```

### Example 3

Input:

```
5
11 17 5 21 9
```

Output:

```
Daenerys
```

## Solution

No strategy matters here. A move replaces one heap by three, so the
number of heaps grows by exactly two, and the total number of nuts never
changes. The game is over exactly when every heap holds one nut: a heap
of 3 or more odd nuts can always be split as 1 + 1 + (a − 2). At that
point there are as many heaps as nuts, so the number of moves made is
always (S − n) / 2, the sum of (aᵢ − 1) / 2 over the heaps.

Daenerys makes the odd-numbered moves. In the own examples there are 3,6 and 29 moves respectively, so the answers are Daenerys, Stannis and Daenerys. The third contributions are 5+8+2+10+4=29. Work is O(n).

## Optimized solutions

`2068_games_optimized.py` remains one file for both interpreters. Its current exact-source CPython 3.12 receipt #11327048 is 0.078 s /696 KB; time rank 5/50 meets the shared top-ten/top-15% rule, with memory ignored because it is below 1024 KB. Its row has no asterisk and there is no separate language target. The same exact bytes also have historical PyPy 3.10 receipt #11325080,0.109 s /236 KB. Keep each time/memory pair together: never combine 0.078 s with 236 KB. Earlier memory-saving comments refer to the PyPy pair; current CPython 696 KB uses more memory than the teaching base 388 KB. Different interpreters and a one-tick time change cannot isolate the benefit of os._exit or tokenization. All teaching files remain.

`2068_games_optimized.java`. Keep the same XOR of ((heap−1)/2) parity. Read from the existing standard input stream without an additional byte array, and write the fixed winner bytes through System.out.write followed by flush. This avoids String encoding while using the ordinary permitted standard stream; no FileDescriptor access is used. O(N) time and constant auxiliary space.

Compared with `2068_games.java`: time 0.109 s → 0.093 s; memory 480 KB → 340 KB.

`2068_games_optimized.py`. Keep the fixed-total-moves invariant: a split adds two heaps, so heap a contributes (a-1)//2 moves before all nuts are singleton heaps. Only the sum parity matters. XOR each contribution parity as its integer arrives rather than storing all text tokens and summing the full count. A bounded 65536-byte tokenizer retains only parser blocks and an unfinished token; game state is one bit. Time O(N) for bounded heap sizes, storage bounded independently of N. The standalone judge program explicitly flushes stdout before os._exit(0), skipping normal interpreter finalization. Its own Accepted measures the memory gain. The exit change alone does not improve asymptotic complexity, and its runtime benefit is not a portable guarantee. The simple version remains unchanged.

Compared with `2068_games.py`: time 0.093 s → 0.109 s; memory 388 KB → 236 KB.

## Language notes

The 18 November 2026 comparison is historical, without ID/date cutoff. Current admission and markers use the shared [rating criteria](../../RATING_CRITERIA.md): top ten OR top 15% for every required metric and every family. Below 1024 KB compare time alone; otherwise compare both. With 1–10 exact-compiler rivals, ranks are replaced by reference min(3,count), allowing 15% regression and at least one displayed tick for time; take the larger time cap, not their sum. Exclude FOREIGN submissions below 0.015 s before counting/selecting compiler cohorts and comparing memory; floor only OUR time at 0.015 s. Prefer current compilers and record same-language historical fallback if there are no rivals. Separate first-place and 30%-improvement admission routes are obsolete.

Earlier PyPy comparison: `2068_games_optimized.py`: time place 33/50, memory place 1/50 in this comparable sample.

Saved current coverage: C++124 KB passes time 1/114. Go 1108 KB must compare BOTH metrics even though its reference uses 1020 KB: TWO EXACT Go 1.14 rivals select SECOND #9141452 (0.031 s /1020 KB), limits 0.046 s /1173.00 KB; own 0.031 s /1108 KB passes. Java optimized 340 KB passes time 6/152; its teaching base 480 KB has time 32/152 and fails. Optimized CPython 696 KB passes time 5/50; its teaching base 388 KB has time 20/50 and fails. ONE EXACT Rust 1.75 rival #11232973 (0.046 s /216 KB) gives time cap 0.062 s; own 0.015 s /256 KB passes TIME ONLY. Ordinary tiny-cohort ranks are not an alternative to those required reference comparisons. Suitable bases are reused without duplicates; teaching-only files are not optimization targets.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [2068_games.cpp](2068_games.cpp) | G++ 13.2 x64 | games | O(n) | AC | 0.015 s | 124 KB | 11294416 |
| [2068_games.go](2068_games.go) | Go 1.14 x64 | games | O(n) | AC | 0.031 s | 1108 KB | 11294420 |
| [2068_games.java](2068_games.java) | Java 1.8 | games | O(n) | AC | 0.109 s | 480 KB | 11304044 |
| [2068_games.py](2068_games.py) | Python 3.12 x64 | games | O(n) | AC | 0.093 s | 388 KB | 11304045 |
| [2068_games.rs](2068_games.rs) | Rust 1.75 x64 | games | O(n) | AC | 0.015 s | 256 KB | 11304046 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [2068_games_optimized.py](2068_games_optimized.py) | Python 3.12 x64 | games | O(N) | AC | 0.078 s | 696 KB | 11327048 |
| [2068_games_optimized.java](2068_games_optimized.java) | Java 1.8 | games | O(N) time; O(1) space | AC | 0.093 s | 340 KB | 11325849 |
