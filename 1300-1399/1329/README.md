# 1329. Galactic History

[Timus 1329](https://acm.timus.ru/problem.aspx?space=1&num=1329) · difficulty 453 · dfs

Original problem by Evgeny Krokhalev, from the Tenth Team Programming Championship for Schoolchildren of the Sverdlovsk Region, October 16, 2004.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

Up to 40 000 milestones of history form a rooted tree; each has a
number from 0 to 40 000 and the number of its parent, −1 for the root.
Answer up to 40 000 questions about two different milestones A and B:
1 if A is an ancestor of B, 2 if B is an ancestor of A, and 0 otherwise.

Time limit: 1 second. Memory limit: 64 MB.

## Input

N, then N lines with a milestone and its parent, then L and L lines
with A and B.

## Output

One answer per line.

## Checking

Token comparison (`judging: tokens`): exactly L answers, each 0, 1 or
2, in query order. The files print one per line; whitespace between
tokens is ignored. Queries concern distinct IDs belonging to the tree.

## Examples

### Example 1

Input:

```
10
234 -1
12 234
13 234
14 234
15 234
16 234
17 234
18 234
19 234
233 19
5
234 233
233 12
233 13
233 15
233 19
```

Output:

```
1
0
0
0
2
```

## Solution

Walk the tree depth first and stamp each milestone with the time it is
entered and the time its whole subtree is left. A is an ancestor of B
exactly when B is entered while A is still open:
enter[A] ≤ enter[B] < leave[A]. Each question then takes at most two
interval checks. `O(N + L)`.

The walk uses an explicit stack. After a milestone is popped, its
complement ~v is pushed before its children to mark the moment
its subtree is done. This matters because the tree can be a chain of
40 000 milestones, too deep for recursion in some languages.

Pitfalls:

- the milestones come in any order, children before their parents
  (test 03);
- milestone 0 exists, so the leave marker cannot be −v; ~v = −v − 1
  works for 0 as well (test 03);
- a chain of 40 000 (test gen2);
- siblings and cousins are not ancestors of each other (test 05).

An independent oracle builds depths and binary ancestor jumps by a
breadth-first walk; queries equalize depths and compare vertices,
without DFS intervals or exit markers. Full parent-chain walking
cross-checks it on 300 seeded small trees through actual Python main.
All stored/generated queries are checked too, including the 40000-node
chain and maximum-query tiny tree.

## Optimized solutions

The new C++, Go and Rust sources keep DFS entry/exit intervals but store five 16-bit fields per possible milestone: parent, first child, next sibling, entry and exit. IDs are at most 40000 and the clock at most 40000, so 65535 is a distinct sentinel even for milestone zero. The table has U=40001 entries and 400010 bytes of fields. On entering a vertex, descend to its first child; after finishing a subtree, use a sibling or climb the stored parents until a sibling exists. Each edge is traversed at most twice, without recursion or an event stack. Read all edges before walking, so children may precede parents. Initializing the indexed table costs O(U); traversal and queries cost O(N+L). C++ uses bounded C stdio input, Go bounded standard-handle buffers; Rust additionally retains the input text. All five simple files remain; Java/Python reuse their admitted bases.

The accepted Rust 1.75 x64 run takes 0.062 s versus 0.046 s for the base and uses 2 116 KB versus 5376 KB.

The cached [criteria](../../RATING_CRITERIA.md) admit Java's base
at time/memory rank 1/23. Python uses the small-cohort override,
not ordinary ranks: eight rivals on Python 3.12, selected third
reference #11126587, limits `0.19665 s / 30373.80 KB`. Its exact base
#11284996 `0.156 s / 17292 KB` passes both, so the obsolete Python
star is removed. Reuse these meaningful bases without duplicate files.
Go and Rust have no current-version rivals; the recorded fallback
compares their own language's older compilers, not another language.
Their displayed ranks are based on that sparse fallback sample.

## Language notes

Let U=40001 be the allocated ID range, N the actual vertices, L the
queries, I retained input bytes and B bounded I/O storage. Every simple
version initializes U entries too, so its total time is `O(U+N+L)`;
the DFS/query kernel alone is `O(N+L)`. Children, entry/exit arrays and
the event stack use `O(U+N)` space, including a chain or star.
C++ and Java also retain `O(L)` output; simple Go streams answers.
Their bounds are `O(U+N+L+B)` and `O(U+N+B)` respectively. Simple
Python/Rust retain full input and output: `O(I+U+N+L+B)`. Java's
temporary edge arrays also cost `O(N)`, covered above.

Fast C++/Go need `O(U+B)` space; fast Rust retains input as well for
`O(I+U+B)`. They use no event stack or saved list of queries. Five
16-bit fields per slot take 400010 payload bytes; buffer/runtime
overhead is separate. Entry times are at most 39999, exits at most
40000; both and all IDs fit below the sentinel 65535.

These notes describe the simple implementations.

- Java reads the input through its own byte buffer, since a buffered
  stream that is locked on every byte is noticeably slower here.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1329_dfs.cpp](1329_dfs.cpp) | G++ 13.2 x64 | dfs | O(U + N + L) | AC | 0.078 s | 2064 KB | 11284994 |
| [1329_dfs.go](1329_dfs.go) | Go 1.14 x64 | dfs | O(U + N + L) | AC | 0.031 s | 5948 KB | 11284995 |
| [1329_dfs.java](1329_dfs.java) | Java 1.8 | dfs | O(U + N + L) | AC | 0.140 s | 2420 KB | 11284997 |
| [1329_dfs.py](1329_dfs.py) | Python 3.12 x64 | dfs | O(U + N + L) | AC | 0.156 s | 17292 KB | 11284996 |
| [1329_dfs.rs](1329_dfs.rs) | Rust 1.75 x64 | dfs | O(U + N + L) | AC | 0.046 s | 5376 KB | 11284998 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1329_dfs_optimized.cpp](1329_dfs_optimized.cpp) | G++ 13.2 x64 | dfs | O(U + N + L) | AC | 0.015 s | 468 KB | 11315161 |
| [1329_dfs_optimized.go](1329_dfs_optimized.go) | Go 1.14 x64 | dfs | O(U + N + L) | AC | 0.031 s | 692 KB | 11315171 |
| [1329_dfs_optimized.rs](1329_dfs_optimized.rs) | Rust 1.75 x64 | dfs | O(U + N + L) | AC | 0.062 s | 2116 KB | 11315177 |
