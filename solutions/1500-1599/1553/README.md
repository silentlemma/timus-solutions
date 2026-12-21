# 1553. Caves and Tunnels

[Timus 1553](https://acm.timus.ru/problem.aspx?space=1&num=1553) · difficulty 282 · trees

Original problem from the Novosibirsk SU Contest at the Petrozavodsk Training Camp, September 2007.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

N ≤ 100000 caves form a tree. Each cave has a radiation level, 0 at
first. Answer Q ≤ 100000 queries: "I U V" raises the level of cave U by
V ≤ 10000, and "G U V" asks for the highest level on the path from U to
V.

Time limit: 3 seconds. Memory limit: 64 MB.

## Input

The first line has 1 ≤ N ≤ 100000. The next N−1 lines contain tunnel endpoints a,b in 1…N and form a tree. Next comes the number Q of queries, at most 100000, followed by Q lines. I U V adds 0 ≤ V ≤ 10000 to vertex 1 ≤ U ≤ N. G U V asks the maximum over the inclusive path between vertices 1 ≤ U,V ≤ N. All levels initially equal zero; queries are processed in order. No G queries means empty output.

## Output

The answer to every G query, one per line.

## Checking

Repository tests normalize line endings and strip trailing whitespace before comparing the full output. Print the required integer answer(s) in order, each on its own line. Leading whitespace, internal spacing changes and extra tokens remain significant.

## Examples

### Example 1

Input:

```
5
1 2
1 3
3 4
3 5
9
G 2 4
I 3 9
G 2 4
I 2 12
G 4 5
G 2 5
I 3 0
G 3 3
G 1 1
```

Output:

```
0
9
9
12
9
0
```

## Solution

Heavy-light decomposition: root the tree at cave 1 and let every cave
continue its chain into the child with the largest subtree. Any path
from a cave up to the root crosses at most ⌊log₂ N⌋ + 1 chains, because each
light edge at least halves the subtree size when going down. Lay the chains out one
after another, so that every chain occupies consecutive places, and keep
a segment tree of maxima over the places.

An increase changes one leaf and the maxima above it. A path query
climbs from the end whose chain head is deeper, taking the maximum over
that chain's stretch, until both ends share a chain, and finishes with
the stretch between them. The tree is built without recursion, from a
breadth-first order, as a path of 100000 caves would overflow a
recursive search. `O((N + Q) log² N)`.

Pitfalls:

- a query from a cave to itself is that cave's level (tests 01, 02, 03);
- increases by 0 are allowed (test 04);
- a level is at most 10⁹ (10⁵ increases of 10⁴), within signed 32 bits;
  the native teaching sources retain 64-bit values, while the compact
  variants use 32-bit storage (the teaching Python uses Python integers);
- a path can split into two chains when cave 1 is internal: gen2 has
  chains of 52487 and 47513 caves, not one chain of 100000 caves.

## Optimized solutions

Keep the heavy-light decomposition and the iterative segment tree. Flat adjacency arrays avoid per-vertex allocation. A point value can only increase, so propagation can stop as soon as the maximum of a segment stays unchanged. All indices and levels fit in signed 32 bits. Preparation takes O(N) time and space, updates O(log N) and path queries O(log² N).

Compared with the basic versions in the tables, the recorded runs show these differences. A single timing tick does not establish a repeatable speedup.

- **C++** — less time, less memory.
- **Java** — less time, less memory.
- **Python** — less time, less memory.
- **Go** — less time, less memory.

## Language notes

Optimized C++, Java and Python stop propagation at the first unchanged maximum. Optimized Go updates ancestors up to the root. Python batches output. Go stores links and levels as int32. Java reuses traversal arrays while numbering chains. Rust retains the basic version.

The O(N) space bound covers the tree structures. Let B be the input size in bytes and R the number of path queries. Basic Python keeps the tokens and answers, and Rust stores the input string and output, so each uses O(N + B + R) space including I/O. Basic Java buffers all answers and uses O(N + R). Optimized Java and Python flush bounded batches. Python reads one line at a time, so its space is O(N + L) for longest line length L.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1553_trees.cpp](1553_trees.cpp) | G++ 13.2 x64 | trees | O(N) preparation; O(log N) update; O(log^2 N) query | AC | 0.390 s | 9584 KB | 11287607 |
| [1553_trees.go](1553_trees.go) | Go 1.14 x64 | trees | O(N) preparation; O(log N) update; O(log^2 N) query | AC | 0.203 s | 19108 KB | 11287610 |
| [1553_trees.java](1553_trees.java) | Java 1.8 | trees | O(N) preparation; O(log N) update; O(log^2 N) query | AC | 0.203 s | 10684 KB | 11287615 |
| [1553_trees.py](1553_trees.py) | Python 3.12 x64 | trees | O(N) preparation; O(log N) update; O(log^2 N) query | AC | 2.140 s | 60768 KB | 11287612 |
| [1553_trees.rs](1553_trees.rs) | Rust 1.75 x64 | trees | O(N) preparation; O(log N) update; O(log^2 N) query | AC | 0.140 s | 19664 KB | 11287616 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1553_trees_optimized.cpp](1553_trees_optimized.cpp) | G++ 13.2 x64 | trees | O(N) preparation; O(log N) update; O(log^2 N) query | AC | 0.046 s | 5200 KB | 11309316 |
| [1553_trees_optimized.java](1553_trees_optimized.java) | Java 1.8 | trees | O(N) preparation; O(log N) update; O(log^2 N) query | AC | 0.187 s | 6968 KB | 11309559 |
| [1553_trees_optimized.py](1553_trees_optimized.py) | Python 3.12 x64 | trees | O(N) preparation; O(log N) update; O(log^2 N) query | AC | 1.703 s | 5432 KB | 11309314 |
| [1553_trees_optimized.go](1553_trees_optimized.go) | Go 1.14 x64 | trees | O(N) prep; O(log N) update; O(log² N) query | AC | 0.062 s | 6132 KB | 11328277 |
