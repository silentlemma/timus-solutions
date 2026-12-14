# 1160. Connecting all hubs so that the longest cable is as short as possible

[Timus 1160](https://acm.timus.ru/problem.aspx?space=1&num=1160) · difficulty 140 · dsu

Original problem by Andrew Stankevich, from the Northern Subregion of the ACM ICPC Northeastern European Regional Contest 2001.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

`2 ≤ N ≤ 1000` hubs can be joined by `1 ≤ M ≤ 15000` possible cables of
given lengths. Choose cables that connect every hub to every other,
directly or through others, so that the longest chosen cable is as short
as possible. Print that length, then the number of cables and the cables
themselves.

Time limit: 1 second. Memory limit: 64 MB.

## Input

`N` and `M`, then `M` lines with two hubs, numbered from 1 to `N`,
and a length, an integer from 1 to 10⁶.

The possible connections form an undirected graph with no loops
and at most one cable per unordered pair of hubs. They are guaranteed
to connect all N hubs, so a spanning tree always exists.

## Output

Print the minimum possible longest cable length, then the number P of selected cables, then P endpoint pairs. Separate numbers by spaces and/or line breaks. The example uses one header number per line and one line per cable, but that layout is optional. Any plan with the optimal longest length is allowed.

## Checking

The semantic checker compares integer tokens and ignores whitespace layout. It checks the declared number of endpoint pairs, that every cable is available and no undirected cable is selected twice, connectivity of all hubs, and agreement between the declared longest length and the selected cables. It independently finds the optimal bottleneck by binary search over cable lengths with connectivity tests. A valid plan need not be a tree; the submitted programs use the example’s optional line layout.

Candidate output uses whitespace-separated ASCII decimal integers with an optional sign; embedded underscores are rejected.

## Examples

### Example 1

Input:

```
5 7
1 2 4
2 3 2
3 4 4
4 5 1
1 5 9
2 5 6
1 3 4
```

Output:

```
4
4
4 5
2 3
1 2
3 4
```

## Solution

Kruskal's algorithm builds a spanning tree from the shortest cables up,
skipping a cable whose ends are already connected, with a disjoint-set
union to tell. The tree it builds is a minimum spanning tree, and a
minimum spanning tree also minimises its longest edge: when Kruskal's
algorithm adds its last, longest edge `e`, the cables shorter than `e`
leave the hubs in at least two separate groups, so every connecting plan
needs a cable at least as long as `e`. The answer is the length of the last
edge taken, and the tree's `N − 1` cables are a valid plan.
`O(M log M)` (`O(M log² M)` in Go).

Store M edge records, N DSU parents and at most N-1 chosen edges: these
need O(M+N) words, including O(M) temporary sorting space when used.
The fixed-array optimized C++ reserves MAX_EDGES=15000 and
MAX_HUBS=1000 regardless of actual M,N. Whole-input simple Python,
simple Rust and optimized Go also retain I input bytes; bounded
readers in the other optimized sources avoid that input-sized buffer.
Retained output strings/lists need O(N) bounded-width records. The
DSU uses path halving without union by rank; use a conservative
amortized O((M+N) log N) bound, not the ranked inverse-Ackermann
claim. Since the graph is connected, sorting dominates this bound.
Optimized Java uses Java 8 Arrays.sort(long[]): typical O(M log M),
with a conservative O(M²) worst-case bound for its dual-pivot
quicksort path; the simple object-array sort has O(M log M) worst
case. The optimized Java table records this worst case, not a
guaranteed O(M log M).

Pitfalls:

- the plan does not have to be a tree, and any plan with the smallest
  longest cable is accepted;
- every hub must be reached, so the last edge Kruskal takes, not the last
  one considered, gives the answer;
- equal lengths need no special care.

Stored and generated tests use the semantic checker, which independently computes the optimal bottleneck. They cover ties, tree inputs and larger connected networks.

## Optimized solutions

The C++ variant reads from a 4 KB buffer and stores each edge in an 8-byte record: a 32-bit length and two 16-bit hub numbers. The bounds permit these types. A fixed array reserves all 15000 records, std::sort avoids the stable-sort copy, and Kruskal stops after N−1 selected edges. Buffered numeric output avoids building the teaching version’s complete answer string. The selected pair records lower time and memory.

Java packs each cable into a long: the length occupies the high bits and each hub uses ten bits. The largest key fits in forty bits under the given limits. Primitive-array sorting avoids edge objects; the parser uses a 4 KB buffer. Keep the distinction between typical O(M log M) work and the conservative O(M²) worst-case bound already explained above. The selected pair records lower time and memory.

The compact Python variant also packs each cable into one integer, rather than retaining a triple and all split input tokens. It converts bounded chunks of 8192 bytes and keeps only an unfinished token between reads. Sorting remains O(M log M); edges, parents and selected output require O(M+N) bounded-width records. This representation reduces process memory without changing the graph algorithm.

Go retains the complete Kruskal loop and stable sorting. Direct typed conversion replaces fmt.Fscan while retaining I input bytes. Both Go versions already write through bufio.Writer with strconv.Itoa; this is not a new output-buffer optimization. Its selected time is lower, but its recorded process memory is higher than basic Go.

Compact Rust reads through a 4096-byte buffer, stores each edge as a u32 length plus two u16 endpoints, sorts in place with sort_unstable, stops after N−1 chosen edges and writes incrementally through BufWriter. The readable basic Rust implementation is preserved. The superseded native-input tuning variant has no different graph algorithm and is retained in the private archive.

## Language notes

All five language families have source-matched Accepted evidence. Numerical admission follows the shared [rating criteria](../../RATING_CRITERIA.md); the sub-1024-KB memory waiver belongs to that numerical test, not to the separate optimized-role comparison. Each row keeps the time and memory of one actual receipt.

The compact Python and Rust pairs tie their corresponding readable basics in time and use less memory. Their basic files remain for clarity. This is a comparison of the selected whole-program measurements, not a guarantee of a stable speedup on every run.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1160_dsu.cpp](1160_dsu.cpp) | G++ 13.2 x64 | dsu | O(M log M) | AC | 0.031 s | 436 KB | 11281720 |
| [1160_dsu.go](1160_dsu.go) | Go 1.14 x64 | dsu | O(M log² M) | AC | 0.062 s | 1808 KB | 11304467 |
| [1160_dsu.java](1160_dsu.java) | Java 1.8 | dsu | O(M log M) | AC | 0.171 s | 3500 KB | 11281766 |
| [1160_dsu.py](1160_dsu.py) | Python 3.12 x64 | dsu | O(M log M) | AC | 0.078 s | 5864 KB | 11281753 |
| [1160_dsu.rs](1160_dsu.rs) | Rust 1.75 x64 | dsu | O(M log M) | AC | 0.015 s | 1104 KB | 11281779 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1160_dsu_optimized.cpp](1160_dsu_optimized.cpp) | G++ 13.2 x64 | dsu | O(M log M) | AC | 0.015 s | 208 KB | 11304463 |
| [1160_dsu_optimized.java](1160_dsu_optimized.java) | Java 1.8 | dsu | O(M²) worst case | AC | 0.078 s | 752 KB | 11304464 |
| [1160_dsu_optimized.py](1160_dsu_optimized.py) | Python 3.12 x64 | dsu | O(M log M) | AC | 0.078 s | 1448 KB | 11340915 |
| [1160_dsu_optimized.rs](1160_dsu_optimized.rs) | Rust 1.75 x64 | dsu | O(M log M) | AC | 0.015 s | 344 KB | 11341072 |
| [1160_dsu_optimized.go](1160_dsu_optimized.go) | Go 1.14 x64 | dsu | O(M log² M) | AC | 0.031 s | 2232 KB | 11331003 |
