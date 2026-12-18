# 1136. Turning the left-right-root order of a search tree into the right-left-root order

[Timus 1136](https://acm.timus.ru/problem.aspx?space=1&num=1136) · difficulty 100 · trees

Original problem from the Central Russia regional quarterfinal, Rybinsk, October 17–18, 2001.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

A binary search tree has N distinct positive integer keys, with
1<=N<=3000 and keys at most 65535. Its left-right-root postorder is given.
Recover the traversal that recursively visits the right subtree, then
the left subtree, and finally the root.

Time limit: 1 second. Memory limit: 64 MB.

## Input

The first line contains N. The following lines contain the N distinct
keys in left-right-root postorder; several keys may share a line.

## Output

Print the keys in right-left-root order. The sample and these programs
put one key per line; the statement requires the order.

## Checking

Repository tests compare the output tokens exactly; whitespace between tokens is insignificant.

## Examples

### Example 1

Input:

```
7
9
31
17
55
80
63
42
```

Output:

```
80
55
63
31
9
17
42
```

## Solution

Reverse the given left-right-root postorder to obtain root-right-left
preorder. Every ancestor then appears before its descendants. Insert keys
in that order into an empty binary search tree: comparisons with already
inserted ancestors direct each key to its original child position.
Recursively visit the right child, the left child and the node itself to
produce the requested order.

A root-to-leaf insertion takes O(H) time. A chain has H=N, giving O(N^2)
total insertion work, followed by O(N) traversal. Retained input values,
three tree arrays and any output list/text use O(N) words under the
five-digit key bound; recursive traversal uses O(H) frames. Whole-input
Python/Rust additionally retain O(I) input bytes and Python split tokens.
The total storage is O(N+I) for those readers and O(N) for the other bases.

Generated inputs are valid because tests/gen.py builds a BST by insertion
and emits its left-right-root traversal. Comparing the insertion and stack
methods checks output agreement, not validity of an arbitrary sequence.

## Optimized solutions

The distinct linear-approach C++, Go, Python and Rust programs rebuild the same tree
with a monotone stack in O(N) time and O(N) storage. Read keys in reversed
postorder. If the next key exceeds the stack top, it is that node's right
child. Otherwise pop larger keys; the last popped node is its parent and
the new key starts that parent's left subtree. Each index enters and
leaves the stack at most once.

C++, Go and Python clear and reuse that stack for a root-left-right DFS,
append visited keys to a separate order buffer, then print that buffer
backward to obtain right-left-root order. Their child arrays, reused stack
and order buffer each take O(N) space. Rust's separate alternative Rust implementation
uses a visited bit in an explicit traversal stack and emits the final
right-left-root order directly, without that order buffer. Keys fit u16
and N<=3000 leaves an index bit available for the visit marker. Its input,
tree and traversal data still use O(N) total storage.

Java reuses its qualifying readable insertion source; no identical fast
copy is needed. The solution tables report each retained source's own
paired Accepted measurements, rather than an isolated timing proof for
the reconstruction or I/O choices.

## Language notes

The readable traversals have O(H) recursion depth, up to N=3000. Python
sets its recursion limit to 10000. Repository Java tests explicitly use
`-Xss64m`; its source-matched Accepted also verifies the judge run. These
results concern those configurations and do not guarantee sufficient
stack space under arbitrary JVM or operating-system settings.

All nine retained source-bound entries satisfy the shared
[rating criteria](../../RATING_CRITERIA.md) in the saved audit. Go and
Python require both small-cohort metrics; the other qualifying entries
use time only because their memory is below 1024 KB. The readable files
remain available beside the distinct linear implementations.

Current table roles follow the [implementation policy](../../IMPLEMENTATION_POLICY.md). The basic table preserves readable solutions and useful different algorithms; a qualifying basic already closes its language. Separate optimized rows are selected by recorded time first and lower memory at equal time. Historical tuning names do not override the table roles.

The linear Rust implementation remains a basic alternative: it records lower memory but higher time than the insertion-based Rust source. Its better asymptotic complexity does not override the time-first role comparison.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1136_trees.cpp](1136_trees.cpp) | G++ 13.2 x64 | trees | O(N^2) | AC | 0.015 s | 348 KB | 11303079 |
| [1136_trees.go](1136_trees.go) | Go 1.14 x64 | trees | O(N^2) | AC | 0.031 s | 2200 KB | 11303083 |
| [1136_trees.java](1136_trees.java) | Java 1.8 | trees | O(N^2) | AC | 0.109 s | 640 KB | 11303090 |
| [1136_trees.py](1136_trees.py) | Python 3.12 x64 | trees | O(N^2) | AC | 0.500 s | 1508 KB | 11303091 |
| [1136_trees.rs](1136_trees.rs) | Rust 1.75 x64 | trees | O(N^2) | AC | 0.031 s | 804 KB | 11303094 |
| [1136_dfs_trees.rs](1136_dfs_trees.rs) | Rust 1.75 x64 | dfs, trees | O(N) time; O(N) space | AC | 0.046 s | 92 KB | 11325515 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1136_trees_optimized.cpp](1136_trees_optimized.cpp) | G++ 13.2 x64 | trees | O(N) | AC | 0.015 s | 188 KB | 11303566 |
| [1136_trees_optimized.go](1136_trees_optimized.go) | Go 1.14 x64 | trees | O(N) | AC | 0.031 s | 1052 KB | 11303567 |
| [1136_trees_optimized.py](1136_trees_optimized.py) | Python 3.12 x64 | trees | O(N) | AC | 0.078 s | 1028 KB | 11303568 |
