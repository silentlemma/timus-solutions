# 1029. The cheapest walk up a building of offices

[Timus 1029](https://acm.timus.ru/problem.aspx?space=1&num=1029) · difficulty 356 · dp, dijkstra

Original problem from the Third Ural Collegiate Team Programming Championship, 1999.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

A building has `M` floors (`1 ≤ M ≤ 100`) with `N` rooms each
(`1 ≤ N ≤ 500`); every office charges an integer fee `1 ≤ fee ≤ 10^9`. A walk starts in any
room of the first floor; each step goes either one floor up through the same
room number or to a neighbouring room on the same floor. Find a walk that
ends on the top floor and pays the smallest total of the fees of the offices
it visits. Every office can be reached for at most `10^9` in total.

Time limit: 1 second. Memory limit: 64 MB.

## Input

`M` and `N`, then `M` lines of `N` fees: line `i` is floor `i`.

## Output

The room numbers of the offices in the order of the walk. Any cheapest
walk is accepted.

## Checking

The checker restores the floors from the room numbers: the same number
again means one floor up, and a difference of one means a horizontal step.
It validates the submitted walk and compares its cost with the cost of the
trusted expected route. It does not independently solve the optimization
problem; the expected route supplies the minimum cost.

## Examples

### Example 1

Input:

```
3 3
5 1 9
9 1 1
1 9 1
```

Output:

```
2 2 3 3
```

### Example 2

Input:

```
1 1
7
```

Output:

```
1
```

## Solution

**Dynamic programming by floors.** Let `best[i][j]` be the cheapest walk
ending at room `j` of floor `i`. On a floor the cheapest way to an office
comes either from below, or from the left neighbour, or from the right
neighbour — and on one floor a cheapest walk never turns back, because
fees are positive. So each floor takes three passes:

1. from below: `best[i][j] = fee[i][j] + best[i - 1][j]` (on the first floor
   just `fee[0][j]`);
2. left to right: `best[i][j] = min(best[i][j], best[i][j - 1] + fee[i][j])`;
3. right to left: `best[i][j] = min(best[i][j], best[i][j + 1] + fee[i][j])`.

Remember for every office which of the three gave its value; from the
cheapest office of the top floor, follow these choices back to the first
floor and print the rooms in reverse. `O(M·N)`.

**Shortest path.** The offices with the moves up, left and right form a
graph with positive weights on the vertices: Dijkstra's algorithm from all
first-floor offices at once gives the same answer in `O(M·N log(M·N))`.

All implementations retain `O(M·N)` predecessor or path state; Dijkstra
also needs `O(M·N)` distances and heap entries because the grid has
`O(M·N)` edges. The optimized DP keeps `O(N)` cost/fee rows, `O(M·N)`
byte-sized directions and a reconstructed route of at most `M·N` rooms.
Whole-input readers additionally retain `O(I)` input bytes/tokens, where
`I` is the input length. Optimized C++ uses fixed I/O buffers; optimized
Rust reuses a current-line buffer of length `B`, adding `O(B)` space.

Pitfalls:

- a cheapest walk never moves along the first floor: it may start in any room
  there, and every step costs a positive fee, so the horizontal passes
  change nothing on that floor;
- the output lists every visited office, including the steps along a floor;
- the `10^9` guarantee bounds the cheapest cost to each office, not every
  temporary candidate sum; these programs use wider cost arithmetic.

## Optimized solutions

The C++ revision keeps the floor DP and byte-sized predecessor directions. Fixed 16 KB buffers parse fees and print the reconstructed route; the vertical and two horizontal passes and O(M·N) time are unchanged.

Exact-source Accepted (G++ 13.2 x64, #11326645: 0.015 s / 164 KB); teaching base `1029_dp.cpp`: 0.046 s / 1160 KB. The previous optimized measurement was 0.046 s / 240 KB. In the saved 20 November 2026 comparison, time place is 1/101, memory place 1/101; below 1 MiB the policy evaluates the time rank only.

The C++ and Rust versions use the same three passes per floor. The row of costs is updated in place, and the fees for the current floor are reused during the two horizontal passes. Each office stores one byte for the predecessor direction. After choosing the cheapest top-floor office, follow the directions back and print the recorded room numbers in reverse. The running time remains O(M·N).

The accepted base implementations [1029_dp.go](1029_dp.go),
[1029_dp.java](1029_dp.java), [1029_dp.py](1029_dp.py) also cover the fast
set, so no identical copies are needed. Under the shared
[rating criteria](../../RATING_CRITERIA.md), the current cached audit
verifies Java and Python by time and memory ranks. Go instead qualifies
by the exact-compiler small-cohort reference comparison on both metrics,
not by a top-ten place in its three-peer sample. These qualifying rows
are unstarred.

## Language notes

These notes describe the simple implementations.

- **C++**, **Go**, **Python**, **Java**, **Rust**: the dynamic programming.
- **C++** also has Dijkstra's algorithm on the grid.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1029_dijkstra.cpp](1029_dijkstra.cpp) | G++ 13.2 x64 | dijkstra | O(M·N log(M·N)) | AC | 0.046 s | 1156 KB | 11278329 |
| [1029_dp.cpp](1029_dp.cpp) | G++ 13.2 x64 | dp | O(M·N) | AC | 0.046 s | 1160 KB | 11278328 |
| [1029_dp.go](1029_dp.go) | Go 1.14 x64 | dp | O(M·N) | AC | 0.046 s | 4596 KB | 11278330 |
| [1029_dp.java](1029_dp.java) | Java 1.8 | dp | O(M·N) | AC | 0.125 s | 3564 KB | 11278333 |
| [1029_dp.py](1029_dp.py) | Python 3.12 x64 | dp | O(M·N) | AC | 0.140 s | 6036 KB | 11278331 |
| [1029_dp.rs](1029_dp.rs) | Rust 1.75 x64 | dp | O(M·N) | AC | 0.046 s | 2628 KB | 11278336 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1029_dp_optimized.cpp](1029_dp_optimized.cpp) | G++ 13.2 x64 | dp | O(M·N) | AC | 0.015 s | 164 KB | 11326645 |
| [1029_dp_optimized.rs](1029_dp_optimized.rs) | Rust 1.75 x64 | dp | O(M·N) | AC | 0.046 s | 372 KB | 11310382 |
