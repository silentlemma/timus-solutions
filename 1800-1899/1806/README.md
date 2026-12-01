# 1806. Mobile Telegraphs

[Timus 1806](https://acm.timus.ru/problem.aspx?space=1&num=1806) · difficulty 178 · graphs

Original problem by Pavel Atnashev, from the NEERC 2010 Eastern Subregional Contest.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

Each of n telegraphs has a distinct ten-digit number. A message can go
from a to b if b differs from a in exactly one digit or by swapping two
digits; it takes cost[l] time, where l is the length of their common
prefix. Find the fastest route from the first telegraph to the last
one, or report that there is none.

Time limit: 3 seconds. Memory limit: 256 MB.

## Input

The first line is n (2 ≤ n ≤ 50000). The second contains ten integer costs, each from 1 to 10000, in non-increasing order, for common-prefix lengths 0 through 9. The next n lines are distinct strings of exactly ten decimal digits; leading zeros are allowed. Telegraphs have indices 1 through n in input order; the source is 1 and the destination is n.

## Output

If no route exists, print only -1. Otherwise print the least time, then the number of telegraphs on the route, then their one-based input-order indices from 1 to n. Any optimal route is valid.

## Checking

The local checker accepts any valid optimal route. It checks integer tokens, a positive route length matching the listed vertices, indices in range, endpoints 1 and n, the digit-change/swap rule for every edge, and the summed cost. The claimed minimum time and the unreachable -1 case are compared with the stored or generated reference answer; the checker itself does not independently compute shortest paths. Malformed integers, an empty path, extra tokens and invalid edges are rejected with exit code 1.

## Examples

### Example 1

Input:

```
4
9 9 9 9 9 9 9 9 3 1
0000000000
0000000001
0000000010
0000000011
```

Output:

```
4
3
1 2 4
```

### Example 2

Input:

```
2
10 9 8 7 6 5 4 3 2 1
7777777777
8888888888
```

Output:

```
-1
```

## Solution

Run Dijkstra from vertex 1 with strictly positive edge weights. Generate at most 90 one-digit changes and 45 swaps of unequal digits for each settled vertex. Look each candidate up in a number-to-index hash table. A change at zero-based position p, or a swap at p<q, first differs at p and therefore costs cost[p]. Integers preserve all ten positions through fixed powers of ten, including leading zeros. Stale heap entries are skipped; extracting n settles its optimal distance. Predecessors reconstruct an optimal route. Every legal neighbour is generated and no illegal transition is relaxed, so ordinary Dijkstra correctness applies.

The own first example has two optimal routes: 1→2→4 costs 1+3=4, while 1→3→4 costs 3+1=4. The checker must accept both. The second example has no edge because all ten digits differ.

Let E be the number of existing directed edges, E≤135n, and I the input byte count. With amortized O(1) hash access, candidate generation plus heap work is O(135n+(n+E)log(n+E)), hence O(n log n) for ten fixed digits, plus O(I) input scanning. The deterministic flat tables in compact C++/Go/Java/Rust use linear probing: at most half occupancy is not a worst-case constant lookup guarantee. In a collision-heavy layout one lookup may scan O(n) slots, giving a conservative O(n²+n log n) bound, including construction. Standard hash containers also require their average-access assumptions for the displayed conditional bound; Java's library may give tighter guarantees. Table cells use T_hash for this hash-conditioned time bound, not an unconditional promise.

Graph arrays, hash storage, predecessors and reconstructed paths use O(n) memory. Lazy duplicate heaps in all teaching versions, compact Python and compact Rust use O(n+E)=O(n); compact C++/Go/Java indexed heaps have at most n entries. Both Rust versions retain the entire input String: O(n+I). Both Python versions have O(n+I) peak storage for full-input splitting; deleting tokens before the compact search does not remove that peak. Other versions read incrementally and use O(n), including Java StringBuilder output and Go teaching output strings. Compact Rust still has a lazy BinaryHeap and full input, despite streaming its formatted route through BufWriter.

Pitfalls: numbers require 64-bit storage; equal-digit swaps are not edges; and a shortest route is simple because all costs are positive. At most n−1 edges cost at most 10000 each, so its distance is at most 499990000, safely in signed 32 bits. Fixed ten-digit enumeration avoids quadratic all-pairs edge construction in the actual solutions.

## Optimized solutions

The optimized C++ solution replaces `std::unordered_map` with a flat
open-addressing table whose size is a power of two, at least `2n`, and
whose slots hold the telegraph index plus one, zero meaning empty; a
slot is chosen by multiplicative hashing of the number, a collision
moves on to the next slot, and since the table is at most half full, a
search usually ends after a few probes. Distances are `int`: a fastest
route has at most `n − 1 ≤ 49 999` steps of at most 10000 each, below
`5 · 10^8 < 2^31`. The queue is an indexed binary heap with
decrease-key, so every telegraph holds at most one heap slot instead of
duplicate entries, and the heap array is reused to print the route. The
numbers are parsed by hand from 4 KB blocks instead of being read as
strings with `scanf` and converted: {1806_graphs_optimized.cpp}.

The optimized Go solution replaces the map with a flat open-addressing
table of `int32` indices whose size is a power of two, at least `2n`,
with zero meaning empty; a slot is chosen by multiplicative hashing of
the number, a collision moves on to the next slot, and the half-empty
table usually keeps the probes short. Distances are `int32`: a fastest
route has at most `n − 1 ≤ 49 999` steps of at most 10000 each, below
`5 · 10^8 < 2^31`. The queue is an indexed binary heap of `int32` with
decrease-key instead of `container/heap` with its interface calls and
duplicate entries. The numbers are parsed by hand from the buffered
reader instead of with `fmt.Fscan`, and the route is written straight to
the output: {1806_graphs_optimized.go}.

The optimized Java solution replaces the `HashMap` of boxed `Long` keys
with a flat open-addressing table of `int` indices whose size is a power
of two, at least `2n`, with zero meaning empty; a slot is chosen by
multiplicative hashing of the number, a collision moves on to the next
slot, and the half-empty table usually keeps the probes short. Distances
are `int`: a fastest route has at most `n − 1 ≤ 49 999` steps of at most
10000 each, below `5 · 10^8 < 2^31`. The queue is an indexed binary heap
with decrease-key instead of a `PriorityQueue` of `long[]` pairs with a
lambda comparator, so no object is allocated for a queue entry. The
numbers are parsed by hand from 4 KB blocks of bytes:
{1806_graphs_optimized.java}.

The optimized Python solution notes, for every digit position, which
digits occur there in some telegraph number, and skips the changes and
swaps that would put any other digit there, since no telegraph can have
such a neighbour number. A telegraph leaves the dictionary of numbers
once it is taken from the queue, since with positive costs it can never
improve again, so later lookups find fewer numbers, and the list of
input tokens is freed before the search. Its recorded Accepted uses PyPy: {1806_graphs_optimized.py}. The teaching CPython and compact PyPy measurements use different source files and interpreters, so they do not isolate a causal interpreter speedup.

The optimized Rust solution replaces the `HashMap` with a flat
open-addressing table of `u32` indices whose size is a power of two, at
least `2n`, with zero meaning empty; a slot is chosen by multiplicative
hashing of the number, a collision moves on to the next slot, and the
half-empty table usually keeps the probes short. Distances are `i32` and
heap vertices `u32`, half the size of `i64` and `usize`: a fastest route
has at most `n − 1 ≤ 49 999` steps of at most 10000 each, below
`5 · 10^8 < 2^31`. The digits of a number go into a fixed array instead
of a new vector for every telegraph, and the route is written straight
to the output instead of being collected into strings:
{1806_graphs_optimized.rs}.

### Measured gains

Each optimized version has Accepted and reduces time or memory by at
least 30% against the base version in the same language. The base
sources are retained. Negative reduction means increased cost. The
asterisk concerns the rating target only.

- `1806_graphs_optimized.cpp`: time reduction +65.06%; memory reduction
  +70.82%; base: `1806_graphs.cpp`.

- `1806_graphs_optimized.go`: time reduction +38.11%; memory reduction
  +65.91%; base: `1806_graphs.go`.

- `1806_graphs_optimized.java`: time reduction +46.02%; memory reduction
  +69.51%; base: `1806_graphs.java`.

- `1806_graphs_optimized.py`: time reduction +58.00%; memory reduction
  +16.30%; base: `1806_graphs.py`.

- `1806_graphs_optimized.rs`: time reduction +35.78%; memory reduction
  +50.36%; base: `1806_graphs.rs`.

## Language notes

T_hash in the tables means O(n log n) when hash operations have amortized O(1) cost, with the conservative O(n²+n log n) collision bound described above. Add O(I) parsing time. Ten digits are fixed, so the factor 135 does not grow with n. Space includes retained input where applicable.

C++/Go/Java compact versions combine flat tables, signed 32-bit distances and indexed decrease-key heaps. Compact Rust narrows distances and vertex IDs but keeps duplicate heap entries. Python prunes candidate digits using the digits observed at each position; removing settled numbers from its dictionary cannot lose a future improvement under positive weights. All teaching sources and substantive comments are retained. The percentages below describe the selected historical pairs, not an independent admission rule or a controlled interpreter comparison. Current admission follows [rating criteria](../../RATING_CRITERIA.md); simple Python may remain for clarity even when only the distinct optimized version reaches the numeric target.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1806_graphs.cpp](1806_graphs.cpp) | G++ 13.2 x64 | graphs | T_hash; O(n) space | AC | 0.312 s | 4756 KB | 11304248 |
| [1806_graphs.go](1806_graphs.go) | Go 1.14 x64 | graphs | T_hash; O(n) space | AC | 0.328 s | 8788 KB | 11290019 |
| [1806_graphs.java](1806_graphs.java) | Java 1.8 | graphs | T_hash; O(n) space | AC | 0.578 s | 12740 KB | 11304250 |
| [1806_graphs.py](1806_graphs.py) | Python 3.12 x64 | graphs | T_hash; O(n+I) space | AC | 2.343 s | 16464 KB | 11304252 |
| [1806_graphs.rs](1806_graphs.rs) | Rust 1.75 x64 | graphs | T_hash; O(n+I) space | AC | 0.218 s | 6680 KB | 11304254 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1806_graphs_optimized.cpp](1806_graphs_optimized.cpp) | G++ 13.2 x64 | graphs | T_hash; O(n) space | AC | 0.109 s | 1388 KB | 11307284 |
| [1806_graphs_optimized.go](1806_graphs_optimized.go) | Go 1.14 x64 | graphs | T_hash; O(n) space | AC | 0.203 s | 2996 KB | 11307288 |
| [1806_graphs_optimized.java](1806_graphs_optimized.java) | Java 1.8 | graphs | T_hash; O(n) space | AC | 0.312 s | 3884 KB | 11307286 |
| [1806_graphs_optimized.py](1806_graphs_optimized.py) | PyPy 3.10 x64 | graphs | T_hash; O(n+I) space | AC | 0.984 s | 13780 KB | 11307367 |
| [1806_graphs_optimized.rs](1806_graphs_optimized.rs) | Rust 1.75 x64 | graphs | T_hash; O(n+I) space | AC | 0.140 s | 3316 KB | 11307327 |
