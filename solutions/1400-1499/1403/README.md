# 1403. Scheduling deliveries for maximum reward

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

The semantic checker reads integer tokens: the count followed by exactly that many distinct IDs in 1..N. The j-th chosen order must have deadline at least j. Its total reward must equal the optimum, computed independently by the checker with reward-first latest-free-day scheduling. The count must occupy its own line. The second line may list any optimal schedule with flexible spacing between IDs.

## Examples

### Example 1

Input:

```
5
2 40
1 60
2 35
4 10
1 55
```

Output:

```
3
2 1 4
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

Go considers orders by nonincreasing reward. Maintain an optimal schedule that agrees with all previous greedy placements. If every day through the deadline is fixed, the current order cannot appear in this schedule. Otherwise take the latest free day through the deadline. If the order appears earlier, swap it with that day's occupant, who can also finish earlier. If it is absent, any occupant is still unprocessed and earns no more, so replacing it preserves optimality. An empty slot needs no displacement. This maintains agreement at every step. A predecessor array with path halving locates free days. Once a day is taken, its link points to the latest earlier free day. Removing idle days at output only advances deliveries.

Compared with the basic versions in the tables, the recorded runs show these differences. A single timing tick does not establish a repeatable speedup.

- **Go** — same time, less memory.
- **Rust** — less time, more memory.

## Language notes

All versions take O(N log N) time for scheduling and O(N) space for orders, the heap or schedule and the output. C++ streams the result. Java uses StreamTokenizer and StringBuilder. For I input bytes, Python uses O(N+I) peak space during parsing. Once conversion finishes, only the parsed integers remain for scheduling with heapq. Both Rust versions keep the input, token and order vectors and joined output in O(N+I) space. The Rust optimization changes decimal conversion while preserving the scheduling algorithm.

Go reserves ten bits each for a deadline capped at N and an ID, which fit because N ≤ 1000. Rust retains the heap-based selection and parses decimal input directly.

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
| [1403_dsu_greedy_optimized.go](1403_dsu_greedy_optimized.go) | Go 1.14 x64 | dsu, greedy | O(N log N) | AC | 0.031 s | 940 KB | 11344175 |
| [1403_greedy_optimized.rs](1403_greedy_optimized.rs) | Rust 1.75 x64 | greedy | O(N log N) | AC | 0.015 s | 276 KB | 11328547 |
