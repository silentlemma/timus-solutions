# 1242. Suspects for a werewolf in a village of relatives

[Timus 1242](https://acm.timus.ru/problem.aspx?space=1&num=1242) · difficulty 175 · graphs

Original problem by Leonid Volkov, from the Ural State University Personal Contest, March 1, 2003.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

A village has N people (1 < N ≤ 1000), and for some of them it is known
who their parents are (at most two each, no cycles). A werewolf lives
among them, and it never attacks its own ancestors or descendants. Given
the list of its victims, print everyone who may be the werewolf, in
increasing order, or 0 if nobody can.

The resident ancestry is complete along each lineage: if an ancestor on that line also lives in the village, the immediate ancestor on that line lives there too. Thus links through resident parents describe the resident ancestors; no missing intermediate resident generation is inferred.

Time limit: 1 second. Memory limit: 64 MB.

## Input

Integer `2 ≤ N ≤ 1000`; residents are numbered `1..N`. Next come zero or more `child parent` lines with both numbers in that range. The data is valid: at most two distinct parents per person and no cycles. A line `BLOOD` ends the relations; victim numbers follow one per line until EOF. The list can be empty. The statement gives no separate victim-record count bound or explicit prohibition of repeated numbers.

## Output

The possible werewolves in increasing order, or 0.

## Checking

Repository tests compare the output tokens exactly; whitespace between tokens is insignificant.

## Examples

### Example 1

Input:

```
7
1 2
3 2
4 3
5 6
BLOOD
3
```

Output:

```
1 5 6 7
```

### Example 2

Input:

```
4
1 2
2 3
3 4
BLOOD
2
```

Output:

```
0
```

## Solution

Someone is cleared by a single victim: the victim itself, any ancestor of
a victim (the victim would be the werewolf's descendant) and any
descendant of a victim (the victim would be its ancestor). Everyone else
is consistent with every attack.

Search upward from the victims in the parent graph, and independently downward in the child graph; mark the union of reached vertices, never a mixed-direction connected component. Let M be stored relation records, V victim records, I input bytes and Q output characters. In the simple versions, each vertex is discovered through links at most once per direction, but initial victim entries may scan their links again. Write T for the sum of parent/child adjacency lengths over all victim records, including repetitions. Total time is O(I+N+M+T), with V covered by I. For distinct victims T≤2M, recovering O(I+N+M); with repeated victim records one cannot silently discard T. Graphs and traversal state use O(N+M+V) entries. C++/Go additionally use bounded reader/writer buffers; Python/Java/Rust retain the whole input or its tokens, O(I), and formatted output, O(Q). Their total storage is O(I+N+M+V+Q). Test 06 repeats a high-degree victim and preserves the same answer.

Pitfalls:

- a victim can also be an ancestor or descendant of another victim, so
  its initial stack entry may be processed again (test 07);
- relatives that are neither ancestors nor descendants, like cousins or
  siblings, stay suspects (test 05, 08);
- the list of victims may be empty, and then everyone is a suspect;
- one long line of 1000 generations needs an explicit stack rather than
  deep recursion.

## Optimized solutions

Java uses a boolean victim set and marks each person before pushing, so a stack of size N suffices. Edge arrays grow geometrically on repeated links. With streamed input this takes O(I+N+M) time and O(N+M+Q) space. Rust streams both input and output and stores endpoints in 16 bits. It pushes all V victim records even after marking them, so its bounds are O(I+N+M+T) time and O(N+M+V) space.

Python represents neighbor sets, the frontier and visited vertices by bit masks. Remove the lowest pending bit and add only unseen neighbors. Every vertex is processed at most once per direction. For B = ceil(N/W) words of W bits per mask, building and scanning the graph costs O(I+(N+M+V)·B) time. Graph storage is O(N·B) words plus the longest input line and O(Q) output characters.

## Language notes

C++ and Go use the basic adjacency lists. Java reduces memory at equal time. Python and Rust improve both measurements.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1242_graphs.cpp](1242_graphs.cpp) | G++ 13.2 x64 | graphs | O(I + N + M + T) | AC | 0.015 s | 232 KB | 11283878 |
| [1242_graphs.go](1242_graphs.go) | Go 1.14 x64 | graphs | O(I + N + M + T) | AC | 0.015 s | 1120 KB | 11283881 |
| [1242_graphs.java](1242_graphs.java) | Java 1.8 | graphs | O(I + N + M + T) | AC | 0.093 s | 1100 KB | 11283893 |
| [1242_graphs.py](1242_graphs.py) | Python 3.12 x64 | graphs | O(I + N + M + T) | AC | 0.078 s | 912 KB | 11283888 |
| [1242_graphs.rs](1242_graphs.rs) | Rust 1.75 x64 | graphs | O(I + N + M + T) | AC | 0.031 s | 312 KB | 11283897 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1242_graphs_optimized.java](1242_graphs_optimized.java) | Java 1.8 | graphs | O(I + N + M) | AC | 0.093 s | 732 KB | 11307268 |
| [1242_graphs_bitmask_optimized.py](1242_graphs_bitmask_optimized.py) | Python 3.12 x64 | graphs, bitmask | O(I + (N + M + V) · B) | AC | 0.062 s | 628 KB | 11307446 |
| [1242_graphs_optimized.rs](1242_graphs_optimized.rs) | Rust 1.75 x64 | graphs | O(I + N + M + T) | AC | 0.015 s | 96 KB | 11325526 |
