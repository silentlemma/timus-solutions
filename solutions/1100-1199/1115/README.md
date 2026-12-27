# 1115. Splitting lengths into rows of given total lengths

[Timus 1115](https://acm.timus.ru/problem.aspx?space=1&num=1115) · difficulty 409 · backtracking

Original problem from the first selection contest for the Bulgarian IOI team.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

There are `N < 100` items with integer lengths from 1 to 100 and
`M` rows (`1 < M < 10`) with given lengths. Split all items into the rows
so that the lengths in every row add up exactly to the row length; every
row gets at least one item. A split is known to exist. Print one.

Time limit: 1 second. Memory limit: 64 MB.

## Input

`N M`, then `N` lines with the item lengths, then `M` lines with the row
lengths.

## Output

For every row, in input order, two lines: the number of items in it and
their lengths.

## Checking

Output integers use ASCII decimal digits with an optional sign. The checker rejects underscores and non-ASCII digits before conversion; `python tests/test_checker.py` exercises these cases and accepts the stored valid answer. Line breaks are checked after newline normalization. A leading blank line or a record separator in place of a newline is rejected. Trailing whitespace is ignored.

Any valid split is accepted. The checker verifies that every row adds up
to its length and that the items used are exactly the given ones.

## Examples

### Example 1

Input:

```
6 3
2
3
4
5
6
7
7
9
11
```

Output:

```
2
2 5
2
3 6
2
4 7
```

## Solution

This is exact multi-way partitioning, so the complete search uses necessary pruning conditions. Initially it fills shorter rows first and tries longer items first. This order is a heuristic: for lengths [1,1,2,5], target 2 has two fillings while target 5 has only one. The readable implementations try interchangeable equal lengths once per position. The final row takes every remaining item.

Before filling a row, suffix bitsets record reachable sums: `reach[k] = reach[k+1] | (reach[k+1] << length)`. Every unfinished row must be reachable individually, and a selected item must leave a reachable remainder from the suffix after it.

The two budget checks below apply to the eight implementations other than optimized Python. All nine share the scaled-remainder test described after the restart policy.

Individual feasibility is not enough. For any divisor d, a row of remaining length r must receive at least `r % d` units from items whose lengths are not divisible by d: all other items contribute zero modulo d. Sum this lower bound for the unfinished part of the current row and every future row. Reject the branch if it exceeds the total length of such still-free items. Except in optimized Python, contributions are precomputed by item length; assignment subtracts a contribution and rollback restores it. Except in optimized Python, suffix sums of future row residues are rebuilt after each restart changes row order, so each recursive check is O(1). The bound is necessary for every d and cannot remove a valid partition. The length modulus is selected independently from the count modulus below. Candidates with no nondivisible ships are skipped: a common divisor supplies no pruning on a feasible input. Among the remaining candidates from 2 through 100, choose the smallest initial length slack, breaking ties by the smaller modulus.

The count modulus is chosen independently. For each eligible modulus d, create states 0 through d-1 and a unit edge `u -> (u+r)%d` for every nonzero residue r present among the original ship lengths. Allow unlimited reuse. BFS from zero gives `minimum_items[r]`, a lower bound on the number of nondivisible ships needed for residue r. This remains a relaxation when a type is exhausted: every real completion still gives a walk in the original graph. Choose the modulus with the smallest initial count slack: the nondivisible ship count minus the sum of these minima for all rows. Ties prefer a larger nondivisible pool, then a smaller modulus. At a partial row, its minimum plus the minima for future rows cannot exceed the remaining pool. Assignment and rollback update this count using the count modulus, independently of the length budget. In the versions with suffix arrays, each suffix uses its own modulus and is rebuilt after row-order permutations; recursive checks remain O(1). The two selected moduli may coincide.

Regression 09 has 98 ships and nine targets of 303. Modulo 5, the only nonzero types are nine ones and nine sevens. Each target has residue 3 and needs at least two such ships; with only eighteen available, every row must use exactly one of each. The length budget alone has slack, while the count budget immediately rejects branches that spend extra ones or sevens. A stored concrete partition proves feasibility.

Regression 08 has nine targets of 263 and 288 units in items not divisible by 33. Each row needs at least 32 of those units; every row must therefore use exactly 32. The aggregate bound exposes branches that overuse this shared resource even though every row is individually subset-feasible. The fixture includes a concrete valid partition and is checked structurally.

Regression 10 contains 99 ships and nine targets of 229: nine lengths 51, eighteen lengths 5 and twelve of each multiple of six from 6 through 36. Modulo 3 the only nonzero residue is 2. Obtaining residue 1 needs at least two such ships, not one, so all eighteen length-5 ships are tightly reserved. A branch spending five in one row is rejected because the other eight rows need sixteen. A stored feasible partition proves that the input is valid. The count rule actually selects modulus 6 here. Residues 3 and 5 need at least three ships to produce 1, so the 27 nonmultiples of six are also tightly reserved.

Regression 11 has 93 even-length ships and nine targets of 306. Selecting the common modulus 2 by length slack alone makes both original bounds vacuous. Regression 12 adds one length-1 ship and raises the first target to 307: modulus 2 is now eligible but its count bound is still weak. Independent count selection finds the tight modulo-10 pool: the first row needs three nondivisible ships and each other row needs two, exhausting the nineteen available. Both fixtures contain explicit valid partitions and exercise the complete implementations. On the 93-ship input the length and count rules choose 10 and 5 respectively. On the 94-ship input they choose 2 and 10.

The main search starts with 128 bounded attempts. These attempts each allow 256 subset-search calls. Failed attempts unwind assignments and capacities before deterministic permutations of rows and item-length order. A final unrestricted search preserves completeness: reaching a budget never means no partition exists. Output rows retain their input indices. All nine current implementations are tested on thirteen stored cases and five declared generator cases.

After the first failed bounded search (the preliminary trial in optimized Python), the next attempt also checks scaled remainders. For each distinct ship length d and each 1 ≤ k < d, define f(x) = (k·x) mod d. Splitting a total into two parts can only increase the sum of f, by zero or d. If the fleet and the row targets have the same positive sum of f, every split in a valid partition must preserve that sum. Add all such functions into a single score table. When taking length x from a remainder t, require score(t) = score(x) + score(t−x). Increases cannot cancel. With largest target L and D=100, this one-time step costs O(D²(N+M+L)) time and O(L+D) extra space.

Regression 13 has nine rows of 257 and 99 ships. The 18 ships of length 65 and nine of length 97 must be shared evenly. For (k,d) = (1,65), two 97s already contribute 64, above the row residue of 62. Each row therefore needs exactly one 97. For (3,97), the residue of 257 is 92 and each 65 contributes 1. Three 65s cannot fit alongside a 97, so each row gets two 65s and 30 units in small ships. Both sums are tight, and the fixture includes a valid partition.

Let B be the bit capacity used by an implementation and W its storage-word width. A conservative search bound is O(M^N*N²*ceil(B/W)) time and O(M*N*ceil(B/W)) words plus search state. The basic C++, Go, Java and Rust bitsets reserve B=10000; Python uses dynamic integers, and optimized implementations can use smaller query-dependent capacities. For D=100, scanning all candidate moduli and running their BFS adds O(D*(N+M)+D³) initialization work and O(D+M) state in the queue-based versions. Only the current candidate and best distance tables are retained. The worst case remains exponential. Whole-input Python and Rust readers additionally retain O(I) input storage; parser/output buffers are separate from the search bound.

## Optimized solutions

Optimized Python keeps one owner per ship and pairs each target with its original index. A preliminary trial allows 256 subset-search calls before allocating the score table. On failure it restores the owners and starts the 128 bounded attempts with scaled remainders. Using just this table for aggregate pruning avoids the length and count budgets and the BFS, but may visit more branches on some inputs. Full integer suffix bitsets check all unfinished targets and every chosen remainder. After each failed main trial the rows rotate and the ship order changes deterministically using a 16-bit mask for modular wraparound. Equal lengths stay adjacent. The last search has no call limit and retains completeness.

Optimized C++ stores only the 64-bit words needed for the current queries. A future target t can use the complementary subset sum total-t; the current row retains its full target for reconstruction. Optimized Java similarly uses flat long suffix tables, reuses separate storage and free-index arrays at each recursion depth, and clears reused cells. Its primitive insertion ordering and 1024-byte raw input/output avoid boxed sorting and Scanner overhead.

Optimized Go keeps all suffix bitsets in one contiguous allocation and sizes each suffix to the largest remaining row target. Positive lengths let it discard sums above the queries. Specialized insertion ordering, bounded token input and numeric output avoid reflection and temporary string lists. All variants retain the same necessary residue bound, deterministic bounded restarts and complete final search.

The selected optimized C++ receipt ties its readable base in normalized time and uses less memory. The selected optimized Go receipt records lower time and memory than its readable base. The selected optimized Java receipt records lower time and memory than its readable base. The selected optimized Python receipt records lower time and memory than its readable base. These are paired source-matched observations, subject to judge noise; they do not isolate the effect of an individual implementation change.

## Language notes

Readable versions remain available in all five families. Python uses integer bitsets; the basic native implementations retain explicit fixed-capacity suffix bitsets. C++ and Java optimized queries may use complementary sums; Go uses the largest remaining target. Compare the source-matched pairs in the tables using the shared [rating criteria](../../../docs/RATING_CRITERIA.md). Receipt identifiers and current time/memory measurements appear only there.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1115_backtracking.cpp](1115_backtracking.cpp) | G++ 13.2 x64 | backtracking | O(M^N * N^2 * ceil(B/W)) worst case | AC | 0.015 s | 432 KB | 11346099 |
| [1115_backtracking.go](1115_backtracking.go) | Go 1.14 x64 | backtracking | O(M^N * N^2 * ceil(B/W)) worst case | AC | 0.031 s | 1840 KB | 11346101 |
| [1115_backtracking.java](1115_backtracking.java) | Java 1.8 | backtracking | O(M^N * N^2 * ceil(B/W)) worst case | AC | 0.156 s | 4624 KB | 11346102 |
| [1115_backtracking.py](1115_backtracking.py) | Python 3.12 x64 | backtracking | O(M^N * N^2 * ceil(B/W)) worst case | AC | 0.109 s | 1136 KB | 11346105 |
| [1115_backtracking.rs](1115_backtracking.rs) | Rust 1.75 x64 | backtracking | O(M^N * N^2 * ceil(B/W)) worst case | AC | 0.015 s | 792 KB | 11346098 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1115_backtracking_optimized.cpp](1115_backtracking_optimized.cpp) | G++ 13.2 x64 | backtracking | O(M^N * N^2 * ceil(B/W)) worst case | AC | 0.015 s | 248 KB | 11346100 |
| [1115_backtracking_optimized.java](1115_backtracking_optimized.java) | Java 1.8 | backtracking | O(M^N*N^2*ceil(B/64)) worst case; exponential | AC | 0.109 s | 532 KB | 11346111 |
| [1115_backtracking_optimized.go](1115_backtracking_optimized.go) | Go 1.14 x64 | backtracking | O(M^N * N^2 * ceil(B/W)) worst case | AC | 0.015 s | 896 KB | 11346097 |
| [1115_backtracking_optimized.py](1115_backtracking_optimized.py) | Python 3.12 x64 | backtracking | O(M^N * N^2 * ceil(B/W)) worst case | AC | 0.093 s | 916 KB | 11346109 |
