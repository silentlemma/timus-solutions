# 2068. Parity of the number of splits

[Timus 2068](https://acm.timus.ru/problem.aspx?space=1&num=2068) · difficulty 108 · games

Original problem by Alexey Danilyuk, from the Ural Regional Team Programming Contest 2015.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

There are n heaps of counters, each of odd size. Two players alternate turns. A move splits one heap into three nonempty heaps of odd size. A player unable to move loses. Determine whether the first or second player wins with optimal play.

Time limit: 1 second. Memory limit: 64 MB.

## Input

The first line contains an odd integer n, 1 ≤ n ≤ 777. The second line contains n space-separated odd heap sizes, each from 1 to 54321.

## Output

Print `Daenerys` if the first player wins, otherwise `Stannis`.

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
number of heaps grows by exactly two, and the total number of counters never
changes. The game is over exactly when every heap holds one counter: a heap
of 3 or more odd counters can always be split as 1 + 1 + (a − 2). At that
point there are as many heaps as counters, so the number of moves made is
always (S − n) / 2, the sum of (aᵢ − 1) / 2 over the heaps.

The first player makes the odd-numbered moves. In the own examples there are 3,6 and 29 moves respectively, so the answers are Daenerys, Stannis and Daenerys. The third contributions are 5+8+2+10+4=29. Work is O(n).

## Optimized solutions

optimized Java implementation. Keep the same XOR of ((heap−1)/2) parity. Read from the existing standard input stream without an additional byte array, and write the fixed winner bytes through System.out.write followed by flush. This avoids String encoding while using the ordinary permitted standard stream; no FileDescriptor access is used. O(N) time and constant auxiliary space.

I/O storage is separate from the one-bit game state. Basic C++, Go and Java use bounded input buffers; basic Python retains all input tokens and basic Rust retains the input String, both O(I) for I input bytes. Optimized Python splits a block of at most B=65536 bytes, retaining its tokens and an unfinished token, O(B+T) parser storage for longest token T. Under these small contest limits one block may contain the entire input; the optimization does not imply that tokens are never materialized.

Optimized Python keeps the same move-count invariant: each heap contributes (a−1)//2, and XOR of its parity decides the winner. Its 65536-byte reader splits each current block into byte tokens and carries an unfinished last token between reads. It may read this entire small input in one block; it avoids retaining all parsed heap integers. For bounded heap sizes, arithmetic takes O(n) time and one bit of game state, with O(B+T) parser storage for block B and longest token T. The program flushes stdout before os._exit(0). Skipping interpreter finalization changes neither the invariant nor the asymptotic arithmetic; resource effects depend on the complete implementation and runtime. The readable version remains.

## Language notes

The 18 November 2026 comparison is historical, without ID/date cutoff. Current admission and markers use the shared [rating criteria](../../RATING_CRITERIA.md): top ten OR top 15% for every required metric and every family. Below 1024 KB compare time alone; otherwise compare both. With 1–10 exact-compiler rivals, ranks are replaced by reference min(3,count), allowing 15% regression and at least one displayed tick for time; take the larger time cap, not their sum. Exclude FOREIGN submissions below 0.015 s before counting/selecting compiler cohorts and comparing memory; floor only OUR time at 0.015 s. Prefer current compilers and record same-language historical fallback if there are no rivals.

Earlier PyPy comparison: optimized Python implementation: time place 33/50, memory place 1/50 in this comparable sample.

The paired Python receipts record lower time at higher memory. One favorable displayed tick does not establish a general repeatable speedup.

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
| [2068_games_optimized.py](2068_games_optimized.py) | Python 3.12 x64 | games | O(N) | AC | 0.078 s | 756 KB | 11338274 |
| [2068_games_optimized.java](2068_games_optimized.java) | Java 1.8 | games | O(N) time; O(1) space | AC | 0.093 s | 320 KB | 11338273 |
