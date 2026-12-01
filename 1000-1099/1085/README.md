# 1085. The cheapest tram stop for a group of friends to meet

[Timus 1085](https://acm.timus.ru/problem.aspx?space=1&num=1085) · difficulty 629 · bfs, graphs

Original problem by Alexander Somov, from the Third Team Programming Contest for Schoolchildren of the Sverdlovsk Region, March 4, 2001.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

A city has `N` stops and `M` tram routes (`1 ≤ N, M ≤ 100`), each a list
of 2 to 100 stops. A ticket costs 4 and is good for one ride along one
route; every change of route needs a new ticket. Each of `K` friends
(`1 ≤ K ≤ 100`) starts at some stop with at most 1000 in money, and some
have a pass that makes every ride free. Find the stop where all friends
can meet, each paying for their own trip, with the smallest total cost
(the smallest such stop on ties), and print it with the cost, or `0` if
there is no such stop.

Time limit: 2 seconds. Memory limit: 64 MB.

## Input

`N` and `M`; `M` lines with the length of a route and its stops; `K`;
`K` lines with a friend's money, starting stop and 1 for a pass or 0.

Each friend has an integer money amount from 1 through 1000 inclusive.
All route stops and starting stops are numbered 1 through N.

## Output

The stop and the total cost, or `0`.

## Checking

The output is compared token by token; extra whitespace does not matter.

## Examples

### Example 1

Input:

```
5 2
3 1 2 3
3 3 4 5
3
8 1 0
4 5 0
1 2 1
```

Output:

```
3 8
```

## Solution

Without a pass, a trip costs 4 times the number of rides, and one ride
covers any part of a route, so what matters is the fewest rides from the
start to each stop.
A breadth-first search finds it: from a stop, every route through it that
has not been used yet is opened once, and all its unreached stops get one
ride more. Each route is opened at most once, so one search takes
`O(N + ΣL)`.

Run the search from every friend's stop. For each stop `t`, a friend
without a pass pays `4 · rides`, which must not exceed their money; a
friend with a pass pays nothing but still needs `t` to be reachable. Sum
the costs over the friends, mark the stops that someone cannot reach or
afford, and take the cheapest remaining stop with the smallest number.
`O(K · (N + ΣL))`.

The bases retain routes and stop-to-route incidence lists with O(ΣL)
entries, plus O(N+M) distances, queue, opened-route flags and accumulated
results, and at most O(K) friend records: O(N+M+ΣL+K) words in total.
Each BFS reuses or replaces its temporary arrays rather than storing all
K searches. Full retained input text/tokens add their own storage.
Optimized masks store N masks of N bits, O(N^2) bits, and O(N) scalar
state; with N<=100 each mask uses a bounded number of machine words.
Optimized Rust reserves fixed arrays for the maximum N.

Pitfalls:

- a pass makes the trip free but does not make an unreachable stop
  reachable;
- the friend's own stop costs nothing even if no route passes through it;
- a friend without a pass may have less money than one ticket, and then
  only their own stop is possible.

The answers were checked against Floyd–Warshall on the graph of stops
where two stops on a common route are one ride apart.

## Language notes

- All five languages keep for each stop the list of routes through it and
  mark the routes already opened in each search.

## Optimized solutions

Java represents stops reachable in one ride as bit masks and runs a single breadth-first search for each distinct starting stop (U in the table). At each start it uses the tightest budget of the paying friends. Submission 11317236 took 0.125 s and used 432 KB, versus 0.109 s and 1020 KB for the base.

Python builds the stop masks as it reads the routes and checks the tightest budgets first. Submission 11318373 took 0.078 s and used 760 KB.

**Timus submissions for the simple versions**

G++ 13.2 x64 №11321815 · Go 1.14 x64 №11321818 · Rust 1.75 x64 №11321820 · Java 1.8 №11322058 · Python 3.12 x64 №11322059.

Rust groups friends by starting stop and uses a 128-bit mask for each breadth-first search layer. Rust 1.75 x64, submission 11322390. Time 0.031 → 0.015 s, memory 232 → 216 KB.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|---|
| [1085_bfs.cpp](1085_bfs.cpp) | G++ 13.2 x64 | bfs | O(K · (N + ΣL)) | AC | 0.015 s | 204 KB | 11321815 |
| [1085_bfs.go](1085_bfs.go) | Go 1.14 x64 | bfs | O(K · (N + ΣL)) | AC | 0.031 s | 1376 KB | 11321818 |
| [1085_bfs.java](1085_bfs.java) | Java 1.8 | bfs | O(K · (N + ΣL)) | AC | 0.109 s | 1020 KB | 11322058 |
| [1085_bfs.py](1085_bfs.py) | Python 3.12 x64 | bfs | O(K · (N + ΣL)) | AC | 0.078 s | 780 KB | 11322059 |
| [1085_bfs.rs](1085_bfs.rs) | Rust 1.75 x64 | bfs | O(K · (N + ΣL)) | AC | 0.031 s | 232 KB | 11321820 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|---|
| [1085_bfs_optimized.java](1085_bfs_optimized.java) \* | Java 1.8 | bfs | O(ΣL + U N) | AC | 0.125 s | 432 KB | 11317236 |
| [1085_bfs_optimized.py](1085_bfs_optimized.py) | Python 3.12 x64 | bfs | O(ΣL + U N) | AC | 0.078 s | 760 KB | 11318373 |
| [1085_bfs_optimized.rs](1085_bfs_optimized.rs) | Rust 1.75 x64 | bfs | O(ΣL + U N) | AC | 0.015 s | 216 KB | 11322390 |

\* Optimized Java remains below its time target in the current cached
audit; its simple Java base already qualifies. Both unchanged Python
sources qualify by time rank alone because each uses less than 1 MiB.
Use the shared [rating criteria](../../RATING_CRITERIA.md); lower memory
alone does not qualify the marked Java source.
