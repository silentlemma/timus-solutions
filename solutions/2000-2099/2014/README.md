# 2014. Credit Debt from Out-of-Order Transactions

[Timus 2014](https://acm.timus.ru/problem.aspx?space=1&num=2014) · difficulty 547 · segment_tree

Original problem by Nick Burlakov, prepared by Olga Soboleva, from the NEERC 2014 Eastern Subregional Contest.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

Cash and credit balance initially equal zero. Income adds cash. Spending
uses available cash first; any shortfall decreases the credit balance.
Later income stays as cash and does not repay credit. Transaction
reports arrive in arbitrary order, but their timestamps specify when
they happened. After every received report, recompute the credit balance
using only the known reports in chronological order. Output zero or a
negative debt balance.

## Input

First `n`, `1 ≤ n ≤ 100,000`. Each next line contains a signed amount
`−c` or `+c`, `1 ≤ c ≤ 50,000`, followed by a timestamp `dd.MM hh:mm`.
All timestamps belong to one non-leap year and are distinct. Reports are
listed in receipt order. Time limit 1 second, memory 64 MB.

## Output

Print `n` integers, one per received report: the currently reconstructed
credit balance. Do not take its absolute value. Unique integer tokens
are compared token by token.

## Checking

Outputs are compared token by token.

## Examples

```
5
-9 04.03 10:10
+4 01.03 12:00
+8 02.03 13:00
-10 05.03 14:00
+20 06.03 15:00
```

```
-9
-5
0
-7
-7
```

Our March reports first imply debt -9, then earlier income changes it to -5, and the next earlier income leaves cash 3 with no debt. Spending 10 later creates debt -7. The last income adds cash 20 while the credit balance stays -7.

## Solution

For chronological cumulative amount `S`, let `D` be the smallest prefix
sum seen, including the empty prefix zero. Then credit balance is `D`
and cash is `S−D`. Initially both identities hold. Income raises `S` and
cash without lowering the minimum. An affordable expense leaves `D`
unchanged; an unaffordable one makes the new `S` smaller than `D`,
spends all cash and sets the new debt to that smaller value. This proves
the identities and reduces the answer to a minimum prefix sum.

Read all timestamps and sort the event indices chronologically. A
numeric key ordered by month, day, hour, minute suffices; sorting the
literal day-first date string does not. Assign each event a rank. Build
a segment tree on these ranks, initially all zero. Future reports
contribute zero: pre-reading their coordinates does not use their
amounts. Process events in receipt order, setting each leaf to its
signed amount and printing the root's minimum prefix.

A segment stores total sum `S` and minimum prefix `P`, with empty prefix
included. For left part A followed by right part B, combine as
`S=A.S+B.S` and `P=min(A.P,A.S+B.P)`. Every prefix either ends inside A
or contains all of A and a prefix of B, so this rule is exact. A leaf of
amount `v` stores `(v,min(0,v))`; an unseen or padded leaf stores
`(0,0)`. Induction over the tree proves each node's summary. Therefore
every root after an update describes exactly the currently known
chronological sequence, and the cash/debt identity proves the printed
balance correct.

Sorting and all updates take `O(n log n)` time; the iterative tree and
input arrays use `O(n)` space. Totals and debt can reach magnitude
`100,000·50,000=5,000,000,000`, so use 64-bit integers. An alternative
is lazy suffix addition over chronological prefix balances, maintaining
their global minimum.

The teaching C++ tree assigns a leaf to each possible minute key, ordered by month, day, hour and minute. On each report, write the amount directly to that leaf and combine sums and minimum prefixes up to the root. The root gives the debt immediately. Unused keys and padding have zero amounts, which preserve all prefix minima. The minute key uses U = 12 × 32 × 24 × 60 slots. The tree array occupies 32 MiB. With fixed calendar storage and N reports, time is O(U + N log U) and space is O(U).

## Optimized solutions

The new C++/Go files keep chronological sorting and minimum-prefix segment summaries. Pack timestamp, original receipt index and amount+50000 into a uint64: index and amount code each need17 bits; the minute key uses fewer than20, so the whole record fits54 bits. The rank array restores receipt order; pre-read future amounts remain inactive until their turn. A power-of-two tree stores each leaf as one int32 amount, and only internal nodes get int64 sum and minimum-prefix pairs. Recompute the lowest parent directly from its two leaves, then merge internal summaries normally. This avoids wide redundant leaf summaries and retained input/output strings or result lists. Padded leaves stay zero; handle a single event directly. Totals up to5×10^9 require int64 even though individual amounts fit int32. Time O(N log N), space O(N), including packed sorting/ranks; bounded streaming I/O. All simple versions remain; Java/Python/Rust reuse admitted files, with the original Python interpreter PyPy3.10.

The unchanged accepted bases [2014_segment_tree.java](2014_segment_tree.java), [2014_segment_tree.py](2014_segment_tree.py) and [2014_segment_tree.rs](2014_segment_tree.rs) cover the fast set without identical copies, under distinct parts of the shared [rating criteria](../../RATING_CRITERIA.md). Java #11328334 (0.265 s / 14584 KB) passes the ordinary rule at saved time rank 1/28 and memory rank 2/28. PyPy 3.10 x64 #11295869 (0.390 s / 21900 KB) has one rival on that exact interpreter: #11240655, 0.546 s / 23900 KB. The mandatory one-rival override uses that same submission for both metrics; its caps are 0.62790 s and 27485.00 KB, and our pair passes both. Rust 1.75 x64 #11292518 (0.046 s / 10268 KB) likewise has one exact-compiler rival, #11235004 (0.109 s / 10428 KB), with caps 0.12535 s and 11992.20 KB; both pass. Displayed ranks do not replace these mandatory sparse comparisons. All three memories exceed 1024 KB, so neither metric is waived. Ordinary top ten or top 15%, the specified small-cohort reference/tick rule and memory waiver below 1024 KB are shared by all families. Foreign times below 0.015 s are excluded before counting/selection; only our own faster times are floored.

## Language notes

These notes describe the simple implementations.

Receipt order differs from transaction order. Later income does not
repay existing debt, while newly discovered earlier income can revise
it. Include prefix zero, keep the debt negative, and use month before
day in the key. Unique timestamps mean point assignment is sufficient.
Python uses a rank array and parallel tree lists; it runs under PyPy:
under CPython 3.12 it exceeds the time limit on the judge's test 15,
while PyPy 3.10 is accepted in 0.39 s. C++, Go, Java and Rust use wide
sums. Java sorts primitive packed key/index pairs in a long array,
avoiding boxed indices; the packing also uses 64-bit arithmetic. Parsers
handle both signs and the date/time separators.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [2014_segment_tree.cpp](2014_segment_tree.cpp) | G++ 13.2 x64 | segment_tree | O(n log n) | AC | 0.140 s | 6820 KB | 11292513 |
| [2014_segment_tree.go](2014_segment_tree.go) | Go 1.14 x64 | segment_tree | O(n log n) | AC | 0.093 s | 10724 KB | 11292514 |
| [2014_segment_tree.java](2014_segment_tree.java) | Java 1.8 | segment_tree | O(n log n) | AC | 0.265 s | 14584 KB | 11328334 |
| [2014_segment_tree.py](2014_segment_tree.py) | PyPy 3.10 x64 | segment_tree | O(n log n) | AC | 0.390 s | 21900 KB | 11295869 |
| [2014_segment_tree.rs](2014_segment_tree.rs) | Rust 1.75 x64 | segment_tree | O(n log n) | AC | 0.046 s | 10268 KB | 11292518 |
| [2014_segment_tree_prefix_sums.cpp](2014_segment_tree_prefix_sums.cpp) | G++ 13.2 x64 | segment_tree, prefix_sums | O(U + N log U) | AC | 0.14 s | 17048 KB | 11315932 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [2014_segment_tree_optimized.cpp](2014_segment_tree_optimized.cpp) | G++ 13.2 x64 | segment_tree | O(N log N) | AC | 0.062 s | 3444 KB | 11315777 |
| [2014_segment_tree_optimized.go](2014_segment_tree_optimized.go) \* | Go 1.14 x64 | segment_tree | O(N log N) | AC | 0.078 s | 4692 KB | 11315779 |

\* Accepted; Go’s numerical ranking is unknown, not a measured failure: no eligible foreign result exists on current or older compiler versions. The audit separately applies a source-bound qualitative algorithm approval to Go #11315779 against C++ #11315777 and the unchanged English statement. That existing record comes from model-assisted review with manual exception adjudication, and claims neither an individual manual proof nor a numerical rank. The existing marker is retained while numerical evidence is unavailable.
