# 1888. Pilot Work Experience

[Timus 1888](https://acm.timus.ru/problem.aspx?space=1&num=1888) · difficulty 463 · bfs

Original problem by Magaz Asanov, from the NEERC 2011 Eastern Subregional Contest.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

**Current source verification.** The current solution tables below now use source-verified Accepted receipts for the revised files. Earlier review notes mentioning pending submissions or historical table pairs describe the checkpoint before resubmission; those pending-Accepted statements are superseded by this verification. Time and memory in each current row come from its single listed submission. Separate simple versions are retained for clarity and are not optimization targets.

## Task

Each of n flights had two of p pilots, and the experience of one of
them was exactly one year more than that of the other; nobody knows
which. Every experience is a whole number of years from 1 to 50. Find
the largest possible difference between the most and the least
experienced pilot and experiences that give it, or print −1 if the
data are contradictory.

Time limit:1 second. Memory limit:64 MB. Pilot identities are fixed, and each pilot has one unchanged experience value throughout all flights.

## Input

The first line contains integers n,p (2≤n≤1000,2≤p≤50). Pilots are numbered 1..p. Each of the next n lines contains two distinct integer IDs in that range. A pair may occur in multiple flights; all listed pilot IDs remain part of the assignment, including any not occurring in an edge.

## Output

If inconsistent, print only −1. Otherwise print the maximum spread on the first line and p integer experiences on the second, in pilot-ID order 1..p. Each must lie in 1..50 and every flight pair must differ by exactly 1; the assignment must attain the reported maximum. Any such optimal assignment is allowed.

## Checking

The manifest uses the custom checker. It splits whitespace, requires the first objective token to match the reference token literally, then checks exactly p integer experiences, range 1..50, every flight difference 1 and max−min equal to the declared spread. If the reference says −1, only that one token is accepted. It does not enforce the two-line layout and does not independently derive optimality or infeasibility: those depend on the reference objective. Independent validation therefore checks every stored/generated reference and full output using parity union-find plus Floyd–Warshall, and exhausts relative experience assignments on small graphs.

## Examples

### Example 1

Input:

```
5 5
1 2
2 3
3 4
4 5
1 2
```

Output:

```
4
1 2 3 4 5
```

### Example 2

Input:

```
5 5
1 2
2 3
3 4
4 5
5 1
```

Output:

```
-1
```

## Solution

Pilots joined by a flight differ by one, so their experiences have
different parity. A connected group of pilots must therefore be
bipartite; an odd cycle means −1.

Within one group, two pilots at distance k differ by at most k, so the
spread is at most the diameter. It is reached: experience 1 + (distance
from one end of a diameter) changes by exactly one along every flight,
because the distances of neighbours in a bipartite graph differ by
one. With p ≤ 50 the diameter is at most 49, so these values stay
within 1 … 50.

Separate groups can be shifted independently, so with two or more of
them the answer is the full 49: one group alternates 1 and 2 by parity
and the others alternate 49 and 50. BFS from every pilot costs
`O(p·(p + n))`.

Our first example is a five-pilot path with the flight 1–2 repeated. Its diameter is 4, attained by experiences 1,2,3,4,5. The second example is a cycle of length 5: alternating parity cannot return consistently to the start, so −1 is necessary.

Pitfalls:

- several groups give 49 at once, however small they are;
- one group cannot exceed its diameter, even if it is long and thin;
- the same pair may fly several times, which changes nothing.

Independent validation uses a parity union-find to detect inconsistent edge constraints and Floyd–Warshall to compute the connected diameter. For all nonempty graphs on 2..5 pilots, a separate exhaustive enumeration of ±1 assignments along a spanning forest checks consistency and optimum directly against every original flight. Duplicate flights, isolated vertices, later odd components, even cycles, maximum dense graphs and the failure of a two-BFS diameter heuristic are covered.

Let I be input bytes. The basic bound including input is O(I+p·(p+n)) time and O(p+n) graph/BFS storage: every flight contributes two adjacency entries, even when repeated. Only a constant number of distance arrays/queues coexist; BFS from every vertex does not retain a p×p distance table. Python also keeps all input tokens/integers and an edge-list slice; Rust keeps the whole input String and parsed vector, so their total space is O(I+p+n). C++/Go/Java use streaming readers; O(I+p+n) conservatively includes token buffers.

## Optimized solutions

The bitmask Go and Rust sources store every adjacency set in one `uint64`/`u64` because p≤50. A BFS processes whole distance layers. OR-ing the current layer's adjacency words and removing seen vertices gives the next frontier; an edge whose endpoints lie in the same layer detects an odd-cycle contradiction. Adjacent BFS distances differ by at most 1, so the same-parity edge is precisely a same-layer edge. Every connected component is checked before constructing an answer.

With one component, both sources run a BFS from every vertex, keep the largest eccentricity and copy that distance assignment. Two sweeps do not determine diameter in arbitrary bipartite graphs. With several components, layer parity is shifted to 1/2 in one component and 50/49 in the others; independent shifts attain 49. Duplicate flights disappear when their bits are OR-ed.

One BFS visits at most p adjacency words, so the fixed 64-bit model gives O(I+n+p²) time. Go and Rust actually use fixed arrays for MAX_PILOTS=50, plus fixed traversal/answer arrays, rather than allocations that shrink with p. Auxiliary space is O(MAX_PILOTS) words with one 64-bit word per row; this bound does not assume arbitrary-length bitsets are constant-time.

Go reads with a 256-byte syscall buffer and writes through a 512-byte buffer. Reads/writes retry EINTR; writes advance past partial progress. Decimal tokens are accumulated explicitly. Rust instead uses C getchar/putchar under `no_main`, returning through the C runtime; it has no custom raw block buffer. Its static C declarations take no pointers for character I/O. Both implementations keep pilot bits below 50, depth≤49, experiences≤50 in byte/`u8` arrays; at most 153 output bytes fit Go's 512-byte array and its 20-byte digit scratch.

C++, Java and Python reuse their existing readable sources as the qualifying implementations, without identical optimized copies. All three have memory below 1024 KB, so admission compares time only. C++ and Java pass the ordinary rank rule; Python passes the exact-compiler sparse comparison described below. The simple Python marker is removed because that source qualifies; the historical Go bitmask marker is retained because its numerical ranking remains unknown.

## Language notes

C++/Go/Java/Rust basics use adjacency lists and full distance arrays; Python uses a deque and a dictionary of reachable vertices. Java reads BufferedReader+StreamTokenizer, not Scanner. Python's max over a generator retains the best and current distance dictionaries, not every BFS result. Java and Rust assemble O(p) output text; C++/Go/Python print it directly. The two bitmask programs differ in their syscall versus C-character I/O as explained above. Basic Go now reads numeric tokens as strings and applies `strconv.Atoi` so leading zeros are decimal; the two algorithms and substantive comments remain. Its old Accepted #11291114 at 0.062 s/1196 KB is HISTORICAL evidence for the preceding bytes, not a result for this revision, which needs a fresh exact-source Accepted.

The [shared policy](../../RATING_CRITERIA.md) applies to all families: time alone strictly below 1024 KB, otherwise both metrics; exclude foreign times below 0.015 s; exact-version cohorts of 1..10 use their selected reference with at least one displayed tick; old-version fallback is recorded. No separate first-place or 30% improvement rule applies.

Saved C++ has 31 current rivals after excluding 7 below 0.015 s, time 1/32 at 184 KB qualifies. Java has 18 rivals, time 5/19 at 640 KB qualifies. Python has seven exact CPython rivals among eight current-family rivals: third #11131256 at 0.078 s/1180 KB allows 0.093 s. Our 0.078 s/712 KB qualifies on time alone, without using the ordinary rank as an alternative to the sparse override. Rust has no current rivals; explicit fallback to one Rust 1.45 x64 rival gives both versions time 1/2 below 1024 KB, an ordinary top-ten numerical pass.

Go has no eligible foreign results in the complete language-family snapshot. No numerical place or failure is inferred. The unchanged bitmask source and unchanged Accepted C++ reference support an explicit individual algorithm review in the private audit ledger, preserving the earlier model-assisted batch record as prior provenance. This qualitative approval is not a measured rank; the existing Go marker is retained for the unknown numerical status. The changed readable Go source separately awaits its own Accepted.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1888_bfs.cpp](1888_bfs.cpp) | G++ 13.2 x64 | bfs | O(I + p (p + n)) time; O(I + p + n) total space | AC | 0.015 s | 184 KB | 11328316 |
| [1888_bfs.go](1888_bfs.go) | Go 1.14 x64 | bfs | O(I + p (p + n)) time; O(I + p + n) total space | AC | 0.031 s | 1188 KB | 11333360 |
| [1888_bfs.java](1888_bfs.java) | Java 1.8 | bfs | O(I + p (p + n)) time; O(I + p + n) total space | AC | 0.109 s | 640 KB | 11328380 |
| [1888_bfs.py](1888_bfs.py) | Python 3.12 x64 | bfs | O(I + p (p + n)) time; O(I + p + n) total space | AC | 0.078 s | 712 KB | 11328319 |
| [1888_bfs.rs](1888_bfs.rs) | Rust 1.75 x64 | bfs | O(I + p (p + n)) time; O(I + p + n) total space | AC | 0.031 s | 248 KB | 11328320 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1888_bfs_bitmask.go](1888_bfs_bitmask.go) \* | Go 1.14 x64 | bfs, bitmask | O(I + n + p^2) time; O(MAX_PILOTS) words | AC | 0.031 s | 312 KB | 11315257 |
| [1888_bfs_bitmask.rs](1888_bfs_bitmask.rs) | Rust 1.75 x64 | bfs, bitmask | O(I + n + p^2) time; O(MAX_PILOTS) words | AC | 0.015 s | 68 KB | 11315673 |

\* Go: Accepted, but no eligible rivals establish a numerical rating. The existing marker is retained for this unknown status; an explicit qualitative review covers the unchanged bitmask algorithm without inventing a place.
