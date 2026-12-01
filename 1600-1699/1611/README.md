# 1611. Decimation

[Timus 1611](https://acm.timus.ru/problem.aspx?space=1&num=1611) · difficulty 698 · dp

Original problem by Alexander Ipatov (idea by Stanislav Vasiliev), from the Twelfth Ural Championship in Sports Programming, March 29, 2008.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

n ≤ 10000 conductors stand in a line, each good (`1`) or bad (`0`); every
person whose place is a multiple of 10 is fined. Up to k ≤ 50 friends
of the conductors can be put into the line anywhere before the fines.
Minimise the number of fined friends plus fined good conductors, and
print it with the places of the friends in the new line. Any best line
is accepted.

Time limit: 0.5 seconds. Memory limit: 64 MB.

## Input

The first line contains integers n and k, 1 ≤ n ≤ 10000 and 0 ≤ k ≤ 50. The second line contains exactly n symbols 0/1: symbol i describes conductor i in the original line, with 1 meaning good. Original positions and final positions start at 1. Inserting friends preserves the relative order of all original conductors.

## Output

Print the minimum total of fined friends plus fined good conductors on the first line. On the second line print m, 0 ≤ m ≤ k, followed by m distinct integer positions in 1..n+m occupied by friends in the final line. These are final positions, not original conductor IDs. All remaining positions contain the original conductors in order; fines at positions divisible by 10 count only for friends or good conductors. Any placement attaining the minimum is valid, and using fewer than k friends is allowed.

## Checking

The local checker tokenizes whitespace, parses the reported total, m and the m friend positions, and compares the total with the first integer of the reference output. It requires 0 ≤ m ≤ k, exactly m positions, all distinct and within 1..n+m. It reconstructs the entire final line, fills other positions with original conductors in order, and recomputes counted fines at every tenth position. That recomputed total must equal the printed optimum. Position-list order and whitespace layout do not matter; the reference placement itself is ignored. Missing/extra tokens, duplicate or out-of-range positions, excess friends, wrong optimum or a placement with a different fine total are rejected. The expected first integer supplies optimality; the checker does not independently optimize.

## Examples

### Example 1

Input:

```
11 2
11111111011
```

Output:

```
0
1 1
```

### Example 2

Input:

```
9 1
111111111
```

Output:

```
0
0
```

## Solution

Build the new line from the front. After i conductors and j friends the
next person stands at place i + j + 1, whoever it is. So cost[i][j], the
least number of fines so far, has two moves: a friend steps in and is
fined when that place is a multiple of 10, or conductor i + 1 steps in
and adds a fine only if good and on such a place. Friends after the last conductor cannot reduce earlier fines, so an
optimal line without them always exists. The answer is
the best cost[n][j] over j ≤ k, and walking the table back gives the
places of the friends: `O(n·(k + 1))`.

The tests use a checker that rebuilds the line from the printed places
and counts its fines. The numbers were checked against trying every set
of friend places on short lines.

Pitfalls:

- a friend shifts every conductor behind it by one place, so one friend
  in front can save all good conductors at once (test 05), and a second
  friend may only add a fine;
- friends themselves are fined on tenth places, and the longer line can
  reach a new tenth place (test 08);
- the answer is not unique: in the first example one friend at final position 1 or 2 shifts the bad conductor to position 10 and gives zero counted fines.

## Optimized solutions

Update the dynamic program only at positions divisible by ten, where a fine can occur. A monotone queue selects the cheapest previous state among feasible friend counts, and one byte per state records how to reconstruct the lineup.

Python submission 11317970 took 0.093 s and used 848 KB. The simple version took 0.375 s and used 13328 KB.

Go submission 11317975 took 0.015 s and used 1248 KB. The simple version took 0.031 s and used 6184 KB.

Java submission 11317985 took 0.093 s and used 660 KB. The simple version took 0.125 s and used 2792 KB.

**Timus submissions for the simple versions**

G++ 13.2 x64 №11321890 · Go 1.14 x64 №11322096 · Rust 1.75 x64 №11321891 · Java 1.8 №11322098 · Python 3.12 x64 №11322099.

The packed version keeps one row of costs and one bit per state to reconstruct the placement. Rust 1.75 x64, submission 11322342. Time 0.046 → 0.046 s, memory 4520 → 224 KB.

The packed version keeps one row of costs and one bit per state to reconstruct the placement. G++ 13.2 x64, submission 11322343. Time 0.015 → 0.015 s, memory 2412 → 204 KB.

## Language notes

The five teaching files store the full (n+1)×(k+1) cost table: O(n(k+1)) numeric cells plus O(n+k) input/reconstruction storage. Their O(n(k+1)) time includes k=0. Java/Python have per-row/object overhead; teaching Rust uses usize cells, unlike the optimized u16 costs. All teaching versions remain for clarity. Current cached C++, Go, Python and Rust teaching programs already qualify; optimized versions qualify in all five families and supply Java coverage. Apply the shared rating policy, comparing only time for memory strictly below 1024 KB. All Accepted IDs, compiler/time/memory pairs and source bytes are unchanged.

For Go/Java/Python block DP let B=⌊(n+k)/10⌋. Two rows and a monotone window use O(k+1) numeric storage; B(k+1) predecessor bytes plus row/container overhead and O(n+k) input/output give O(n+k+B(k+1)) storage. Including input and reconstruction, time is O(n+k+B(k+1)), bounded by the O((n+k)(k+1)) table entry. For a block ending in a friend, the previous friend count lies in [j−10,j−1] and adds one fine; for a conductor it lies in [j−9,j] and adds its good bit. Each deque entry enters/leaves once. A byte stores 2·parent+flag ≤ 101 for k≤50, including Java’s signed byte range. A final tail of fewer than ten remaining conductors adds no fine; n<10 allows the zero-friend zero-fine solution.

Packed C++/Rust keep k+1 u16 costs and one u64 predecessor mask per conductor row: one useful bit per friend-count state, with bits 1..50 fitting one word. The total fine count is at most ⌊(n+k)/10⌋≤1005, fitting u16. Rust allocates n+1 masks, so numeric storage is O(n+k) fixed-size words plus retained input of length I. C++ instead reserves fixed maximum arrays: 10001 characters, 10001 u64 masks, 51 u16 costs and 50 integer positions, even on small inputs. Their time remains O(n(k+1)); packing saves representation space rather than changing transitions. Python and teaching/packed Rust retain whole input; raw text can add O(I) storage. Friends after the last conductor cannot reduce earlier fines, so an optimum without them always exists, although the checker accepts any valid optimal placement.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|---|
| [1611_dp.cpp](1611_dp.cpp) | G++ 13.2 x64 | dp | O(n·(k + 1)) | AC | 0.015 s | 2412 KB | 11321890 |
| [1611_dp.go](1611_dp.go) | Go 1.14 x64 | dp | O(n·(k + 1)) | AC | 0.031 s | 6184 KB | 11322096 |
| [1611_dp.java](1611_dp.java) | Java 1.8 | dp | O(n·(k + 1)) | AC | 0.125 s | 2792 KB | 11322098 |
| [1611_dp.py](1611_dp.py) | Python 3.12 x64 | dp | O(n·(k + 1)) | AC | 0.375 s | 13328 KB | 11322099 |
| [1611_dp.rs](1611_dp.rs) | Rust 1.75 x64 | dp | O(n·(k + 1)) | AC | 0.046 s | 4520 KB | 11321891 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|---|
| [1611_dp_optimized.py](1611_dp_optimized.py) | Python 3.12 x64 | dp | O((n + k)·(k + 1)) | AC | 0.093 s | 848 KB | 11317970 |
| [1611_dp_optimized.go](1611_dp_optimized.go) | Go 1.14 x64 | dp | O((n + k)·(k + 1)) | AC | 0.015 s | 1248 KB | 11317975 |
| [1611_dp_optimized.java](1611_dp_optimized.java) | Java 1.8 | dp | O((n + k)·(k + 1)) | AC | 0.093 s | 660 KB | 11317985 |
| [1611_dp_optimized.rs](1611_dp_optimized.rs) | Rust 1.75 x64 | dp | O(n·(k + 1)) | AC | 0.046 s | 224 KB | 11322342 |
| [1611_dp_optimized.cpp](1611_dp_optimized.cpp) | G++ 13.2 x64 | dp | O(n·(k + 1)) | AC | 0.015 s | 204 KB | 11322343 |
