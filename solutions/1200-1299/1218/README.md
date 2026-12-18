# 1218. Which Jedi can win the tournament

[Timus 1218](https://acm.timus.ru/problem.aspx?space=1&num=1218) · difficulty 323 · graphs

Original problem by Leonid Volkov, from the Seventh Ural State University Collegiate Programming Contest.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

Each of `N ≤ 200` Jedi has three parameters, and in each parameter all
values differ. Of two Jedi, the one stronger in at least two parameters
wins their match, and the loser leaves the tournament. List, in input
order, every Jedi for whom some schedule of matches leaves them as the
last one standing.

Time limit: 1 second. Memory limit: 64 MB.

## Input

The first line contains positive integer `1 ≤ N ≤ 200`. Each of the next N lines gives a nonempty name of at most 30 lowercase/uppercase Latin letters and three integer parameters in `[−100000, 100000]`. In each parameter, different contestants have different values. Larger is stronger; names and their input order are preserved in the output.

## Output

The possible winners, one per line, in input order.

## Checking

Repository tests compare the complete output text, ignoring only trailing whitespace. Preserve meaningful spaces, line breaks, case and punctuation.

## Examples

### Example 1

Input:

```
4
Cedar 30 10 20
Dune 0 0 0
ash 20 30 10
Birch 10 20 30
```

Output:

```
Cedar
ash
Birch
```

## Solution

Every pair has exactly one winner, so the "beats" relation is a
tournament graph. A Jedi can win the tournament exactly when every other
Jedi can be reached from them along a chain of wins.

If every Jedi is reachable, take a tree of such chains rooted at the
candidate and play the matches from the leaves upward: each Jedi meets the
one directly above in the tree, who beats them, until only the candidate
is left. If some Jedi are not reachable, nobody reachable can ever beat
any of them, so the last of them can never be knocked out by the
candidate's side.

So compute the transitive closure of the "beats" relation with
Warshall's algorithm and print every Jedi that reaches all the others.
`O(N³)`.

Pitfalls:

- a single Jedi wins by default;
- in a ring of three, every one of them can win, as the example shows;
- the output keeps the input order, not any order of strength.

The answers were compared with a separately written solution on 200
random tournaments and on every test.

Let A≤30 be the maximum name length and I the input bytes. The ordinary C++/Go/Java/Rust closures retain `O(N²)` reachability entries plus `O(N A)` names/parameters; C++ `vector<bool>` packs rows into bits, while the others store Boolean entries. Rust also retains its whole input String, and the optimized Rust parser keeps this storage, adding `O(I)`; cloning one closure row needs `O(N)` temporary space. Python retains split input, names, parameters and N integer bitsets: `O(I + N A)` ordinary storage plus `O(N²)` reachability bits and big-integer headers. A Python row operation is not constant work for arbitrary N: with w bits per integer limb the closure costs `O(N² ceil(N/w))` limb work, plus pairwise construction. The cubic bound is a conservative upper bound. Optimized Java still has the Boolean matrix despite its faster bounded reader. C++/Go BFS avoid the matrix, taking `O(N²)` comparisons and logical `O(N A)` storage. Their actual arrays are allocated for M=200 contestants (and Go buffers for all names), `O(M A + B)` storage even for small N, with input buffer B.

## Optimized solutions

C++ and Go first find one Jedi who reaches everybody. Keep a candidate and replace them only when the next Jedi beats them. The winner of this comparison can reach all Jedi seen so far. Then run breadth-first search from the candidate along reversed edges. Every Jedi found can reach the candidate and therefore everybody else. Compute each edge when needed, for O(N²) time and O(N) space. Go uses fixed arrays, 32-bit parameters and byte-sized queue entries, with one buffered write for the names.

The cached exact-source audit and shared [rating criteria](../../RATING_CRITERIA.md) qualify simple Go/Python, optimized C++/Java/Rust, and Go BFS. Simple C++/Java/Rust miss their applicable numerical comparisons and remain unstarred teaching versions. Java fast coverage is #11324794 at 0.109 s / 656 KB; Rust fast coverage is #11328524 at 0.015 s / 292 KB, not its base #11283682 at 0.046 s / 288 KB. Less memory does not imply better admission when both are below 1024 KB and only time counts. Simple Go requires both metrics and uses the same-language fallback; Rust uses its exact-compiler reference. Meaningful sources are retained without identical copies.

`1218_graphs_optimized.java`. Java retains the algorithm and its data structures described for the simple version. A fixed byte buffer and FastInput replace Scanner and its regular-expression and locale machinery. Integer tokens are parsed directly; strings still use UTF-8 decoding when requested, and decimal tokens retain explicit numeric conversion. Lookahead keeps a token only when needed. The output algorithm is unchanged. This removes general-purpose parsing overhead; the table describes algorithmic work, with input scanning linear in the number of bytes and a bounded input buffer.

Compared with `1218_graphs.java`: time 0.171 s → 0.109 s; memory 2196 KB → 656 KB.

### Accepted source update

The entries below use the shared [rating criteria](../../RATING_CRITERIA.md) and exact-source Accepted evidence. Earlier performance discussions describe historical runs and snapshots, not a separate current admission rule. Meaningful simple versions and earlier distinct implementations remain available.

`1218_graphs_optimized.rs`. Retain the archived algorithm and its integer types. Convert decimal integer tokens directly instead of calling the general string parser; negative values are accumulated with their sign so the minimum signed value remains representable. Existing input storage and algorithmic bounds are unchanged.

Accepted #11328524 (Rust 1.75 x64): **0.015 s / 292 KB**. Archived comparison: `1218_graphs.rs` (Rust 1.75 x64) — 0.046 s / 288 KB (#11283682).

## Language notes

Python packs each closure row into an integer and merges rows by bitwise OR with the limb cost described above. C++ uses bit-packed Boolean vectors; Go/Java/Rust use Boolean matrices. These are representations of the simple closure algorithm. BFS alternatives compute edges on demand and do not store a matrix.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1218_graphs.cpp](1218_graphs.cpp) | G++ 13.2 x64 | graphs | O(N³) | AC | 0.031 s | 424 KB | 11283678 |
| [1218_graphs.go](1218_graphs.go) | Go 1.14 x64 | graphs | O(N³) | AC | 0.031 s | 1188 KB | 11283679 |
| [1218_graphs.java](1218_graphs.java) | Java 1.8 | graphs | O(N³) | AC | 0.171 s | 2196 KB | 11283681 |
| [1218_graphs.py](1218_graphs.py) | Python 3.12 x64 | graphs | O(N² ceil(N/w)) limb work; see storage | AC | 0.109 s | 520 KB | 11283680 |
| [1218_graphs.rs](1218_graphs.rs) | Rust 1.75 x64 | graphs | O(N³) | AC | 0.046 s | 288 KB | 11283682 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1218_bfs.cpp](1218_bfs.cpp) | G++ 13.2 x64 | bfs | O(N²) | AC | 0.015 s | 112 KB | 11310617 |
| [1218_bfs.go](1218_bfs.go) | Go 1.14 x64 | bfs | O(N²) | AC | 0.015 s | 804 KB | 11310879 |
| [1218_graphs_optimized.java](1218_graphs_optimized.java) | Java 1.8 | graphs | O(N³) | AC | 0.109 s | 656 KB | 11324794 |
| [1218_graphs_optimized.rs](1218_graphs_optimized.rs) | Rust 1.75 x64 | graphs | O(N³) | AC | 0.015 s | 292 KB | 11328524 |
