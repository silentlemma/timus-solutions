# 1134. Checking whether numbers read from cards showing k − 1 and k are possible

[Timus 1134](https://acm.timus.ru/problem.aspx?space=1&num=1134) · difficulty 197 · greedy

Original problem from the Central Russia regional quarterfinal, Rybinsk, October 17–18, 2001.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

There are `2 ≤ n ≤ 1000` cards; card `k` shows `k − 1` on one side and `k` on
the other. A child took `1 ≤ m ≤ n` different cards in some order and read
one side of each. Given the `m` numbers read, decide whether they could
have come from some choice of cards and sides.

Time limit: 1 second. Memory limit: 64 MB.

## Input

Integers n and m with 2 <= n <= 1000 and 1 <= m <= n, followed by
m integers in [0,n]. The first line contains n,m; the second the
readings in their original order.

## Output

`YES` if the readings are possible, otherwise `NO`.

## Checking

Compare output tokens; extra whitespace does not matter.

## Examples

### Example 1

Input:

```
5 4
2 0 1 2
```

Output:

```
NO
```

## Solution

The question is whether every reading can get its own card. The number
`x` appears on cards `x` and `x + 1` (only card 1 for `0`, only card `n`
for `n`), so each reading may use one of two neighbouring cards. Count
the readings of each number and go up from `0`. Readings of `x` first take
card `x`, then card `x + 1`. Taking the lower card first is safe: card
`x` shows only `x − 1` and `x`, and all readings of `x − 1` are already
placed, so nothing later can use it. If some reading of `x` finds both of
its cards taken, no assignment exists. `O(n + m)`.

Pitfalls:

- `0` and `n` each appear on one card only;
- the same number may be read several times, at most twice for a
  possible answer;
- the readings come in arbitrary order; only their counts matter.

The answers were compared with Kuhn's bipartite matching on every test
and on 400 random cases.

## Optimized solutions

`1134_greedy_optimized.rs`. Retain the same ascending greedy assignment to cards x then x+1. Counts fit one byte because any third reading of the same value is already impossible; reject it immediately. Replace the whole used-card boolean array by one flag recording whether the preceding step occupied the current card. Stream m readings rather than retaining input tokens. Time O(n+m), storage O(n), with exact boundary handling for values 0 and n.

Compared with `1134_greedy.rs`: time 0.015 s → 0.015 s; memory 204 KB → 72 KB.

The lower-card-first greedy assignment is unchanged. A byte count for each card value replaces separate frequency and used-card arrays; a single occupancy state carries the boundary between adjacent choices. Process demands in value order and always consume the smallest still possible card, leaving larger cards for later demands. The sentinel removes endpoint branches. The chosen Python interpreter and the measured storage reduction are stated in the tables.

- `1134_greedy_optimized.py`: 0.140 s / 288 KB; base `1134_greedy.py`: 0.078 s / 492 KB; relative change: time +79.5%, memory -41.5%.

## Language notes

The 18 November 2026 notes describe a historical snapshot. Current
comparisons discard rival times below 0.015 s before cohort selection,
while our own smaller times are floored only for comparison. Paired
Accepted measurements remain raw. Use the shared current policy.

`1134_greedy_optimized.rs`: the current exact-source cache has eligible
rivals and confirms ordinary time-rank admission below 1 MiB; lower
memory is a measurement, not an improvement-based exemption. All
five simple sources qualify (Go compares both small-cohort metrics;
Python uses the small-cohort time reference; C++/Java/Rust use ordinary
time ranks). The separate PyPy version fails its time reference and
retains its optimized star. Reuse the qualifying CPython base; keep
teaching versions unstarred.

Current admission uses the shared [rating criteria](../../RATING_CRITERIA.md):
ordinary top-ten/top-15% comparisons or the exact-compiler small-cohort
reference when applicable, with time only below 1 MiB. A 30% gain and a
separate first-place language target are not admission criteria. Keep
meaningful teaching versions without optimization-target stars.

## Solutions

The simple table includes the preferred teaching sources and preserved Accepted alternatives. The language notes identify the preferred base for each family.

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1134_greedy.cpp](1134_greedy.cpp) | G++ 13.2 x64 | greedy | O(n + m) | AC | 0.015 s | 192 KB | 11279396 |
| [1134_greedy.go](1134_greedy.go) | Go 1.14 x64 | greedy | O(n + m) | AC | 0.031 s | 1104 KB | 11279398 |
| [1134_greedy.java](1134_greedy.java) | Java 1.8 | greedy | O(n + m) | AC | 0.078 s | 432 KB | 11279401 |
| [1134_greedy.py](1134_greedy.py) | Python 3.12 x64 | greedy | O(n + m) | AC | 0.078 s | 492 KB | 11279399 |
| [1134_greedy.rs](1134_greedy.rs) | Rust 1.75 x64 | greedy | O(n + m) | AC | 0.015 s | 204 KB | 11279402 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1134_greedy_optimized.py](1134_greedy_optimized.py) \* | PyPy 3.10 x64 | greedy | O(N+M) | AC | 0.140 s | 288 KB | 11309377 |
| [1134_greedy_optimized.rs](1134_greedy_optimized.rs) | Rust 1.75 x64 | greedy | O(n+m) time; O(n) space | AC | 0.015 s | 72 KB | 11325514 |

\* Accepted; the rating target is not yet met. This version may be optimized further.
