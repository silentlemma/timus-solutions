# 1795. Husband in a Shop

[Timus 1795](https://acm.timus.ru/problem.aspx?space=1&num=1795) · difficulty 253 · simulation

Original problem by Andrew Gein, from the Ural Regional Team Programming Contest 2010.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

**Current source verification.** The current solution tables below now use source-verified Accepted receipts for the revised files. Earlier review notes mentioning pending submissions or historical table pairs describe the checkpoint before resubmission; those pending-Accepted statements are superseded by this verification. Time and memory in each current row come from its single listed submission. Separate simple versions are retained for clarity and are not optimization targets.

## Task

A shop has m products in given amounts, and n husbands stand in line
before Mark, each wanting some amount of one product. At the counter,
which takes a minute, a husband buys his amount if there is enough, or
leaves if the product is absent or gone. If there is some but not
enough, he lets the next person ahead and calls home, standing second;
told to take the rest, he comes back and buys it all if the amount is
unchanged, leaves if nothing is left, and otherwise lets one more
person ahead and calls again. How many minutes pass before Mark reaches
the counter?

Time limit: 1.0 second. Memory limit: 64 MB. Each phone call takes half a minute and finishes during the next customer's one-minute counter visit; do not add another half-minute to the answer.

## Input

The first line contains m (1 ≤ m ≤ 1000), followed by m lines `amount of name` describing the initial stock. The next line contains n (1 ≤ n ≤ 1000), followed by n descriptions in the same format, in queue order before Mark. Each amount is an integer in 1..1000. Names are nonempty lowercase Latin strings of length at most20; initial shop names are pairwise distinct. A customer may request an absent product.

## Output

The number of minutes.

## Checking

Compare output tokens; extra whitespace does not matter.

## Examples

### Example 1

Input:

```
2
4 of pears
2 of plums
4
6 of pears
1 of pears
5 of plums
1 of dates
```

Output:

```
7
```

## Solution

Keep each customer's original request and the positive stock amount quoted at their last call, initially -1. On every visit, increment the answer. If stock covers the original request, sell that amount; if stock equals the remembered amount, sell all of it; if stock is zero, the customer leaves. Otherwise remember the new amount and let exactly one person ahead. If no other customer remains, that person is Mark and counting stops. Stock never increases, so after a call it cannot later cover the larger original request; the conditions implement the stated rules exactly. Queue order and stock are preserved after every transition, proving the simulation correct.

There are at most 2n visits. Group transitions at a calling customer A. If the next customer B leaves, one call is charged to one departure. If B also calls, neither call changes stock: A now buys all their quoted stock and leaves, then B also leaves (their product is either unchanged or emptied by A). Thus two calls can be charged to two departures. Noncalling visits are departures; the only final unpaired call lets Mark ahead. In particular there cannot be quadratically many calls. The simple Go source still copies the remaining queue on a call, costing O(n²) total copying in the worst case; this is not cubic. The other simple queues insert at position1 in constant time, so their counter simulation takes O(n) operations, excluding map lookup.

Write P=m, C=n, K=P+C and I for physical input bytes; names have bounded length20. Simple C++ uses an ordered map, including zero entries for absent products, and takes O(K log(K+2)+I). Simple Go has expected O(C²+P+I) time; the other hash-map bases have expected O(K+I). A conservative collision worst-case bound is O(K²+I) for those hash-map bases. Live queue/map storage is O(K); Python tokens and both Rust whole-input readers additionally require O(I) input storage. Go may allocate O(C²) queue-copy elements cumulatively; this is allocation volume, not a claim that all copies remain live.

In the own example, label customers A,B,C,D in input order. Visits are A(call about4 pears), B(buys1), A(call about3), C(call about2 plums), A(buys3), C(buys2), D(absent dates): seven minutes. A caller with one customer still waiting must let that customer ahead, rather than immediately finishing at Mark.

Independent tests use an explicit Mark sentinel and change the requested amount after each phone call, instead of duplicating the stored last-seen-state implementation. Exhaustive small inventories and queues, repeated calls, two successive callers, unknown names and maximal fixtures check the same semantics and the visit bound.

## Optimized solutions

All six compact sources keep the same linear-visit simulation but resolve product names only during input. Zero ID represents an absent product; a front index and adjacent swaps avoid queue-copy allocations. Java stores customer order separately from its product/request/seen arrays. C++ ordered-map input costs O(K log(P+2)+I). The reserved unordered_map C++ variant and Go/Java/Python/Rust ID hash maps have expected O(K+I) time, with conservative collision worst-case O(KP+I); do not label them all ordered-map implementations. Simulation after name resolution is O(C), independently of the hash table.

Compact C++ reads with scanf, the hashing C++ source has a4096-byte fread buffer, and Go/Java/Python read descriptions incrementally by line. Compact Rust still reads the ENTIRE input String and borrows map keys from it: O(P+C+I) storage, not elimination of full-input retention. Other compact sources need O(P+C) structural storage plus fixed/line input buffers. All names have length≤20 and line-based parsers use the stated description-per-line format.

The unchanged hashing C++ source #11326987 has0.015s/264KB. The older ordered-map C++ #11308816 has0.031s/272KB versus historical base0.031s/552KB; lower memory alone does not make its time target pass. Unchanged compact Go #11308817:0.031s/1132KB versus historical base0.046s/6376KB; Java #11308818:0.093s/1076KB versus0.125s/4688KB; Python #11308814:0.078s/612KB versus0.078s/1100KB; Rust #11308820:0.031s/508KB versus0.062s/632KB. These are displayed judge observations, not isolated proof of acceleration; one tick can fluctuate.

The five simple sources retain all their executable logic and explanatory comments; only the misleading Mark comment was clarified. Their table IDs and measurements describe the historical Accepted bytes, pending fresh Accepted for the new comment bytes. No historical measurement is transferred to a changed source. All six compact sources remain byte-identical to their own Accepted evidence.

## Language notes

Apply the shared [criteria](../../RATING_CRITERIA.md): top10 OR top15% for all families, time alone below1024KB; at1–10 exact-compiler peers use the prescribed reference and the larger of relative and one-tick time allowances. Foreign times below0.015s are excluded; there is no separate first-place or30% improvement requirement. The following are cached comparisons, not live fetched ranks.

C++ has53 current peers: hashing time1/54 passes, older ordered-map compact47/54 fails and keeps its star, historical teaching base47/54 fails. At their memories below1024KB compare only time. Go has ONE exact peer #9237662,0.062s/1432KB, caps0.078s/1646.80KB. Historical base0.046s/6376KB fails memory; unchanged compact0.031s/1132KB passes BOTH and supplies coverage. This is not an empty1/1 cohort.

Java has51 peers: historical base time13/52 and memory23/52 fail; unchanged compact time2/52 and memory6/52 pass BOTH. CPython has TWO exact peers (not all nine Python-family entries, seven of which are PyPy); second #10597733,0.203s/808KB gives caps0.23345s/929.20KB. Historical base0.078s/1100KB fails memory; compact0.078s/612KB compares only time and passes. These compact sources supply fast Java and Python coverage; readable bases are preserved.

Rust has no current peer but one same-family Rust1.45 fallback. Historical base time2/2 and unchanged compact time1/2 pass ordinary top10 by time alone below1024KB; the sparse EXACT-compiler override does not apply to that fallback. Compact Rust supplies unchanged exact-source evidence while the base comment awaits resubmission. Five simple comment revisions are tracked separately for fresh Accepted; no unavailable numeric rank or qualitative approval is invented.

## Solutions

The simple table includes the preferred teaching sources and preserved Accepted alternatives. The language notes identify the preferred base for each family.

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1795_simulation.cpp](1795_simulation.cpp) | G++ 13.2 x64 | simulation | O(K log(K+2)+I) | AC | 0.015 s | 556 KB | 11333869 |
| [1795_simulation.go](1795_simulation.go) | Go 1.14 x64 | simulation | Expected O(C²+P+I); worst O(K²+I) | AC | 0.031 s | 6256 KB | 11333234 |
| [1795_simulation.java](1795_simulation.java) | Java 1.8 | simulation | Expected O(K+I); worst O(K²+I) | AC | 0.125 s | 4616 KB | 11333871 |
| [1795_simulation.py](1795_simulation.py) | Python 3.12 x64 | simulation | Expected O(K+I); worst O(K²+I) | AC | 0.093 s | 1016 KB | 11333866 |
| [1795_simulation.rs](1795_simulation.rs) | Rust 1.75 x64 | simulation | Expected O(K+I); worst O(K²+I) | AC | 0.031 s | 632 KB | 11333951 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1795_hashing_simulation.cpp](1795_hashing_simulation.cpp) | G++ 13.2 x64 | hashing, simulation | Expected O(K+I); worst O(KP+I) | AC | 0.015 s | 264 KB | 11326987 |
| [1795_simulation_optimized.cpp](1795_simulation_optimized.cpp) \* | G++ 13.2 x64 | simulation | O(K log(P+2)+I) | AC | 0.031 s | 272 KB | 11308816 |
| [1795_simulation_optimized.go](1795_simulation_optimized.go) | Go 1.14 x64 | simulation | Expected O(K+I); worst O(KP+I) | AC | 0.031 s | 1132 KB | 11308817 |
| [1795_simulation_optimized.java](1795_simulation_optimized.java) | Java 1.8 | simulation | Expected O(K+I); worst O(KP+I) | AC | 0.093 s | 1076 KB | 11308818 |
| [1795_simulation_optimized.py](1795_simulation_optimized.py) | Python 3.12 x64 | simulation | Expected O(K+I); worst O(KP+I) | AC | 0.078 s | 612 KB | 11308814 |
| [1795_simulation_optimized.rs](1795_simulation_optimized.rs) | Rust 1.75 x64 | simulation | Expected O(K+I); worst O(KP+I) | AC | 0.031 s | 508 KB | 11308820 |

\* Accepted; the rating target is not yet met. This version may be optimized further.
