# 1923. Two Alternating Regions on a Colored Grid

[Timus 1923](https://acm.timus.ru/problem.aspx?space=1&num=1923) · difficulty 545 · bfs

Original problem: folklore, prepared by Dmitry Karpenko; Ural Regional Team Programming Contest 2012.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

**Current source verification.** The current solution tables below now use source-verified Accepted receipts for the revised files. Earlier review notes mentioning pending submissions or historical table pairs describe the checkpoint before resubmission; those pending-Accepted statements are superseded by this verification. Time and memory in each current row come from its single listed submission. Separate simple versions are retained for clarity and are not optimization targets.

## Task

An n×m grid has digits 0..9 as colors. Side-adjacent cells of one color
form a country. The first side initially owns the entire country containing
the lower-left cell; the second owns the country containing the upper-right
cell. These initial colors differ. The sides alternate turns, starting
with the first. On a turn, the active side changes its alliance to the
given color, retaining all territory and annexing adjacent countries of
that color. It never chooses its own current color or the opponent's
current color. Given the legal sequence of choices, find both final areas.
Each cell has area one. Limits: 1 second, 64 MB.

## Input

Two integers n,m, 2≤n,m≤50, followed by n digit strings of length m.
Then l, 2≤l≤100, followed by exactly l chosen colors in chronological
order. Colors are integers 0..9; whitespace may separate them arbitrarily.

## Output

Print the first side's final area on the first line and the second side's
area on the second line, preserving the lower-left/upper-right order.

## Checking

Compare the two integer tokens exactly, in that order.

## Examples

```
3 4
2293
2093
1190
5
2 9 3 0 1
```

```
5
7
```

## Solution

Keep an owner for each cell: neutral, first side or second side. Store a
list of cells owned by each side and precompute each cell's four valid
side neighbors. The original digit of a neutral cell never changes.
Once a cell is owned, its original digit no longer determines ownership.

Initialize both corner cells as owned and expand through neutral cells
with the corresponding initial digit. This finds each complete initial
country, rather than merely reserving one corner cell.

For a move choosing color c, scan all cells of the active territory as a
queue. For each neutral neighbor with original color c, assign its owner
immediately and append it to the same queue. Continue through newly
appended cells during this turn. This takes every cell of each adjacent
country, not just its boundary. Existing owned cells remain in the list,
even after the side changes alliance many times.

There is no need to repaint stored digits or remember current alliance
colors in the simulation. The input already guarantees valid choices.
Neutral colors stay original; owned cells are identified exclusively by
the owner array. An opponent's cell is always blocked, regardless of its
original digit.

For correctness, assume each list is exactly its connected owned region.
This holds after the initial floods. During a move, any appended cell
is neutral, has the chosen color and is adjacent to an already owned or
newly appended cell, so its country must be annexed. Conversely, a path
through any neighboring chosen-color country is exhausted by the queue,
so all required annexations happen. Marking before appending prevents
duplicates, while owner checks prevent taking the opponent's territory.
The lists keep all old cells, preserving the invariant after every turn.
Their final lengths are therefore the requested areas.

Each expansion scans at most nm cells with at most four neighbors.
Time is O((l+1)nm). Owners, adjacency and territory lists use O(nm)
space; including the stored move sequence, total space is O(nm+l).

Use the lower-left and upper-right corners, not the opposite pair.
Flood complete initial countries. Keep all previously claimed territory
and process newly claimed cells before ending a turn. Diagonal contact
does not imply adjacency; horizontal neighbors must not wrap between
rows. A cell's original color cannot override its nonneutral owner.
Handle odd l without inventing an extra move. Test sequences must exclude
both current alliance colors at each turn.

## Optimized solutions

The new C++, Go and Rust versions keep a separate frontier queue for each side and original colour. Claiming a cell offers its neutral neighbours to their colour queues. A move consumes only the selected-colour queue, including entries appended during the same flood. Persistent heads ensure that every offered entry is considered once; an owner check discards duplicates and entries taken by the opponent. Every claimed cell offers at most four neighbours, so total work is O(n·m+l) and storage O(n·m), instead of rescanning all owned cells every turn. Both complete initial countries are flooded before processing moves. Cell identifiers fit 16 bits because there are at most 2500 cells; colours and owners fit bytes. Go uses standard handles and Rust bounded C-runtime I/O with a C entry point. All simple files remain; Java and Python also retain their already-admitted base implementations for the fast set.

The same readable Java and Python files also cover the fast set, without duplicate copies. Their admission grounds differ: Java uses time only because its 656 KB is strictly below 1024 KB; Python compares both metrics against the selected reference on its exact interpreter. Details of the saved cohorts appear in the language notes. A star can also mark an UNKNOWN numerical comparison; qualitative approval is a separate assessment, not a failed or invented rank.

### Accepted source update

The entries below use the shared [rating criteria](../../RATING_CRITERIA.md) and exact-source Accepted evidence. Earlier performance discussions describe historical runs and snapshots, not a separate current admission rule. Meaningful simple versions and earlier distinct implementations remain available.

`1923_dfs_optimized.rs` replaces separately allocated frontier vectors with fixed linked stacks and ADDS per-side offer flags. The vector BFS version has no offer flags and permits duplicate queued cells, discarded after ownership checks. In DFS, bit 1<<side permits each neutral cell to be offered at most once to each side; next[side][cell] links that side's stack. A popped cell is claimed unless already owned, so a permanent offer flag cannot lose a still-needed neutral cell. Newly offered entries of the current color are processed in the same flood. Closure and final areas are preserved; the deduplication flags are new.

Accepted #11328990 (Rust 1.75 x 64): **0.015 s / 80 KB**. Archived comparison: `1923_bfs_optimized.rs` (Rust 1.75 x 64) — 0.046 s / 80 KB (#11314872).

## Language notes

All simple sources scan their growing owned territories on every move; precomputed neighbors have at most four entries per cell. Java uses fixed-capacity territory arrays; other bases use lists/vectors. Python list iteration includes appended cells. All searches are iterative. With L input bytes, time is O(L+(l+1)nm). C++ stores O(nm+l); revised Go and Java also hold their longest token B. Python/Rust retain the complete input, so total O(L+nm+l). Optimized C++/Go/Rust read moves as they arrive, with O(L+nm+l) time and O(nm) working state under the fixed 50 x 50 bound, rather than storing l moves. Their fixed maximum arrays allocate for 2500 cells even on smaller maps.

Vector frontiers can contain duplicates: every claimed cell offers at most four neighbors, so there are at most 4 nm offers in total across BOTH sides, and each stored entry is consumed once via its persistent head. This proves amortized linear work without offer flags. The linked Rust variant instead permits at most 2 nm offers using the two bits of offered[cell]. Cell IDs 0..2499 fit u16 and signed i16; -1 is a safe linked-list sentinel. Side colors/owners/offer bits fit bytes. Every area is 1..2500 and their sum is at most nm. Go/Rust bounded output 64 bytes and digit scratch 20 easily fit two area lines (at most 10 bytes). Go and vector Rust input buffers are 256 bytes; linked Rust uses 4096. Rust C-entry output loops until all bytes are written; Go syscall I/O handles EINTR and partial writes.

The simple Go now reads numeric strings and strconv.Atoi in decimal. Integer fmt.Fscan inferred octal from leading zeros: legal color 0009 caused the old example to produce 9/3 instead of 5/7. Only numeric I/O changed; the readable rescan algorithm remains. #11291514 and its metrics are HISTORICAL Accepted; the revised bytes need fresh Accepted. The other eight judged sources, all Accepted compiler/ID/time/memory pairs, and all stars are unchanged.

The shared [criteria](../../RATING_CRITERIA.md) use top ten or top 15%, with 1..10 exact-compiler peers replacing ranks by the selected reference and judge tick. Own memory strictly below 1024 KB uses time only; foreign sub 0.015 times are excluded. No first-place rule or 30% waiver applies. Saved C++ has 30 current peers after 48 low-time exclusions: both times 1/31 pass time only. Java has 12 current peers: time 4/13 passes top ten ONLY (top 15% cutoff 2),656 KB ignored. Python hasSEVEN exact CPython 3.12 peers among 10 current family entries (three PyPy): THIRD #11125078 at 0.125 s/1464 KB gives limits 0.14375 s/1683.60 KB. Own 0.078 s/1308 KB passes BOTH. Descriptive ranks 1/11 and 4/11 do not replace the exact-reference test. Rust hasONE exact 1.75#10564916 at 0.031 s/464 KB; time limit 0.046 s. Vector 0.046/80 and linked 0.015/80 pass time only, teaching 0.062/396 fails time but remains available. Go hasZERO foreign entries across all versions; numeric status remains unknown and its unchanged optimized source has a separate qualitative approval. No rank or numerical failure is inferred.

The own 3 x 4 example starts with lower-left country{(3,1),(3,2)} and upper-right{(1,4),(2,4)}. Legal moves 2,9,3,0,1 finish at areas 5 and 7. The last move cannot take the opponent's cells despite their original color. Independent checks contract original countries into a graph with union-find and scan graph edges to a fixed point; a separate literal model repaints the entire active empire before finding its color component. These differ from persistent frontier queues. Output checking is textual token equality: whitespace is flexible, but extra tokens or alternate numeric spellings do not match.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1923_bfs.cpp](1923_bfs.cpp) | G++ 13.2 x64 | bfs | O(L+(l+1)nm) time; O(nm+l) space | AC | 0.015 s | 544 KB | 11291513 |
| [1923_bfs.go](1923_bfs.go) | Go 1.14 x64 | bfs | O(L+(l+1)nm) time; O(nm+l+B) space | AC | 0.015 s | 1396 KB | 11333404 |
| [1923_bfs.java](1923_bfs.java) | Java 1.8 | bfs | O(L+(l+1)nm) time; O(nm+l+B) space | AC | 0.109 s | 656 KB | 11328322 |
| [1923_bfs.py](1923_bfs.py) | Python 3.12 x64 | bfs | O(L+(l+1)nm) time; O(L+nm+l) space | AC | 0.078 s | 1308 KB | 11291518 |
| [1923_bfs.rs](1923_bfs.rs) | Rust 1.75 x64 | bfs | O(L+(l+1)nm) time; O(L+nm+l) space | AC | 0.062 s | 396 KB | 11291522 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1923_bfs_optimized.cpp](1923_bfs_optimized.cpp) | G++ 13.2 x64 | bfs | O(L+nm+l) time; O(nm) space | AC | 0.015 s | 200 KB | 11314868 |
| [1923_bfs_optimized.go](1923_bfs_optimized.go) \* | Go 1.14 x64 | bfs | O(L+nm+l) time; O(nm) space | AC | 0.015 s | 384 KB | 11314870 |
| [1923_bfs_optimized.rs](1923_bfs_optimized.rs) | Rust 1.75 x64 | bfs | O(L+nm+l) time; O(nm) space | AC | 0.046 s | 80 KB | 11314872 |
| [1923_dfs_optimized.rs](1923_dfs_optimized.rs) | Rust 1.75 x64 | dfs | O(L+nm+l) time; O(nm) space | AC | 0.015 s | 80 KB | 11328990 |

\* Accepted; the complete saved Go rating has no foreign submissions, even across compiler versions. Its numerical target is UNKNOWN, not a known failure. A source-bound qualitative review approves the frontier algorithm against the Accepted C++ implementation; this does not assign a numerical rank.
