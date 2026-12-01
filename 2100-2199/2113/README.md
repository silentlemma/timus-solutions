# 2113. Smallest jump height to outrun a spreading flood

[Timus 2113](https://acm.timus.ru/problem.aspx?space=1&num=2113) · difficulty 432 · bfs, binary_search

Original problem by Anton Lipin, from the University Academic School Olympiad in Informatics 2019.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

**Current source verification.** The current solution tables below now use source-verified Accepted receipts for the revised files. Earlier review notes mentioning pending submissions or historical table pairs describe the checkpoint before resubmission; those pending-Accepted statements are superseded by this verification. Time and memory in each current row come from its single listed submission. Separate simple versions are retained for clarity and are not optimization targets.

## Task

A hare and water start in different cells of an n×m height grid. They alternate turns, the hare first. On its turn the hare may stay or move to a side-neighbour at most J higher; downward moves are unrestricted. In one water turn, all cells with a previously flooded side-neighbour at least as high become flooded simultaneously, and flooded cells stay flooded. Neither player may leave the grid. Find the minimum nonnegative integer J permitting survival forever, or−1. Limits:2 seconds,256 MB.

## Input

First line:integers n,m,1≤n,m≤100,n·m≠1. Next n lines:exactly m space-separated integer heights hᵢⱼ each,0≤hᵢⱼ≤100000. Next line:r₁,c₁, the hare's initial ROW and COLUMN; last line:r₂,c₂, the water source. Both have 1≤r≤n and 1≤c≤m and are different cells. Rows are numbered 1..n TOP to BOTTOM, columns 1..m LEFT to RIGHT.

## Output

The smallest J, or −1.

## Checking

Local judging is exact: run_tests.same compares COMPLETE actual and expected strings after rstrip(). Only whole-output trailing whitespace is ignored. Leading/internal whitespace, extra answers, a plus sign, leading zeroes and decimal notation remain significant. Print one integer,−1 or 0..100000; no floating tolerance.

## Examples

### Example 1

Input:

```
2 4
9 5 8 6
1 2 3 4
2 1
2 4
```

Output:

```
3
```

### Example 2

Input:

```
2 2
7 7
7 7
1 1
2 2
```

Output:

```
-1
```

## Solution

Water is independent of the hare. Its directed downhill/equal-edge BFS gives F(c), the first completed WATER turn flooding c; the initial source has F=0 and permanently dry cells have infinity. After the hare's kth move it must survive that same water turn: arrival k MUST satisfy k<F(c), not k≤F(c). Its departure cell may flood during that turn after it has left. Waiting never improves a route: any earlier arrival to the same cell has all deadlines at least as permissive.

For fixed J, BFS follows legal jumps while checking those strict deadlines. Survival forever is equivalent to reaching permanently dry ground: after finitely many water turns all other cells are flooded, and on dry ground the hare can stay forever. More jump height only adds legal edges, so the predicate is monotone. If J=100000 fails, even every possible uphill move is allowed and the answer is−1. Otherwise binary search finds the minimum, including 0.

Let N=n·m,I=input bytes,H=100000 and L=1+ceil(log 2(H+1)). Water BFS is O(N); feasibility is O(N), with at most 18 checks including the initial maximum check. Full time is O(I+N*L). Logical live auxiliary space is O(N) for streaming C++/Java and optimized Go/Rust, and O(I+N) for full-input simple Go/Rust/Python. Padded P=(n+2)(m+2)≤6 N under N≥2. Fixed maximum packed arrays are detailed below; logical live space does not promise immediate garbage collection.

Own example 1:water starts at bottom-right height 4 and floods bottom heights 3,2,1 on turns 1,2,3. Top heights 9,5,8,6 stay dry. The hare moves 1→2 on turn 1, then 2→5 on turn 2; J=3 suffices. With J≤2 it cannot climb 5 and cannot enter height 3, already flooded at turn 1, so no smaller J works. Example 2 is a flat 2×2 square:both neighbours flood on turn 1, and staying is fatal on turn 2, so−1.

## Optimized solutions

Optimized Go/Rust preserve the same flood BFS and monotone search. Heights use signed 32 bits; flood/arrival and queue IDs use 16 bits with 65535 unreached. There are N≤10000 real cells and P≤10404 padded positions; real IDs≤10300 and simple-path length≤9999. A computed next arrival may be 10000, still safe. Border flood times 0 reject every positive arrival before a border is enqueued; no unsafe outward step occurs. Each search enqueues each real cell at most once, so the 10000-entry queue is sufficient. Reused arrival/queue buffers avoid base Go's per-check allocations; base Rust/Java already reuse theirs. Static packed HEIGHT+FLOOD+DISTANCE+QUEUE capacity is 8*10404+2*10000=103232 bytes EVEN on smaller grids, plus I/O and scalar state; it is not a dynamically reduced O(N)allocation.

The [shared criteria](../../RATING_CRITERIA.md) use ordinary top 10 OR top 15%, tied ranks and rounded-up percentages. EXACT-compiler 1–10 foreign rivals REPLACE ranks with reference 1/2/3,15% plus at least one timer tick. Our memory<1024 KB waives memory, otherwise both metrics; exclude our author/foreign sub 0.015 s before cohort, floor only our faster times. No separate first-place/30%-improvement/IDdate condition. Unchanged C++1/54 time uses 432 KB, so time only. Java EXACT 10 THIRD#10268791 at 0.140 s/928 KB gives 0.1610 s cap; ours 0.125 s/668 KBpasses time only. Python EXACT 6 THIRD#11167017 at 0.218 s/2168 KB gives 0.25070 s/2493.20 KB; ours 0.125 s/2492 KBpasses BOTH. Their old stars and now-unused footer are removed; the bases cover the fast set without duplicate files.

Go EXACT 1 reference#10545485 at 0.062 s/5688 KB gives time 0.078 s/memory 6541.20 KB. Base 0.031 s/3712 KBpasses BOTH; optimized historical 0.031 s/364 KBuses time only. Rust has no current 1.75 rivals, but 2 older 1.45 rivals: explicit all-version fallback uses ORDINARY ranks, not exact sparse caps. Base 3/3 time and optimized 2/3 time both top 10; both use<1024 KB. No qualitative approval is needed. All table Accepted IDs and measurements are preserved.

In Go optimized, one existing English invariant comment is moved from final output to the infinity constant used by the searches. Executable code and every comment's text are unchanged. The table keeps historical Accepted#11315082 measurements; the changed bytes require fresh Accepted evidence and are held in the next large batch, not presented as already submitted.

## Language notes

Simple C++ uses int arrays and allocates its feasibility distance/queue on each call; simple Go uses machine int arrays, reads all input with ioutil.ReadAll and also allocates per call. Java uses int arrays and BufferedInputStream. Python retains read().split() tokens through its lazy iterator and list-based queues; it allocates a distance list per search and preserves a water queue as well. Rust base retains a String, i 32 heights/flood/arrival and usizequeue, reusing buffers. These are all polynomial BFS implementations, not recursive searches.

Optimized Go has global fixed-capacity arrays and 8192-byte syscall input plus 64-byte output. Optimized Rust stores fixed arrays in Terrain and reads 8192-byte blocks using declared WindowsCRT/POSIX interfaces; output buffer 20 bytes easily holds -1 or 100000, each followed by a newline. Valid-input height differences are within signed 32 bits, coordinates and queue casts fit 16 bits, and arrivals cannot reach 65535. Border zeros are never mistaken for permanently dry cells. Normal reads/writes and EOF are tested; arbitrary I/O errors are not part of the game input contract. The relocated Go invariant belongs beside its sentinel, not numeric formatting.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [2113_bfs_binary_search.cpp](2113_bfs_binary_search.cpp) | G++ 13.2 x64 | bfs, binary_search | O(I+N*L) | AC | 0.015 s | 432 KB | 11294935 |
| [2113_bfs_binary_search.go](2113_bfs_binary_search.go) | Go 1.14 x64 | bfs, binary_search | O(I+N*L) | AC | 0.031 s | 3712 KB | 11294936 |
| [2113_bfs_binary_search.java](2113_bfs_binary_search.java) | Java 1.8 | bfs, binary_search | O(I+N*L) | AC | 0.125 s | 668 KB | 11328342 |
| [2113_bfs_binary_search.py](2113_bfs_binary_search.py) | Python 3.12 x64 | bfs, binary_search | O(I+N*L) | AC | 0.125 s | 2492 KB | 11294937 |
| [2113_bfs_binary_search.rs](2113_bfs_binary_search.rs) | Rust 1.75 x64 | bfs, binary_search | O(I+N*L) | AC | 0.046 s | 364 KB | 11294939 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [2113_bfs_binary_search_optimized.go](2113_bfs_binary_search_optimized.go) | Go 1.14 x64 | bfs, binary_search | O(I+N*L) | AC | 0.031 s | 420 KB | 11333327 |
| [2113_bfs_binary_search_optimized.rs](2113_bfs_binary_search_optimized.rs) | Rust 1.75 x64 | bfs, binary_search | O(I+N*L) | AC | 0.031 s | 164 KB | 11315092 |
