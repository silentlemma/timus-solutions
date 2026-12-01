# 1182. Two teams of mutual acquaintances, as equal as possible

[Timus 1182](https://acm.timus.ru/problem.aspx?space=1&num=1182) · difficulty 507 · graphs

Original problem by Vladimir Kotov and Roman Elizarov, from the ACM ICPC Northeastern European Regional Contest 2001–2002.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

`2 ≤ N ≤ 100` persons each list whom they know; knowing need not be
mutual. Split everyone into two non-empty teams so that in each team
every member knows every other member, with team sizes as close as
possible, or say that no split exists.

Time limit: 1 second. Memory limit: 64 MB.

## Input

First line: integer N, 2<=N<=100. People have identifiers 1..N.
The next N lines describe people in identifier order. Line i lists
distinct integer identifiers in 1..N other than i, in any order,
then a terminating 0. A list may be empty (just 0). The entry
i lists j does not imply that j lists i.

## Output

`No solution`, or two lines, each with a team size and its members.

## Checking

Any split is accepted if both teams are non-empty, cover everyone, are
groups of mutual acquaintances and differ in size as little as possible;
the checker takes the best difference from the stored answer.

## Examples

### Example 1

Input:

```
4
3 4 0
1 4 0
2 4 0
1 2 3 0
```

Output:

```
No solution
```

### Example 2

Input:

```
6
3 4 5 6 0
1 4 5 6 0
1 2 5 6 0
2 3 5 6 0
1 2 3 4 6 0
1 2 3 4 5 0
```

Output:

```
3 1 3 5
3 2 4 6
```

## Solution

Call two persons strangers unless each knows the other. Strangers must
be in different teams, so the strangers graph must be bipartite, which a
breadth-first colouring checks; an odd cycle means `No solution`. Each
connected component of that graph has two sides, and its sides must go to
different teams, either way round. Persons in different components know
each other both ways, so any combination of choices is valid.

What remains is a knapsack: `reach[k][s]` says whether the first `k`
components can give the first team exactly `s` persons, and remembers the
side used. Take the reachable `s` closest to `N/2` and walk back to
collect the teams. `O(N²)`.

Let C be the number of conflict components. All scalar versions,
including buffered-input Java, use O(N²+CN)=O(N²) live storage
for the acquaintance matrix and reconstruction table/history;
component members, BFS queues and teams need O(N) more. Python
also retains split input tokens; Rust retains I input bytes.
Formatted output may occupy O(N log(N+1)) characters. Packed
Go/Rust replace matrix rows, component masks and history with
O(N) fixed-width 128-bit records, valid only under N<=100. They
actually reserve arrays for U=100 even on small input, plus
512 input and 1024 output bytes: O(U) fixed-width capacity.
Scalar work is O(N²+CN); packed work is O(N²), dominated by
input and mutual-pair construction. Include O(I) to count all
input bytes, not merely bounded-size identifiers.

Pitfalls:

- knowing is one-way in the input, so a pair counts as acquainted only if
  both list each other;
- a component of one person can join either team, which is what lets the
  sizes even out;
- both teams are automatically non-empty: a component with strangers has
  both sides non-empty, and single persons are spread by the knapsack.

The answers were compared with a separately written solution on 300
random groups of up to 41 persons, twelve of them without a solution, and
every printed split passed the checker.

## Optimized solutions

Go and Rust keep the same complement-graph bipartition and component-orientation knapsack. A pair is incompatible unless both directed acquaintance entries exist. Store each row in two 64-bit words in Go or one u128 in Rust. During BFS, intersect a row with its own colour mask to detect a conflict; enumerate only unseen neighbours with trailing-zero scans. Each component stores its two member masks and sizes a,b. Update reachable sizes as (old<<a)|(old<<b), retaining one small history mask per component. Swapping the team names lets us take the first team size s≤floor(N/2). Its size difference is N−2s, so choose the largest reachable s≥1. If none exists there is no split into two nonempty teams. Recover each orientation by checking the preceding history. N≤100 fits all size masks in 128 bits. Time O(N²), dominated by input/pair checks; packed rows and history replace bool and integer matrices. All simple sources remain. C++/Python reuse qualifying bases; Java has the distinct buffered-input version below.

The source-bound cache confirms C++ and Python bases, so those
files cover their fast set without copies. The simple Java source
0.171 s / 5732 KB does not meet its exact-version comparison;
the distinct buffered-input Java source 0.109 s / 652 KB does,
with time only below 1024 KB. Rust base and packed source pass
the saved same-language historical fallback; packed Go has no
foreign rivals in any version, so its numerical rating is unknown.
Its earlier source-bound model-assisted review is separate from
ranking, with manual adjudication of batch exceptions rather than
an independent proof of every source. The expanded Input section
requires the statement binding to be renewed in the final audit.
Retain its historical marker without calling it a known failure;
all teaching bases remain unstarred. Shared
[rating criteria](../../RATING_CRITERIA.md) apply, not a separate
30% improvement or first-place requirement.

### Accepted source update

The entries below use the shared [rating criteria](../../RATING_CRITERIA.md) and exact-source Accepted evidence. Earlier performance discussions describe historical runs and snapshots, not a separate current admission rule. Meaningful simple versions and earlier distinct implementations remain available.

`1182_graphs_optimized.java`: retain the same matrix, BFS and
scalar knapsack; replace Scanner with a reusable buffered byte
reader. Both Java files already construct output with StringBuilder
and print it once: there is no Formatter-to-ordinary-output change
in this pair. The reader handles EOF without a final newline;
the simple source is preserved.

Accepted #11328638 (Java 1.8): **0.109 s / 652 KB**. Archived comparison: `1182_graphs.java` (Java 1.8) — 0.171 s / 5732 KB (#11283340).

## Language notes

The original ports and buffered Java use a directed acquaintance
matrix and scalar component-orientation knapsack. Both directions
are checked when constructing/traversing the conflict graph, before
reconstruction. Packed Go/Rust use row and history masks; Go
handles shifts across 64-bit words and Rust uses u128. Backtracking
chooses a component orientation from the previous reachability
state; it does not retest acquaintances. Choosing a reachable
size closest to N/2 with N>=2 excludes empty teams.

## Solutions

The earlier qualitative approval of `1182_graphs_bitmask.go` has been individually revalidated against `1182_graphs.cpp` under the current documented constraints and checking rule. Both Accepted source hashes are unchanged, and the current repository suites passed for the candidate and reference. The renewed statement binding is recorded in the private review ledger. This is qualitative evidence for that source, not a numerical rank or approval of every distinct implementation.

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1182_graphs.cpp](1182_graphs.cpp) | G++ 13.2 x64 | graphs | O(N²) | AC | 0.015 s | 280 KB | 11283330 |
| [1182_graphs.go](1182_graphs.go) | Go 1.14 x64 | graphs | O(N²) | AC | 0.031 s | 1400 KB | 11283331 |
| [1182_graphs.java](1182_graphs.java) | Java 1.8 | graphs | O(N²) | AC | 0.171 s | 5732 KB | 11283340 |
| [1182_graphs.py](1182_graphs.py) | Python 3.12 x64 | graphs | O(N²) | AC | 0.078 s | 1332 KB | 11283339 |
| [1182_graphs.rs](1182_graphs.rs) | Rust 1.75 x64 | graphs | O(N²) | AC | 0.046 s | 384 KB | 11283341 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1182_graphs_bitmask.go](1182_graphs_bitmask.go) \* | Go 1.14 x64 | graphs, bitmask | O(N²) | AC | 0.031 s | 816 KB | 11315485 |
| [1182_graphs_bitmask.rs](1182_graphs_bitmask.rs) | Rust 1.75 x64 | graphs, bitmask | O(N²) | AC | 0.015 s | 204 KB | 11315493 |
| [1182_graphs_optimized.java](1182_graphs_optimized.java) | Java 1.8 | graphs | O(N²) | AC | 0.109 s | 652 KB | 11328638 |

\* Accepted; the numerical ranking remains unknown because there are no eligible peers. The separate source-specific qualitative assessment is described above.
