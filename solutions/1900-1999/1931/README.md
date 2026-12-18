# 1931. Who Participates in the Most Comparisons?

[Timus 1931](https://acm.timus.ru/problem.aspx?space=1&num=1931) · difficulty 169 · simulation

Original problem from Open Ural FU Championship 2012 | by Olga Soboleva.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

People stand in a fixed order with distinct positive scores. Initially
person 1 is the incumbent. Compare each later person with the incumbent;
replace the incumbent exactly when the newcomer has a smaller score.
Both people participate in that comparison, including when it replaces
the incumbent. Output a person who participates in the most comparisons.
Any tied maximum is valid. Limits: 1 second, 64 MB.

## Input

First n, 1≤n≤100000. Then n pairwise distinct integers a1..an,
1≤ai≤1000000000. Identifiers 1..n follow the input order.

## Output

One identifier with a maximum comparison count. For n=1 output 1,
since the only person has zero comparisons.

## Checking

Any valid answer: checker.py requires exactly one integer in 1..n,
literally simulates the process with a separate counter per person,
and verifies that the selected counter is maximal. The stored index
is only one of them; any other tied winner is accepted.

## Examples

```
7
9 12 8 11 10 7 13
```

```
3
```

## Solution

Keep the current incumbent's score, index and comparison count, plus
the largest count and its index seen so far. Initially the current count
is zero. At each newcomer, first increment the OLD incumbent's count
and update the best result if that count is larger. Only then compare
scores. If the newcomer is smaller, replace the incumbent and set the
new count to 1: the newcomer has already taken part in this comparison.
If the incumbent stays, the newcomer's entire lifetime count is 1.

The incumbent is always the minimum-score person in the processed prefix,
and the current counter tracks every comparison during that person's
incumbency, including the incoming and outgoing ones where applicable.
An unselected newcomer cannot beat the recorded maximum: its sole
comparison is paired with an incumbent whose just-incremented count
is already at least 1. The same argument covers a new incumbent's initial
count. Every later increase happens while that person is incumbent and
is explicitly tested. Replaced people never return, so their totals stay
fixed. Induction therefore makes the recorded result a global maximum.
The initial answer 1 also handles the no-comparison case.

O(n) time and O(1) working counters. These programs buffer the input
as a vector, array or token storage, so total space is O(n).

The person with the smallest score need not be the most compared.
Count the outgoing incumbent's losing comparison BEFORE replacement.
The new incumbent starts at 1, not 0. Return an identifier, not the count.
Do not reject a different answer merely because the maximum is tied.
For example, [3,2,1,4] allows either 2 or 3.

## Optimized solutions

C++/Go/Python streaming versions apply the same incumbent invariant while reading each score, rather than retaining all scores or all input tokens. C++ and Go parse from refillable 4 KB buffers; Python splits chunks while carrying only an unfinished token across refills. Each still takes O(I+n) complete time, where I is input size, and O(1) bounded working storage including its input buffer. Endpoints of tokens can cross a refill without loss.

C++ keeps the recorded basic time with less memory; Go and Python improve both paired measurements. The slower streaming Rust adapter adds no different simulation algorithm and is preserved privately with its full comments and exact receipt, since readable Rust already qualifies. All five readable sources remain. Java already provides qualifying basic coverage and needs no duplicate optimized file.

## Language notes

All five families have source-matched qualifying coverage under the shared [rating criteria](../../RATING_CRITERIA.md), with memory ignored only strictly below 1024 KB. Every table row uses time and memory from one actual Accepted. No pregenerated sequence is used.

Scores fit signed 32-bit integers, and each person participates at most n−1≤99999 times. No score arithmetic beyond comparisons is required. Readable C++/Go/Java retain O(n) values; Python/Rust retain O(I+n) input storage, while their simulation uses only O(1) counters. Complete input processing is O(I+n). Java StreamTokenizer represents all permitted integers exactly. The checker deliberately uses separate per-person counters, independent of the submitted constant-state invariant.

In the own example, person 1 has two comparisons, person 3 has four (including the incoming win and outgoing loss), and person 6 has two. Person 3 is the unique winner. `tests/test_counts.py` checks every permutation of up to seven ranks against literal counters, validates every small stored answer and verifies tied/invalid checker outputs. Full task suites include maximum count and large distinct scores.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1931_simulation.cpp](1931_simulation.cpp) | G++ 13.2 x64 | simulation | O(n) | AC | 0.015 s | 812 KB | 11291700 |
| [1931_simulation.go](1931_simulation.go) | Go 1.14 x64 | simulation | O(n) | AC | 0.093 s | 3468 KB | 11291704 |
| [1931_simulation.java](1931_simulation.java) | Java 1.8 | simulation | O(n) | AC | 0.093 s | 840 KB | 11307245 |
| [1931_simulation.py](1931_simulation.py) | Python 3.12 x64 | simulation | O(n) | AC | 0.125 s | 8392 KB | 11291708 |
| [1931_simulation.rs](1931_simulation.rs) | Rust 1.75 x64 | simulation | O(n) | AC | 0.015 s | 2136 KB | 11291717 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1931_simulation_optimized.cpp](1931_simulation_optimized.cpp) | G++ 13.2 x64 | simulation | O(n) | AC | 0.015 s | 88 KB | 11341173 |
| [1931_simulation_optimized.go](1931_simulation_optimized.go) | Go 1.14 x64 | simulation | O(n) | AC | 0.015 s | 1000 KB | 11341175 |
| [1931_simulation_optimized.py](1931_simulation_optimized.py) | Python 3.12 x64 | simulation | O(n) | AC | 0.109 s | 452 KB | 11307249 |
