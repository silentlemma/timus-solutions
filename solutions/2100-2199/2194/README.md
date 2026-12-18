# 2194. Fewest turns on a board of snakes where a six rolls again

[Timus 2194](https://acm.timus.ru/problem.aspx?space=1&num=2194) · difficulty 495 · bfs

Original problem by Vadim Barinov, from the ICPC Ural Regional Contest qualifier 2023.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

A token starts at cell1 on a board of N cells numbered left to right. The die has SIX faces, k∈{1,2,3,4,5,6}. A roll moves from i to min(i+k,N), so overshooting reaches N. Cell1 and cellN are EMPTY; pᵢ=0 means an empty intermediate cell. Positive pᵢ teleports from i to i−pᵢ. Follow ALL chained teleports until an empty cell, then a six permits another roll in the SAME turn; a non-six ends the turn. Reaching N wins immediately, before charging any next turn. Find the minimum number of turns over favorable roll sequences, or−1 if no sequence wins. Voluntarily ending a six-run cannot improve the minimum. Limits:1 second,256 MB.

## Input

Two lines: integer N,2≤N≤200000, then exactly N−2 integers p₂…p_{N−1}, with0≤pᵢ<i. At N=2 the second line has no numbers. Endpoints have implicit p₁=pN=0. Every positive teleport strictly decreases its cell number, so a teleport chain terminates; cycles can still occur between dice rolls.

## Output

The fewest turns, or −1.

## Checking

The manifest uses exact judging. run_tests.py compares complete output strings after rstrip() on both: trailing whitespace is ignored, but leading whitespace, leading zeroes, plus signs, decimal notation and extra tokens are not normalized. Print the uniquely determined minimum turn count, or−1.

## Examples

### Example 1

Input:

```
9
1 2 3 4 5 6 7
```

Output:

```
-1
```

### Example 2

Input:

```
8
0 0 0 0 0 0
```

Output:

```
1
```

### Example 3

Input:

```
9
0 2 3 4 5 6 0
```

Output:

```
2
```

## Solution

Compute final resting cells left to right: land[i]=i if pᵢ=0, otherwise land[i]=land[i−pᵢ]. The index i−pᵢ is smaller and at least1, so this collapses the complete teleport chain without recursion or quadratic repeated sliding. Set land[1]=1 and land[N]=N.

A search vertex is an empty resting cell just before a roll. Store the number of turns already begun, initially turns[1]=1. For each face1…6, resolve land[min(cell+face,N)]. If it is N, record the CURRENT turn count: even a final non-six roll does not start an extra turn after winning. Otherwise six has cost0 (continue current turn), faces1…5 cost1 (the next roll is in the next turn). A 0–1 BFS puts improvements of cost0 at the deque front, cost1 at the back. Retain the best winning count and prune labels that cannot beat it; strict improvements prevent infinite six-roll cycles. This is a shortest-path problem with nonnegative weights, not fewest individual throws.

There are at most N resting positions and six outgoing transitions per position, so E≤6N. Ordinary0–1 BFS uses O(N+E)=O(N) time and queue entries, including stale duplicate entries from relaxation; a stale entry cannot improve already scanned shortest labels. Arrays jump,land,turns use O(N) storage. C++ keeps three int vectors and a deque; Go uses three int slices (64-bit int on the accepted x64 build) and a front stack/back queue whose consumed back prefix is retained, still O(N) total entries. Java uses three int arrays and an ArrayDeque of boxed Integers. Python retains full input data plus several lists/deque, and Rust retains the full input String plus three usize vectors/deque. With I input bytes, complete time O(I+N); space O(N) plus bounded readers for C++/Go/Java, O(I+N) for Python/Rust. Constant faces do not imply constant memory.

All own examples replace the original drawings: example1 has N=9 and every intermediate cell teleports directly to1, so no roll escapes and answer−1. Example2 has N=8 and no teleports:6 then1 wins in one turn. Example3 has N=9, only cells2 and8 empty among intermediate cells. A six from1 returns to1 through cell7; first roll1 reaches2 and ends turn1. Then6 reaches8 and1 wins during turn2. No turn1 path reaches2 without ending the turn.

## Optimized solutions

Optimized C++ computes land[i] immediately while reading pᵢ, discarding jump. It searches turn layers using an append-only queue of uint32 cells. For a current layer [first,end), first complete ALL free six-roll paths; appending new free cells extends end and the same closure loop. Only after that closure is finished scan these cells for faces1…5 and append undiscovered cells for the next turn. A global visited bitmap is now sufficient: first discovery is at the earliest possible turn. Seeds already discovered for the current layer are all expanded; an older visited cell has already exposed its free and paid moves at no later turn. Marking paid outcomes before completing the six closure would not justify this argument.

If cell+6≥N, a six wins in the current turn; any winning smaller face implies this condition, so no win is missed. When the check is false, every smaller face index remains strictly below N and within land. The N+1 uint32 land entries and reserved N uint32 queue slots use O(N) bytes; the bitmap has floor(N/64)+1 uint64 words to cover the indexed endpoints. Input has4096 bytes. Every nonterminal resting cell enters the queue at most once; time O(I+6N)=O(I+N), auxiliary space O(N). For N≤200000, cell+6 and turn counters fit native integers.

All five simple sources and their comments remain. Paired measurements are unchanged: basic C++#11328352 0.14 s/2740 KB, optimized C++#11315428 0.015 s/1196 KB. The saved observations do not prove portable runtime ratios. Go, Java, Python and Rust already have accepted basic versions that cover their fast sets; identical copies are unnecessary.

## Language notes

All five families follow shared [rating criteria](../../RATING_CRITERIA.md): ordinary top10 OR top15%, shared ties and percentages rounded up. With1–10 eligible foreign submissions on the EXACT compiler, reference first/second/third REPLACES ranks, allowing15% regression and at least one displayed time tick. Our memory<1024 KB is waived; otherwise BOTH metrics apply. Exclude our author and foreign times<0.015 s before selecting cohorts; floor only our faster times. No first-place,30%-gain or missing-rival shortcut.

Current Go has TWO exact1.14 rivals: SECOND#11208308 at0.171 s/15132 KB, limits0.19665 s/17401.80 KB; our0.156 s/8952 KB passes BOTH. Java has FOUR exact1.8 rivals: THIRD#11170928 at0.203 s/13948 KB, limits0.23345 s/16040.20 KB; our0.171 s/6876 KB passes BOTH. Rust has TWO exact1.75 rivals: SECOND#10982993 at0.062 s/11200 KB, limits0.078 s/12880.00 KB; our0.062 s/7856 KB passes BOTH. These use the small-cohort rule, not ordinary ranks. Python has26 exactCPython3.12 rivals (plus5 current-family PyPy): ordinary time7/32 and memory4/32 both pass top10; the minimum top15% cutoff is5. Thus its existing CPython0.296 s/21880 KB also passes.

The three stars on Go, Java and Python were stale and are removed consistently from all four tables; their verified current sources meet the applicable criteria, without a qualitative exception. C++ optimized1196 KB requires BOTH metrics and passes time1/70/memory2/70. Basic C++2740 KB fails time40/70/memory13/70 and remains a teaching version. Go retains its existing verified Accepted-archive source binding, while the other five files have exact receipts; none is relabeled as a newly submitted source. All IDs, compilers, time/memory pairs and simple files are preserved. This is a cached comparison, not a live ranking. No manual-review ledger update is needed.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [2194_bfs.cpp](2194_bfs.cpp) | G++ 13.2 x64 | bfs | O(I+N) | AC | 0.14 s | 2740 KB | 11328352 |
| [2194_bfs.go](2194_bfs.go) | Go 1.14 x64 | bfs | O(I+N) | AC | 0.156 s | 8952 KB | 11295296 |
| [2194_bfs.java](2194_bfs.java) | Java 1.8 | bfs | O(I+N) | AC | 0.171 s | 6876 KB | 11328354 |
| [2194_bfs.py](2194_bfs.py) | Python 3.12 x64 | bfs | O(I+N) | AC | 0.296 s | 21880 KB | 11328355 |
| [2194_bfs.rs](2194_bfs.rs) | Rust 1.75 x64 | bfs | O(I+N) | AC | 0.062 s | 7856 KB | 11328356 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [2194_bfs_optimized.cpp](2194_bfs_optimized.cpp) | G++ 13.2 x64 | bfs | O(I+N) | AC | 0.015 s | 1196 KB | 11315428 |
