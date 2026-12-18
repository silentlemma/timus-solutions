# 1096. The fewest exchanges of two-sided route plates

[Timus 1096](https://acm.timus.ru/problem.aspx?space=1&num=1096) · difficulty 710 · bfs, graphs

Original problem by Stanislav Vasiliev, from the USU Open Collegiate Programming Contest, March 2001, Senior Session.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

Each of `K` buses (`1 ≤ K ≤ 1000`) runs on route `rᵢ` and carries a plate
with `rᵢ` on the front and another number `bᵢ` on the back (numbers 1 to
2000). A new bus must run on route `T` but got a plate showing `S1` and
`S2`. A driver agrees to swap plates with the new driver when the new
driver's plate shows the route of his bus on either side. Find the
fewest swaps after which the new driver holds a plate showing `T`, and
the buses to swap with, or print `IMPOSSIBLE`.

Time limit: 1 second. Memory limit: 64 MB.

## Input

`K`, then `K` lines with `rᵢ` and `bᵢ`, then `T`, `S1` and `S2`.

K counts existing buses, excluding the new one. Existing buses have
IDs 1..K in input order. The last line satisfies
1 <= T,S1,S2 <= 2000, T != S1 and T != S2; S1 may equal S2.

## Output

Print IMPOSSIBLE if no sequence exists. Otherwise print the minimum
positive swap count M on the first line, then exactly M lines containing
one bus ID each in swap order. Any shortest sequence is accepted.

## Checking

Any shortest sequence is accepted. The checker replays the swaps and
compares their number with the fewest possible.

## Examples

### Example 1

Input:

```
4
8 5
5 4
7 4
1 5
4 1 8
```

Output:

```
2
1
2
```

## Solution

What matters is which plate the new driver holds: the first one or the
plate of some bus `j`. From a plate showing `x` and `y`, a swap with any
bus on route `x` or route `y` is possible and gives that bus's plate. A
breadth-first search over these states finds the fewest swaps; each bus
is reached once, so the buses are grouped by route and every group is
used up the first time one of its routes is shown. The search stops at
the first plate showing `T`, and the remembered predecessors give the
buses in order. Expected `O(K)` with hash maps; `O(K log K)` in C++.

The map-based bases store O(K) bus/group entries, visited states,
predecessors, queue and recovered path; retained full input/output text
adds its own byte length. For compact array versions define R=2000,
the allowed route-label bound. Initializing route heads/predecessors
and scanning buses takes O(K+R) time, with O(K+R) words including
reconstruction. Fixed Go/Rust capacities reserve for the allowed maxima.

Why the swapped plates do not spoil this: after a swap, bus `j` holds the
plate the new driver had before. Swapping with `j` again would only bring
that old plate back, so a shortest sequence never does it, and the other
buses are untouched.

Pitfalls:

- the bus numbers, not the route numbers, are printed;
- the answer has at least one swap, since `T` is on neither side of the
  first plate;
- `S1` may equal `S2`, and many buses may share a route.

The checker computes the fewest swaps layer by layer and replays the
listed swaps with the plates changing hands.

## Language notes

- Every language removes a route's group from its map once it is used
  (`pop`, `erase`, `delete`, `remove`), so no bus enters the queue twice.

## Optimized solutions

Group buses by their front route in compact arrays. Run breadth-first search on route numbers, storing the bus that first reaches each route to reconstruct the swaps.

Python submission 11317785 took 0.062 s and used 960 KB. The simple version took 0.078 s and used 756 KB.

Go submission 11317790 took 0.031 s and used 892 KB. The simple version took 0.031 s and used 1396 KB.

Rust submission 11317798 took 0.015 s and used 256 KB. The simple version took 0.062 s and used 492 KB.

Java submission 11317805 took 0.109 s and used 432 KB. The simple version took 0.171 s and used 5620 KB.

**Timus submissions for the simple versions**

G++ 13.2 x64 №11321827 · Go 1.14 x64 №11322170 · Java 1.8 №11322171 · Python 3.12 x64 №11322172 · Rust 1.75 x64 №11322173.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|---|
| [1096_bfs.cpp](1096_bfs.cpp) | G++ 13.2 x64 | bfs | O(K log K) | AC | 0.015 s | 352 KB | 11321827 |
| [1096_bfs.go](1096_bfs.go) | Go 1.14 x64 | bfs | O(K) | AC | 0.031 s | 1396 KB | 11322170 |
| [1096_bfs.java](1096_bfs.java) | Java 1.8 | bfs | O(K) | AC | 0.171 s | 5620 KB | 11322171 |
| [1096_bfs.py](1096_bfs.py) | Python 3.12 x64 | bfs | O(K) | AC | 0.078 s | 756 KB | 11322172 |
| [1096_bfs.rs](1096_bfs.rs) | Rust 1.75 x64 | bfs | O(K) | AC | 0.062 s | 492 KB | 11322173 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|---|
| [1096_bfs_optimized.py](1096_bfs_optimized.py) | Python 3.12 x64 | bfs | O(K + R) | AC | 0.062 s | 960 KB | 11317785 |
| [1096_bfs_optimized.go](1096_bfs_optimized.go) | Go 1.14 x64 | bfs | O(K + R) | AC | 0.031 s | 892 KB | 11317790 |
| [1096_bfs_optimized.rs](1096_bfs_optimized.rs) | Rust 1.75 x64 | bfs | O(K + R) | AC | 0.015 s | 256 KB | 11317798 |
| [1096_bfs_optimized.java](1096_bfs_optimized.java) | Java 1.8 | bfs | O(K + R) | AC | 0.109 s | 432 KB | 11317805 |
