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
  its initial stack entry may be processed again (test 02);
- relatives that are neither ancestors nor descendants, like cousins or
  siblings, stay suspects (test 05);
- the list of victims may be empty, and then everyone is a suspect;
- one long line of 1000 generations needs an explicit stack rather than
  deep recursion.

## Optimized solutions

`1242_graphs_optimized.rs` keeps independent ancestor/descendant searches and forward-star lists with u16 vertex IDs. It streams input through C I/O and prints numbers directly, avoiding whole input/token/output collections. However it still stores all V victim records and pushes each initial record; marking them seen before traversal does not deduplicate repeated records. Time is O(I+N+M+T), space O(N+M+V) plus bounded I/O. For distinct victims the familiar O(I+N+M) / O(N+M) bounds follow. Source and teaching version are retained.

Compared with `1242_graphs.rs`: time 0.031 s → 0.015 s; memory 312 KB → 96 KB.

The optimized Java solution reads the words byte by byte from 4 KB
blocks instead of collecting the whole input in a `StringBuilder`, and
stores the parent links and the child links as two linked lists of edges
in `int` arrays, sized for `2N` edges since everyone has at most two
parents and doubled if repeated lines fill them, instead of lists of
boxed `Integer`. The victims are marked as seen before they go on the
stack, so each person is pushed at most once and the stack holds `N`
entries: {1242_graphs_optimized.java}.

The fast Python version stores adjacency and visited sets as integer bitsets and computes independent upward/downward closures. With B=ceil(N/W) machine words per bitset, input accumulation and traversal take O(I+(N+M+V)·B) time: adding repeated victim records still performs bit operations, even though the final victim bitset deduplicates them. Graph masks use O(N·B) words; the line-based reader retains one current line H, and answer strings use O(Q) characters. Include these buffers rather than calling the entire program scalar-space. The adjacency-list implementation remains the simple version.

{1242_graphs_bitmask.py}.

Source-matched Accepted pairs remain: base Python 0.078 s / 912 KB; bitmask 0.062 s / 628 KB (#11307446). The older 2026-10-31 target statement is historical; the current source-bound cache qualifies both by time only.

### Measured gains

The percentages below are observations from paired Accepted runs, not a 30%-improvement admission rule. All eight versions qualify under the shared [rating criteria](../../RATING_CRITERIA.md). C++, both Python and both Rust require time only below 1024 KB; Rust uses the same-language compiler fallback. Go 1120 KB compares both metrics with its sole exact-compiler rival. Base Java 1100 KB passes both ordinary rankings, while fast Java 732 KB requires only time. Meaningful bases and distinct faster versions remain; raw measurements are preserved.

- `1242_graphs_optimized.java`: time reduction +0.00%; memory reduction
  +33.45%; base: `1242_graphs.java`.

- `1242_graphs_bitmask.py`: time reduction +20.51%; memory reduction
  +31.14%; base: `1242_graphs.py`.

## Language notes

C++ and Go parse words incrementally; simple Python/Rust retain whole input plus token/endpoint/victim collections, and simple Java first buffers the whole input before tokenization. Optimized Java streams 4096-byte blocks, deduplicates victims in a boolean array before traversal, and uses forward-star edge arrays: O(I+N+M) time and O(N+M+Q) storage including its output StringBuilder. Optimized Rust keeps a victim vector; Python bitmasks deduplicate the victim set while reading each record. Existing Go/Rust bases already qualify and need no duplicate fast files.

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
| [1242_graphs_bitmask.py](1242_graphs_bitmask.py) | Python 3.12 x64 | graphs, bitmask | O(I + (N + M + V) · B) | AC | 0.062 s | 628 KB | 11307446 |
| [1242_graphs_optimized.rs](1242_graphs_optimized.rs) | Rust 1.75 x64 | graphs | O(I + N + M + T) | AC | 0.015 s | 96 KB | 11325526 |
