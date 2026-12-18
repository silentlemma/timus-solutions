# 1424. Minibus

[Timus 1424](https://acm.timus.ru/problem.aspx?space=1&num=1424) · difficulty 697 · greedy

Original problem by Dmitry Kovalioff, Ilya Grebnov and Nikita Rybak (idea by Sergey Sofronov), from Timus Top Coders: First Challenge.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

A minibus with M seats (M ≤ 1000) drives once from stop 1 to stop N
(N ≤ 100 000). K people (K ≤ 50 000) want to ride, person i from stop
S[i] to stop F[i], each paying P whatever the distance. The driver may
refuse anyone. Print the largest profit and the numbers of the people
to take, in any order; any best set will do.

Time limit: 1 second. Memory limit: 64 MB.

## Input

First line: N (2≤N≤100000), M (1≤M≤1000), K (0≤K≤50000), P (1≤P≤10000). The next K lines give S[i],F[i] with 1≤S[i]<F[i]≤N; passenger IDs are 1..K in input order.

## Output

The profit, then the people to take.

## Checking

The semantic checker requires maximum profit equal to the reference, followed by distinct passenger IDs in 1..K. Their count times P must equal that profit, and their half-open trips [S,F) must never exceed M seats on any segment. Any optimal set and any ID order are accepted; whitespace differences are ignored.

## Examples

### Example 1

Input:

```
6 2 6 9
1 4
2 6
1 5
2 3
4 6
3 6
```

Output:

```
36
1 5 6 4
```

## Solution

Every passenger pays the same, so the task is to take as many people as
possible with at most M on board at once; a seat left at a stop can be
taken at that same stop. Go through the stops in order. At each stop
the people whose trips end there leave, everybody waiting there gets
on, and while more than M are on board the one going farthest is
refused, as if never taken.

Refusing the farthest rider is safe: among the people on board after a
stop, any best plan must leave out at least as many of them as the
excess, and swapping the farther trip it kept for a refused shorter one
never makes a later stop fuller, since the shorter trip ends first. A
max-heap by end stop finds the farthest rider, and counts of taken
riders per end stop keep the number on board. `O(N + K log K)`.

Pitfalls:

- trips are half-open: whoever leaves at a stop frees the seat for
  someone boarding there (test 05);
- with no people at all the answer is 0 and an empty list (test 02);
- several people may want the very same trip (tests 04, gen3).

## Optimized solutions

The flat C++ uses destination-ordered greedy seat assignment. upper_bound finds the latest available seat; an accepted request removes its old endpoint with memmove and appends the new maximum endpoint. Worst-case time is O(N+M+KM), space O(N+M+K) plus fixed I/O buffers. Recorded Accepted pairs are 0.015 s / 920 KB for #11326980 and 0.078 s / 1032 KB for the retained multiset version #11317526. These runs do not isolate a timing gain caused by contiguous shifts. The tree version inserts M initial seat endpoints, so its full bound is O(N+(M+K) log(M+1)), including initialization and M=1.

Exact-source Accepted #11326980: 0.015 s / 920 KB. Saved G++ 13.2 comparison, 2026-11-20: time rank 1/43, memory rank 3/43.

Process trips by increasing destination. Assign each to the seat whose last trip finished latest among the seats free at its start.

Group trips by start stop in compact arrays. A single heap key stores both destination and passenger number, so the farthest active trip can be removed when seats run out.

**Timus submissions for the optimized versions**

`1424_sorting_greedy_optimized.cpp` (G++ 13.2 x64) №11326980 · `1424_sorting_greedy.cpp` (G++ 13.2 x64) №11317526 · `1424_greedy_optimized.go` (Go 1.14 x64) №11317540 · `1424_greedy_optimized.java` (Java 1.8) №11317543 · `1424_greedy_optimized.py` (Python 3.12 x64) №11317528 · `1424_greedy_optimized.rs` (Rust 1.75 x64) №11317532.

**Timus submissions for the simple versions**

G++ 13.2 x64 №11322134 · Go 1.14 x64 №11322135 · Java 1.8 №11322136 · Python 3.12 x64 №11322137 · Rust 1.75 x64 №11322139.

## Language notes

The simple start-stop sweep stores departure buckets, destination counts, chosen flags and a heap that may retain completed trips: O(N+K) auxiliary storage, not merely O(M). Full-input/output variants additionally retain their bytes. Java simple uses StreamTokenizer, lists of boxed passenger IDs and PriorityQueue<Integer>; its optimized version uses direct byte input, char head/link/count arrays and packed Long heap keys. Optimized Go/Rust/Python likewise use compact 16-bit head/link/count fields, 32-bit destinations and packed destination/ID keys, replacing per-stop nested lists. Python uses array/bytearray and bounded input/output batches; Rust uses BufRead/BufWriter. Heap work remains O(N+K log(K+1)).

The C++ alternatives group by destination and retain O(N+K+M) trip/seat storage. The multiset pays M initial insertions, O(M log(M+1)), while the flat array initializes M zeros in O(M). Both preserve half-open seat reuse at the same stop; their raw measurements are observations, not a causal benchmark.

Shared [criteria](../../RATING_CRITERIA.md) ignore memory only strictly below 1024 KB. Cached flat C++ passes time 1/43; the multiset time 26/43 fails and keeps its star. Optimized Go, Java and Python pass their exact-rival limits respectively 0.91540 s / 7875.20 KB, 0.25070 s / 11366.60 KB and 0.30475 s / 14103.60 KB. Both Rust sources pass 0.078 s / 10722.60 KB. Earlier simple versions and all paired metrics remain.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|---|
| [1424_greedy.cpp](1424_greedy.cpp) | G++ 13.2 x64 | greedy | O(N + K log K) | AC | 0.078 s | 4772 KB | 11322134 |
| [1424_greedy.go](1424_greedy.go) | Go 1.14 x64 | greedy | O(N + K log K) | AC | 0.109 s | 12396 KB | 11322135 |
| [1424_greedy.java](1424_greedy.java) | Java 1.8 | greedy | O(N + K log K) | AC | 0.218 s | 13936 KB | 11322136 |
| [1424_greedy.py](1424_greedy.py) | Python 3.12 x64 | greedy | O(N + K log K) | AC | 0.203 s | 30052 KB | 11322137 |
| [1424_greedy.rs](1424_greedy.rs) | Rust 1.75 x64 | greedy | O(N + K log K) | AC | 0.046 s | 10368 KB | 11322139 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|---|
| [1424_sorting_greedy_optimized.cpp](1424_sorting_greedy_optimized.cpp) | G++ 13.2 x64 | sorting, greedy | O(N+M+KM) time; O(N+M+K) space | AC | 0.015 s | 920 KB | 11326980 |
| [1424_sorting_greedy.cpp](1424_sorting_greedy.cpp) \* | G++ 13.2 x64 | sorting, greedy | O(N + (M+K) log(M+1)) | AC | 0.078 s | 1032 KB | 11317526 |
| [1424_greedy_optimized.py](1424_greedy_optimized.py) | Python 3.12 x64 | greedy | O(N + K log K) | AC | 0.203 s | 3804 KB | 11317528 |
| [1424_greedy_optimized.rs](1424_greedy_optimized.rs) | Rust 1.75 x64 | greedy | O(N + K log K) | AC | 0.046 s | 1752 KB | 11317532 |
| [1424_greedy_optimized.go](1424_greedy_optimized.go) | Go 1.14 x64 | greedy | O(N + K log K) | AC | 0.031 s | 3916 KB | 11317540 |
| [1424_greedy_optimized.java](1424_greedy_optimized.java) | Java 1.8 | greedy | O(N + K log K) | AC | 0.14 s | 4604 KB | 11317543 |

\* The marked solutions can improve their target rankings.
