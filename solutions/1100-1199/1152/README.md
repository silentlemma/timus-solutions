# 1152. Clearing a weighted circle with triple removals

[Timus 1152](https://acm.timus.ru/problem.aspx?space=1&num=1152) · difficulty 155 · bitmask

Original problem by Evgeny Bryzgalov, from the Ural Team Programming Championship, Perm, April 2001, English round.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

A circle has N active positions, where N is an integer with 3 ≤ N ≤ 20. Each position has an integer weight from 1 to 100. In one move, choose a position and clear it and its two neighbours, wrapping around the circle; positions already cleared stay empty. After each move, pay the sum of weights still active. Continue until the circle is empty and find the minimum total cost.

Time limit: 2 seconds. Memory limit: 64 MB.

## Input

The first line contains the integer N. The second contains the N integer weights in circular order.

## Output

The minimum total cost.

## Checking

Tests compare one integer minimum cost using `judging: tokens` in `tests/tests.json`; whitespace is insignificant and extra or missing tokens fail. No move sequence is printed, so no arbitrary-strategy checker is needed.

## Examples

### Example 1

Input:

```
6
1 2 3 4 5 6
```

Output:

```
6
```

## Solution

A state is a bitmask of the active positions. Define alive(mask) as the sum of their original weights and damage(mask) as the minimum cost of clearing them. A move centred at i clears i and its two cyclic neighbours, leaving rest. Its immediate cost is alive(rest), followed by an optimal continuation. Thus damage(0)=0 and damage(mask)=min(alive(rest)+damage(rest)) over moves that clear at least one active position. Every legal first move has that form; choosing a minimizing continuation proves the recurrence by induction on the active count.

A move that changes nothing cannot improve the answer and is skipped. Memoized recursion evaluates only states reachable from the full circle; cleared positions are unions of cyclic triples. The independent traversal in `tests/test_dp.py` confirms 15126 reachable states at N=20. Each state tries N centres, and computing each surviving-weight sum directly costs O(N), giving O(S·N²) recursive work for S reachable states. Per-implementation initialization and storage costs are described below.

The first move clears three positions, and each later useful move clears at least one. There are at most N−2 transitions and N−1 simultaneously active calls. Overlaps can clear just one new position, so ⌈N/3⌉ is not a recursion-depth bound. Indices wrap around the circle; the final move charges zero. Move order matters because larger surviving weights should be removed early.

`tests/test_dp.py` independently checks stored small-case answers by bottom-up DP over all subsets and verifies the reachable-state count by direct traversal. Full-size cases remain in the compiler-version suites.

In the own example, centres 5 and 2 clear weights 4,5,6 and then 1,2,3, costing 6+0. No first move can remove weight exceeding 15, so its remaining-weight charge is at least 6; the displayed answer is optimal.

## Optimized solutions

Let F(mask)=alive(mask)+damage(mask), with F(0)=0. Substituting the basic recurrence gives F(mask)=alive(mask)+min F(rest). Each state's active-weight sum is computed once, rather than at every transition. Return F(full)−alive(full). This changes the cached quantity, not the permitted moves.

C++ uses unordered_map and Go uses map for only the reachable states, instead of dense arrays or slices for all 2^N masks. Java stores keys and values in two primitive int arrays with open addressing, a deterministic mixed hash and linear probing. It doubles at half occupancy, avoids boxed keys and reads with StreamTokenizer instead of Scanner. Python uses a plain dictionary instead of lru_cache; all four memoize F.

Each of S states tries N centres and computes its active-weight sum once. Expected amortized O(1) hash access, including resizing, gives O(S·N) time and O(S+N) words including recursion. These are conditional expected bounds, not unconditional worst-case guarantees: geometric growth controls allocation but does not guarantee constant probe lengths. A conservative collision-heavy bound is O(S²N). Sparse optimized C++/Java have no 2^N initialization term. Basic Python likewise assumes ordinary hash lookup; dense native basics retain their explicit initialization cost.

The paired table receipts record equal C++ time with lower memory, and lower recorded time and memory for Go, Java and Python relative to their basics. They describe these exact programs; timer granularity limits claims of a general computation-time speedup. Readable basics remain.

## Language notes

The basic C++, Go, Java and Rust programs allocate dense 2^N memo arrays; basic Python uses lru_cache keyed by the mask. Basic Python also uses sparse hash-based storage through lru_cache; its optimized version uses an explicit dictionary. The four optimized versions use: unordered_map, map, a growing primitive Java linear-probing table and Python dict. Rust needs no duplicate because its readable program already qualifies. Dense basics use O(2^N+N) space, and basic Python uses O(S+N) memo/recursion space. Full-input readers also retain the input backing storage. The documented expected bounds for hash tables are conditional on ordinary lookup behaviour, as explained above.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1152_bitmask.cpp](1152_bitmask.cpp) | G++ 13.2 x64 | bitmask | O(2^N + S·N²) | AC | 0.015 s | 3868 KB | 11280481 |
| [1152_bitmask.go](1152_bitmask.go) | Go 1.14 x64 | bitmask | O(2^N + S·N²) | AC | 0.031 s | 10052 KB | 11280557 |
| [1152_bitmask.java](1152_bitmask.java) | Java 1.8 | bitmask | O(2^N + S·N²) | AC | 0.125 s | 5356 KB | 11280628 |
| [1152_bitmask.py](1152_bitmask.py) | Python 3.12 x64 | bitmask | O(S·N²) expected | AC | 0.625 s | 2420 KB | 11280596 |
| [1152_bitmask.rs](1152_bitmask.rs) | Rust 1.75 x64 | bitmask | O(2^N + S·N²) | AC | 0.001 s | 1592 KB | 11280672 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1152_bitmask_optimized.cpp](1152_bitmask_optimized.cpp) | G++ 13.2 x64 | bitmask | O(S·N) expected; O(S+N) space | AC | 0.015 s | 496 KB | 11305857 |
| [1152_bitmask_optimized.go](1152_bitmask_optimized.go) | Go 1.14 x64 | bitmask | O(S·N) expected; O(S+N) space | AC | 0.015 s | 2504 KB | 11305860 |
| [1152_bitmask_optimized.java](1152_bitmask_optimized.java) | Java 1.8 | bitmask | O(S·N) expected; O(S+N) space | AC | 0.093 s | 976 KB | 11305862 |
| [1152_bitmask_optimized.py](1152_bitmask_optimized.py) | Python 3.12 x64 | bitmask | O(S·N) expected; O(S+N) space | AC | 0.203 s | 2268 KB | 11305865 |
