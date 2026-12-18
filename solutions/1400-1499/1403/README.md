# 1403. Courier

[Timus 1403](https://acm.timus.ru/problem.aspx?space=1&num=1403) · difficulty 349 · greedy

Original problem by Nikita Rybak, from the Twelfth Team Programming Championship for Schoolchildren of the Sverdlovsk Region, October 15, 2005.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

N ≤ 1000 orders each take one day to deliver and have a deadline and a
reward; a late order earns nothing and must not be delivered. Choose the
orders and their order of delivery for the largest total reward.

Time limit: 1 second. Memory limit: 64 MB.

## Input

N (1 ≤ N ≤ 1000), then the integer deadline and reward of every order,
both in 1..100000.

## Output

Print the number of delivered orders on the first line, then their IDs in delivery order on the second line. IDs are 1..N in input order. Deliver one order per day starting on day 1; no chosen order may be late. Any schedule with maximum total reward is accepted.

## Checking

The semantic checker reads integer tokens: the count followed by exactly that many distinct IDs in 1..N. The j-th chosen order must have deadline at least j. Its total reward must equal the optimum, computed independently by the checker with reward-first latest-free-day scheduling. Alternate optimal schedules and token whitespace are accepted.

## Examples

### Example 1

Input:

```
4
1 17
5 15
2 10
2 11
```

Output:

```
3
1 4 2
```

## Solution

A set of orders can be delivered in time exactly when, sorted by
deadline, the k-th of them is due on day k or later. So go through the
orders by deadline and keep the chosen ones in a min-heap by reward:
add each order, and when the heap holds more orders than its deadline
allows, drop the cheapest one. Every step keeps the best feasible set
of the orders seen so far, because only the smallest reward ever has to
make room. The kept orders, sorted by deadline, are the plan.
`O(N log N)`.

Pitfalls:

- deadlines can be much larger than N, up to 100000; do not index an
  N-element day array directly by the deadline (test 06);
- with all orders due on the first day only the largest reward is
  delivered (test 07).

The answers were compared with a search over all subsets on 1000 random
small cases. The tests are judged by a checker that finds the best total
another way, placing the most rewarding orders on the latest free days.

## Optimized solutions

Go visits orders by decreasing reward and places each on the latest free day at or before its deadline. If an optimal schedule used an earlier day for that order, any order displaced from the later day can take the earlier one. If it omitted the current order, the current order can replace the occupant without lowering the reward. A predecessor array with path compression finds the free day and redirects it to its predecessor once occupied.

The fast set reuses the qualifying simple C++, Java and Python sources and uses separate optimized Go and Rust files. Simple Rust is retained for teaching: its 0.046 s exceeds the one-rival effective time limit of 0.031 s. Optimized Rust #11328547 at 0.015 s / 276 KB passes. No identical source copies are needed.

### Accepted source update

The entries below use the shared [rating criteria](../../RATING_CRITERIA.md) and exact-source Accepted evidence. Earlier performance discussions describe historical runs and snapshots, not a separate current admission rule. Meaningful simple versions and earlier distinct implementations remain available.

`1403_greedy_optimized.rs`. Retain the archived algorithm and its integer types. Convert decimal integer tokens directly instead of calling the general string parser; negative values are accumulated with their sign so the minimum signed value remains representable. Existing input storage and algorithmic bounds are unchanged.

Accepted #11328547 (Rust 1.75 x64): **0.015 s / 276 KB**. Archived comparison: `1403_greedy.rs` (Rust 1.75 x64) — 0.046 s / 268 KB (#11286037).

## Language notes

All variants take O(N log N) time and O(N) auxiliary order, heap/schedule and output storage; read-all Python/Rust additionally retain I input bytes, giving O(N+I) total storage. C++ streams numeric output, Java uses StreamTokenizer and a StringBuilder, Python uses heapq and full token input, and both Rust variants retain input plus token/order vectors and joined output; optimized Rust changes decimal conversion, not scheduling.

Optimized Go clamps deadlines to N and packs reward, deadline and 1-based ID into a 64-bit int: the latter two fields use 10 bits each (N≤1000). Two uint16 arrays hold predecessor links and assigned IDs. Integer sorting replaces order objects and the general heap; buffered scanning/output and reusable decimal storage avoid full joined output. Its paired Accepted is 0.031 s / 936 KB versus simple 0.031 s / 1348 KB: unchanged observed time, 30.56% less memory. This is a historical measurement, not a separate admission rule.

Under the shared [criteria](../../RATING_CRITERIA.md), memory is ignored only strictly below 1024 KB. Cached C++ time 1/58, Java time 5/26 and memory 10/26, and Python time 2/19 pass. Go has one exact rival: optimized 936 KB is time-only and passes 0.046 s; simple 1348 KB fails the 1269.60 KB memory limit. Rust is time-only: optimized 0.015 s passes 0.031 s, simple 0.046 s fails. Exclude rival times below 0.015 s and floor only our times; there is no separate first-place or improvement exception.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1403_greedy.cpp](1403_greedy.cpp) | G++ 13.2 x64 | greedy | O(N log N) | AC | 0.015 s | 228 KB | 11286033 |
| [1403_greedy.go](1403_greedy.go) | Go 1.14 x64 | greedy | O(N log N) | AC | 0.031 s | 1348 KB | 11286034 |
| [1403_greedy.java](1403_greedy.java) | Java 1.8 | greedy | O(N log N) | AC | 0.140 s | 2860 KB | 11286036 |
| [1403_greedy.py](1403_greedy.py) | Python 3.12 x64 | greedy | O(N log N) | AC | 0.078 s | 812 KB | 11286035 |
| [1403_greedy.rs](1403_greedy.rs) | Rust 1.75 x64 | greedy | O(N log N) | AC | 0.046 s | 268 KB | 11286037 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1403_dsu_greedy.go](1403_dsu_greedy.go) | Go 1.14 x64 | dsu, greedy | O(N log N) | AC | 0.031 s | 936 KB | 11310421 |
| [1403_greedy_optimized.rs](1403_greedy_optimized.rs) | Rust 1.75 x64 | greedy | O(N log N) | AC | 0.015 s | 276 KB | 11328547 |
