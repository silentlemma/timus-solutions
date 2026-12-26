# 1129. Painting doors green on one side and orange on the other so that every room is balanced

[Timus 1129](https://acm.timus.ru/problem.aspx?space=1&num=1129) · difficulty 378 · graphs

Original problem by Magaz Asanov, from the Sixth Ural State University Collegiate Programming Contest, October 21, 2001.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

A building has `N ≤ 100` rooms joined by doors; two rooms may share
several doors. Every door is painted green on one side and orange on the
other. Paint the doors so that in every room the numbers of green and
orange door sides differ by at most one. Print `Impossible` if this
cannot be done.

Time limit: 0.25 seconds. Memory limit: 64 MB.

**Accepted memory limitation.** The statement bounds the number of rooms but gives no explicit bound on doors or parallel-door multiplicity. Several retained implementations store data proportional to the number of doors or the length of a room's row, so enormous parallel-door inputs can exceed 64 MB. For example, two rooms joined by five million doors require 80 million bytes for ten million 64-bit entries alone, before overhead. The archive explicitly retains these versions with this limitation; it does not invent an authoritative door-count bound or claim a full-domain memory guarantee. The optimized C++ multiplicity matrix avoids per-door storage, but the other versions do not inherit that property.

Some implementations also use signed 32-bit door counters or indices. Enormous multiplicities beyond that representation, such as a room degree greater than 2,147,483,647, are unsupported and can cause parsing, narrowing or counter failure before allocation. This implementation limit is explicitly accepted too; it is not presented as a bound from the original statement.

## Input

The first line contains integer N (N ≤ 100). Rooms are numbered 1 through N. For each k=1..N, input line k+1 describes room k: an integer door count followed by that many neighbouring room numbers, in nondecreasing order.

## Output

If no valid colouring exists, print `Impossible`. Otherwise print N lines in room-number order: line k gives the colours of room k's doors in their input order, `G` for green and `Y` for orange. A room with no doors still has an empty output line.

## Checking

Any valid colouring is accepted. The checker verifies that every room gets
one colour per listed door, that each room is balanced within one, and
that for every pair of rooms the doors between them are green on exactly
one side. The doors between the same two rooms look alike, so it counts
green marks per pair instead of matching single doors.

## Examples

### Example 1

Input:

```
4
3 2 2 4
3 1 1 3
2 2 4
2 1 3
```

Output:

```
G Y Y
Y G G
Y G
G Y
```

## Solution

Think of the rooms as vertices and the doors as edges. The code replaces
each pair of parallel doors by a loop in each room. Painting a door
green in room `u` and orange in room `v` is the same as directing the edge
from `u` to `v`, so the task asks for an orientation where every vertex has
out-degree and in-degree differing by at most one. Such an orientation
always exists. Add a dummy vertex joined by one extra edge to each vertex
of odd degree; there is an even number of those, so now every degree is
even. Each connected part then has an Euler circuit, and walking it
leaves every vertex exactly as often as it enters. Direct each edge the
way the walk goes and drop the extra edges: a vertex loses at most one
edge, so its two counts differ by at most one. For `D` doors, expected
`O(N + D)` with hash maps, `O(N + D log D)` with the C++ ordered map.

The five simple sources and optimized Rust pair consecutive mentions
for each unordered room pair in row-scan order, not the k-th mentions
from opposite rooms. For multiplicity m between distinct rooms, this
creates floor(m/2) loops in each room and, if m is odd, one connecting
edge. Every loop paints two slots G/Y and is locally balanced. The
remaining connecting edge balances the odd remainder. Each room keeps
its original number of slots; between two rooms exactly m of the 2m
slots are green, which is the checker condition. Parallel doors have
no individual identity, so this artificial pairing is sufficient.
Self-door mentions pair within the same row. Optimized Java instead
pairs the opposite endpoint halves explicitly; optimized C++/Python
cancel even multiplicities and orient only the residual graph.

Pitfalls:

- `Impossible` is never the answer;
- a door appears in the rows of both its rooms; mentions for each room
  pair are paired consecutively in scan order. Doors between the same
  rooms are interchangeable;
- the circuit is walked with an explicit stack and a pointer to the next
  unused edge of each vertex, so every edge is looked at a constant number
  of times;
- rooms without doors print an empty line.

The answers were checked by the checker on every test and on random
buildings with many doors repeated between the same rooms.

## Optimized solutions

C++ and Python count multiplicities for each room pair, cancel oppositely oriented pairs of parallel doors and orient the residual graph by Euler walks after adding dummy edges for odd degrees. C++ scans an adjacency matrix with monotone cursors. Python counts sorted neighbour runs through groupby and traverses residual integer bitsets; expanding the colours retains input order and balances self-door pairs. Java sorts packed keys containing the unordered room pair and original slot, pairs parallel mentions, and uses primitive arrays for mate indices, traversal and colours. Its bound is O(N+D+S(D)), where S(D) is the cost of the Java 8 primitive sort, including its conservative quadratic worst case. The new Rust variant retains explicit Euler traversal but replaces the hash table of queues with a dense N by N table. Each pair can have only one unmatched mention at a time, so one pending edge index suffices. Pairing then takes O(N²+D) time; the traversal and output take O(N+D). The current Rust receipt ties the basic version on displayed time and uses less memory. Each measurement pair belongs to its own exact accepted source.

The C entry point calls the solver directly and explicitly flushes Rust output before returning.

## Language notes

All readable basic implementations remain available. Basic Go supplies qualifying coverage without an extra copy. Separate C++, Python and Java sources reduce storage or input/output overhead. Rust now uses dense pairing storage, rather than a generic token-reader substitution. All four translations use the same source-matched measurements in the tables. Admission follows the shared [rating criteria](../../../docs/RATING_CRITERIA.md), including exact-compiler sparse cohorts, the time tick and the memory exception strictly below 1024 KB. The checker requires an explicit row for every room, including empty rooms, and opposite colours on the paired mentions of a self-door. Its regression tests exercise these requirements with both valid and invalid outputs.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1129_graphs.cpp](1129_graphs.cpp) | G++ 13.2 x64 | graphs | O(N + D log D) | AC | 0.015 s | 2080 KB | 11331143 |
| [1129_graphs.go](1129_graphs.go) | Go 1.14 x64 | graphs | O(N + D) expected | AC | 0.031 s | 2416 KB | 11331023 |
| [1129_graphs.java](1129_graphs.java) | Java 1.8 | graphs | O(N + D) expected | AC | 0.171 s | 3884 KB | 11331050 |
| [1129_graphs.py](1129_graphs.py) | Python 3.12 x64 | graphs | O(N + D) expected | AC | 0.078 s | 2596 KB | 11331073 |
| [1129_graphs.rs](1129_graphs.rs) | Rust 1.75 x64 | graphs | O(N + D) expected | AC | 0.015 s | 1148 KB | 11331116 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1129_graphs_optimized.cpp](1129_graphs_optimized.cpp) | G++ 13.2 x64 | graphs | O(N² + D) | AC | 0.015 s | 160 KB | 11310449 |
| [1129_graphs_optimized.py](1129_graphs_optimized.py) | Python 3.12 x64 | graphs | O(D+N² ceil(N/w)) time; O(N²+max row degree) space | AC | 0.078 s | 820 KB | 11345798 |
| [1129_graphs_optimized.java](1129_graphs_optimized.java) | Java 1.8 | graphs | O(N+D+S(D)) | AC | 0.109 s | 832 KB | 11325013 |
| [1129_graphs_matrix_optimized.rs](1129_graphs_matrix_optimized.rs) | Rust 1.75 x64 | graphs, matrix | O(N² + D) time; O(N² + D) space | AC | 0.015 s | 604 KB | 11345768 |
