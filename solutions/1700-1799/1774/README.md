# 1774. Barber of the Army of Mages

[Timus 1774](https://acm.timus.ru/problem.aspx?space=1&num=1774) · difficulty 519 · matching

Original problem by Magaz Asanov, from the XV Open USU Championship.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

**Current source verification.** The current solution tables below now use source-verified Accepted receipts for the revised files. Earlier review notes mentioning pending submissions or historical table pairs describe the checkpoint before resubmission; those pending-Accepted statements are superseded by this verification. Time and memory in each current row come from its single listed submission. Separate simple versions are retained for clarity and are not optimization targets.

## Task

n people each need two shaves, at two different whole minutes within
their stay: person i arrives at minute tᵢ and stays sᵢ minutes, so the
minutes tᵢ to tᵢ + sᵢ − 1 are allowed. At most k people can be shaved in
one minute. Decide whether everyone can be shaved and give the two
minutes for each.

Time limit: 0.5 seconds. Memory limit: 64 MB.

## Input

n and k (1 ≤ n, k ≤ 100), then tᵢ and sᵢ for each person
(0 ≤ tᵢ ≤ 1000, 2 ≤ sᵢ ≤ 1000).

## Output

`No`, or `Yes` and for each person two minutes pᵢ < qᵢ. Any fitting
schedule is accepted.

## Checking

The repository constructive checker trusts the expected/reference feasibility flag: if it is No, only the single exact token No passes. Otherwise require exact Yes and exactly2n integer minute tokens. It checks tᵢ≤pᵢ<qᵢ≤tᵢ+sᵢ−1 in input order and load≤k at every minute; any valid schedule passes, not just the displayed one. Whitespace is ignored; Python int parsing allows signs/leading zeroes, but fractions, wrong case, extra/missing tokens and invalid schedules fail. No numerical tolerance applies. The checker does not independently prove No; fixture feasibility is additionally verified by a separate uncompressed-minute assignment oracle.

## Examples

### Example 1

Input:

```
2 1
2 4
3 2
```

Output:

```
Yes
2 5
3 4
```

### Example 2

Input:

```
3 1
0 5
0 5
0 5
```

Output:

```
No
```

## Solution

This is a flow problem: each person sends 2 shaves, each minute takes
at most k, and a person can send at most one shave to each minute of
their stay. Minutes between two consecutive arrival or leaving times
see the same people, so they merge into blocks: a block of L minutes
takes at most k·L shaves, and at most min(L, 2) from one person. With
at most 2n − 1 blocks the network is small, and Dinic's algorithm finds
the maximum flow; everyone is shaved exactly when it is 2n.

Inside a block the shaves are dealt round its minutes in turn, the
shaves of each person one after the other. So two shaves of one person
in one block land on different minutes, as L ≥ 2 whenever a person
sends two there, and no minute gets more than k, since the block holds
at most k·L. The network has O(n²) edges and carries at most 2n
shaves, each found along a path in O(n²), so `O(n³)` in all.

Our first example forces the short visit to minutes3/4, leaving2/5 for the long visit at capacity1. The second has demand6 but only five unit-capacity minutes, so No.

Pitfalls:

- the two shaves of one person must be at different minutes, which a
  plain count per block would miss;
- the last allowed minute is tᵢ + sᵢ − 1, not tᵢ + sᵢ;
- the schedule is not unique, so the checker tests the windows and the
  load of every minute.

Small cases are checked by exhaustive pair-choice search, and all current fixtures by an independent minute-level residual assignment oracle. The retained Python MAIN is checked against those results and every emitted schedule is validated. All retained sources pass the full fixture suite; these checks are distinct from historical judge performance.

The teaching C++ version creates a vertex for each minute from 0 through 1999. The source sends two units to each person. An edge of capacity one connects the person to every minute of the stay, and each minute sends at most k units to the sink. Integral flow of 2n therefore gives exactly two distinct valid minutes per person. Depth-first augmenting paths add one unit at a time. When no path remains, the flow is maximum. Read the chosen minutes directly from saturated person-to-minute edges. For E=n+2000+Σsᵢ forward edges, time is O(nE), space O(E).

## Optimized solutions

C++/Go/Java/Rust keep endpoint-compressed Dinic and cyclic recovery. At most2n distinct endpoints give B≤2n−1 blocks and n+B+2≤301 vertices. With at most nB person/block edges, the forward count is nB+n+B; including reverse entries and two sentinels gives2(nB+n+B+1)≤40400. Thus all node/edge indexes and levels fit16bits. C++/Go/Rust use three-field unsigned16 edge records, Java parallel char arrays. Each sink capacity is min(kL,2n), applied before narrowing: no full solution needs more than2n≤200 units. Residual updates preserve each forward/reverse pair’s total capacity, so reverse capacities also stay≤200.

Count eligible edges before allocating, replace adjacency lists by heads/next fields, and reuse BFS/level/current-edge arrays. The2001-entry endpoint table scans0..2000 instead of sorting/maps. Recover flow from reverse capacities, using a fixed two-element temporary (Java allocates that small array per person); no extra per-edge recovery links. Within a block, a person’s at most min(L,2) consecutive cyclic positions are distinct. Total assigned≤kL implies each minute gets at most ceil(total/L)≤k. Sorting each two-time pair gives the required order.

Each successful augmentation sends at least one integer unit, at most2n total. Across each phase current-edge cursors traverse O(E) edges, successful paths cost O(V) each and at most2n phases are useful. Hence O(nE+nV)=O(n³), with O(n²) graph space and O(n) recursion/BFS state. This bounded-flow argument is tighter than using generic Dinic O(V²E). The fixed endpoint scan adds2001 steps. Simple sources are preserved; Python uses the same compressed model in its base.

## Language notes

All compressed bases use O(n²) residual graph/recovery-link storage. Python and Rust retain the full physical input I; Python also materializes tokens/integers, so add O(I). Compact Rust likewise retains input I; compact Go uses4096-byte bufio input, Java4096-byte buffered input. Go/Java/Rust build O(n) output with initial reserve1200; it is a growable reserve, not a hard limit. C++ prints pairs directly. The separate teaching1774_flow.cpp uses2000 minute vertices, E=n+2000+Σsᵢ forward edges, unit DFS augmentations: O(nE) time/O(E) space. Its output reads saturated minute edges in increasing order.

Use shared [criteria](../../RATING_CRITERIA.md): top10 OR top15%, time alone below1024KB, sparse reference instead of ranks with1–10 exact-compiler peers, greater relative/one-tick time allowance, excluding foreign times below0.015s. Current cache: C++26peers, compressed base560KB time1/27 passes; direct-minute base3584KB time1/27 memory4/27 also passes. Java9exact peers, third#6545434(0.109s/11172KB), limits0.12535s/12847.80KB: base0.14s fails time, historical compact0.093s/572KB meets time alone. CPython hasONE exact peer#10760980(0.234s/12768KB), not both Python/PyPy entries: limits0.26910s/14683.20KB, unchanged base0.078s/3972KB passes BOTH. No duplicate Python file is needed.

Go/Rust have no foreign result even after language fallback; neither an empty sample nor a historical star proves a numeric place. Their prior qualitative compact reviews are held because four compact sources now add English comments documenting16-bit bounds; both candidate and compact C++ reference require fresh exact-source Accepted. All table IDs/time/memory pairs remain historical measurements of their prior source bytes. The six unchanged simple files retain their own Accepted evidence. Comment-only revisions are locally checked and preserved for the next large submission batch; no old metrics are attributed to their new hashes.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1774_matching.cpp](1774_matching.cpp) | G++ 13.2 x64 | matching | O(n^3) | AC | 0.015 s | 560 KB | 11328295 |
| [1774_matching.go](1774_matching.go) | Go 1.14 x64 | matching | O(n^3) | AC | 0.031 s | 3476 KB | 11289701 |
| [1774_matching.java](1774_matching.java) | Java 1.8 | matching | O(n^3) | AC | 0.14 s | 3552 KB | 11328296 |
| [1774_matching.py](1774_matching.py) | Python 3.12 x64 | matching | O(n^3) | AC | 0.078 s | 3972 KB | 11328297 |
| [1774_matching.rs](1774_matching.rs) | Rust 1.75 x64 | matching | O(n^3) | AC | 0.046 s | 960 KB | 11328298 |
| [1774_flow.cpp](1774_flow.cpp) | G++ 13.2 x64 | flow | O(nE) | AC | 0.015 s | 3584 KB | 11315880 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1774_matching_optimized.cpp](1774_matching_optimized.cpp) | G++ 13.2 x64 | matching | O(n³) | AC | 0.015 s | 308 KB | 11333931 |
| [1774_matching_optimized.go](1774_matching_optimized.go) \* | Go 1.14 x64 | matching | O(n³) | AC | 0.031 s | 1016 KB | 11333391 |
| [1774_matching_optimized.java](1774_matching_optimized.java) | Java 1.8 | matching | O(n³) | AC | 0.109 s | 580 KB | 11334011 |
| [1774_matching_optimized.rs](1774_matching_optimized.rs) \* | Rust 1.75 x64 | matching | O(n³) | AC | 0.031 s | 304 KB | 11334012 |

\* Historical compact Go/Rust targets remain marked while new exact-source Accepted is pending; no numeric rank is established for these peerless languages.
