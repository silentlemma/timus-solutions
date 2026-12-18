# 1826. Minefield

[Timus 1826](https://acm.timus.ru/problem.aspx?space=1&num=1826) · difficulty 309 · greedy

Original problem by Dmitry Teryaev, from the XII USU Open Personal Contest, March 19, 2011.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

A squad of n crosses a minefield with a single mine detector: two cross
together, then one brings the detector back, and so on. Each soldier
has a crossing time, and a pair moves at the speed of the slower one.
Find the least total time for the whole squad to cross.

Time limit: 0.5 seconds. Memory limit: 64 MB.

## Input

n (2 ≤ n ≤ 100), then n crossing times, positive integers up to 600.

## Output

The least total time.

## Checking

Repository tests compare the output tokens exactly; whitespace between tokens is insignificant.

## Examples

### Example 1

Input:

```
5
4
1
7
2
9
```

Output:

```
21
```

## Solution

This is the bridge-and-torch puzzle. Sort the times a ≤ b ≤ … ≤ y ≤ z.
While more than three soldiers wait, send the two slowest across in
one of two ways and keep the cheaper:

- the fastest escorts each of them: z + a + y + a = 2a + y + z;
- the two fastest cross, a returns, the two slowest cross together, b
  returns: b + a + z + b = a + 2b + z.

Either way the two fastest are back at the start and two fewer remain.
Three soldiers take a + b + c (a escorts both), two take the slower
time. An exchange argument shows that some optimal plan always moves
the two slowest this way. The algorithm takes `O(n log n)` time, but the
Python implementation takes `O(n^2)` because each `times[:-2]` copies the
remaining list. Peak space is `O(n)` in all five implementations.

In the own example, sorted times are 1,2,4,7,9. Moving 7 and 9 together costs 1+2·2+9=14, versus 2·1+7+9=18 when escorting separately. The remaining three take 1+2+4=7: total 21.

Pitfalls:

- always escorting with the fastest is not optimal: 2,3,11,20 takes 38 that way, versus the optimum 31;
- always pairing the slow ones is not optimal either when the second
  fastest is slow;
- the choice is made again in every round;
- Python list slicing copies elements: test 07 has n = 100 and copies
  98 + 96 + … + 2 = 2450 elements, so sorting does not dominate its runtime.

The current validation checks the actual Python program against an exact state-graph Dijkstra oracle on all 325 nondecreasing groups of 2–7 times drawn from 1–4, plus 200 seeded random groups. States record which people crossed and where the detector is; forward moves choose any two people and return moves one. Large fixture answers are also checked by enumerating the possible number of paired slow groups; this algebraic check is not a full 100-person state search.

## Optimized solutions

`1826_greedy_optimized.java`. Java retains the algorithm and its data structures described for the simple version. A fixed byte buffer and FastInput replace Scanner and its regular-expression and locale machinery. Integer tokens are parsed directly; strings still use UTF-8 decoding when requested, and decimal tokens retain explicit numeric conversion. Lookahead keeps a token only when needed. The output algorithm is unchanged. This removes general-purpose parsing overhead; the table describes algorithmic work, with input scanning linear in the number of bytes and a bounded input buffer.

Compared with `1826_greedy.java`: time 0.109 s → 0.078 s; memory 1764 KB → 516 KB.

Go and Rust sort the crossing times in fixed-size arrays and remove the two slowest soldiers per step. With fastest times a, b and slowest remaining times y, z, add z + min(2a+y, a+2b). Finish with b for two soldiers or a+b+c for three. Both store input times in 16 bits. Go uses in-place heap sort; Rust accumulates the total in 32 bits. Both versions use fixed byte buffers for input and decimal output. Go accesses standard handles directly, and Rust uses the C runtime.

The teaching C++ and Python files already provide qualifying coverage without duplicate copies. Teaching Java is retained for clarity but fails the memory target; compact Java covers that family. The historical compact Go/Rust alternatives remain alongside the simple versions. No retained simple source is marked as an optimization target.

## Language notes

Use the common [rating criteria](../../RATING_CRITERIA.md): ordinary top ten OR top 15%, considering only time below 1024 KB. With 1–10 foreign submissions on the exact compiler, the prescribed first/second/third reference replaces ranks; allow the larger of 15% extra time and one displayed tick. Memory, if relevant, has only the 15% allowance. Foreign times below 0.015 s are excluded before choosing cohorts; our shorter times are floored. First place in every family and separate 30% improvement admission are obsolete.

The saved C++ cohort has 41 eligible current rivals; teaching time is 1/42 and 176 KB means time alone. Java has 27 current rivals: teaching time 10/28 passes the top-ten time test, but memory 20/28 at 1764 KB fails. Compact Java time 1/28 at 516 KB passes time alone (its displayed memory rank is 5/28).

Python has nine exact CPython 3.12 rivals. The third reference 10693329 has 0.078 s/540 KB, so the effective time limit is max(0.08970,0.093)=0.093 s. Teaching CPython at 0.078 s/400 KB qualifies; the small-cohort rule, not a claim of both metrics passing ordinary ranks, is the basis. Its O(n²) slicing is retained for simplicity at n≤100.

Go has no current foreign entries and falls back to two Go 1.3 entries: teaching time 1/3, memory 2/3 at 1096 KB passes both; compact time 1/3 at 284 KB needs time alone. Rust falls back to one Rust 1.58 rival: both time ranks are 1/2 and memory is below 1024 KB. Small fallback cohorts do not trigger the exact-compiler reference override.

Selected Go runs tie at 0.031 s while memory changes 1096→284 KB. Rust changes 0.015 s/236 KB→0.031 s/52 KB: smaller memory, slower displayed time. These pairs do not establish every alternative as faster. Java's direct integer path uses the 1024-byte buffer; unused string/decimal/lookahead helpers do not run. Ordinary bounded-format input has I=O(n); Python and teaching Rust additionally retain whole-input data, O(I), while compact Go/Rust use fixed 100-element arrays and fixed buffers. All Accepted bindings and table measurements are unchanged.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1826_greedy.cpp](1826_greedy.cpp) | G++ 13.2 x64 | greedy | O(n log n) | AC | 0.015 s | 176 KB | 11325582 |
| [1826_greedy.go](1826_greedy.go) | Go 1.14 x64 | greedy | O(n log n) | AC | 0.031 s | 1096 KB | 11290377 |
| [1826_greedy.java](1826_greedy.java) | Java 1.8 | greedy | O(n log n) | AC | 0.109 s | 1764 KB | 11290382 |
| [1826_greedy.py](1826_greedy.py) | Python 3.12 x64 | greedy | O(n^2) | AC | 0.078 s | 400 KB | 11325595 |
| [1826_greedy.rs](1826_greedy.rs) | Rust 1.75 x64 | greedy | O(n log n) | AC | 0.015 s | 236 KB | 11325608 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1826_greedy_optimized.go](1826_greedy_optimized.go) | Go 1.14 x64 | greedy | O(n log n) | AC | 0.031 s | 284 KB | 11311235 |
| [1826_greedy_optimized.rs](1826_greedy_optimized.rs) | Rust 1.75 x64 | greedy | O(n log n) | AC | 0.031 s | 52 KB | 11311229 |
| [1826_greedy_optimized.java](1826_greedy_optimized.java) | Java 1.8 | greedy | O(n log n) | AC | 0.078 s | 516 KB | 11324789 |
