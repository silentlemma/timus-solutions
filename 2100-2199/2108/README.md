# 2108. Closing a set of figures under wish rules

[Timus 2108](https://acm.timus.ru/problem.aspx?space=1&num=2108) · difficulty 461 · bitmask

Original problem by Kirill Borozdin, from the Ural FU Junior Championship 2016.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

There are n collectible figures. Each of m wishes says: once all figures
of a set A are owned, all figures of a set B are wanted too. Starting
from the figures already owned, find the smallest set that satisfies
every wish, that is, the set reached by granting wishes until nothing new
is wanted. The limits are 0.9 seconds and 64 MB.

## Input

The first line contains integers n,m,1 ≤ n ≤ 1000,0 ≤ m ≤ 4000. The next m lines each contain two sets A,B separated by a space; the final line is the initial set. Every set is a string of EXACTLY n zeroes/ones. Figure i, numbered 1..n from LEFT to RIGHT, is present iff character i is 1;0 means absent. Empty sets are all-zero strings, not omitted fields. The output is the union of initially owned and newly obtained figures, not just the purchases.

## Output

The final set in the same format.

## Checking

Local judging is exact: run_tests.same compares COMPLETE actual and expected strings after rstrip(). Only whole-output trailing whitespace is ignored. Leading whitespace, internal spaces, reversed character order, extra output and omitted leading zeroes remain significant. Print exactly n bits in the input position order; no numerical tolerance.

## Examples

### Example 1

Input:

```
7 6
0000000 0010000
0010000 0000100
1000100 0101000
0000010 0000001
0000001 0000010
0101000 0000000
1000000
```

Output:

```
1111100
```

## Solution

A set that satisfies every wish and contains the owned figures has to
contain every figure that some chain of wishes leads to, and the set of
exactly those figures satisfies every wish. So repeat passes over the
wishes: a wish whose A is inside the owned set adds B. A pass that adds
nothing ends the process, and every other pass adds at least one figure,
so there are at most n + 1 passes.

Let Q=ceil(n/64). Each native set test/union takes up to Q word operations, not n/64 without rounding. With I input bytes, a complete conservative bound for repeated-pass C++/Go/Java/Rust is O(I+n+(n+1)*m*Q), including m=0 reading/output. Each productive pass gains a figure; one final pass terminates. Simple C++/Go/Rust skip fired wishes, whereas simple Java may recheck enabled ones; the same bound covers both. Packed storage plus flags/rows/output is O(m*Q+m+n); simple Go/Rust additionally retain O(I) full input. C++ keeps one text token, Java a fixed 65536-byte reader. These bounds describe the simple native versions, not the Python segment tree.

In the own example initial figure 1 and the empty prerequisite activate figure 3, then 3 activates 5. Having 1 and 5 activates 2 and 4. The cycle 6→7→6 has no seed and stays absent; the last wish has an empty result. The least final set is figures 1..5:1111100.

## Optimized solutions

Formatting-only accepted revisions: `2108_bitmask.py` #11327499. Each table row uses that exact file revision and its own paired time/memory; no performance improvement is attributed to formatting.

`2108_graphs_bitmask.cpp`. Keep the packed prerequisite-to-rule bitsets, missing counters and once-only figure queue. Only the C++ input buffer grows to 64 KiB, reducing refills on dense rule strings; closure logic and bounded arrays are unchanged. Empty prerequisites still fire after all rules are read. Time including input stays O(nm+n+m); packed matrices use O(n ceil(m/64)+m ceil(n/64)) words plus counters and queue. The buffer trades memory for fewer input refills, without a new algorithm.

Exact-source G++ 13.2 x64 Accepted #11326657: 0.062 s / 1140 KB. Saved 2026-11-20 compiler comparison: time 5/46, memory 3/46; top-ten targets pass in both metrics, so no asterisk. At least 1024 KB: both time and memory ranks are required and pass. Previous optimized run #11315229: 0.093 s / 1080 KB. These are independent paired runs; the new recorded memory is higher. The retained teaching C++ source's own current Accepted #11294887 is 0.046 s / 1808 KB; its algorithm is unchanged.

The new C++, Go and Rust versions transpose prerequisite sets into packed bitsets of rules per figure and keep a missing-prerequisite count per rule. Queue each newly acquired figure exactly once. Processing it decrements the rules containing it; a count reaching zero fires that rule once and queues its previously unowned consequences. Empty prerequisites fire after reading all input. This computes the least closure: only enabled rules add figures, and at termination every enabled rule has fired. No rule or figure is repeatedly rescanned in closure rounds. Including input, time is O(nm+n+m); packed storage is O(n⌈m/64⌉+m⌈n/64⌉+n+m). At the limits the two matrices hold 1016000 bytes, not millions of individual dependency edges. Go/C++ allocate bounded maximum arrays; Rust sizes vectors to input dimensions and uses bounded C-runtime I/O instead of retaining input text. All simple files remain; Java/Python reuse admitted bases.

The accepted Go 1.14 x64 run takes 0.125 s versus 0.062 s for the base and uses 1 284 KB versus 18712 KB.

Shared [rating criteria](../../RATING_CRITERIA.md): ordinary top 10 OR top 15%, ties share a rank and the percent cutoff rounds up. With 1–10 EXACT-compiler rivals, reference 1/2/3 plus 15% and at least one timer tick REPLACES ranks. Our memory<1024 KB waives memory; otherwise both must pass. Every row here is≥1024 KB, so BOTH apply. Exclude our author and foreign times below 0.015 s BEFORE cohort selection; floor only our own faster times. No separate first-place goal,30%-improvement rule or ID/date cutoff. Python has 2 EXACT CPython 3.12 rivals: SECOND#10672334 at 0.546 s/25792 KB gives caps 0.62790 s/29660.80 KB. Its unchanged exact-source 0.187 s/17428 KB passes BOTH, so its stale simple-row star and unused footer are removed. Java base time 1/21,memory 1/21 qualifies. Neither needs an identical optimized copy. C++ optimized time 5/46,memory 3/46 qualifies while teaching base time 3/46,memory 25/46 fails memory. Go EXACT 2 SECOND#10234302 at 0.140 s/19256 KB gives caps 0.1610 s/22144.40 KB; base 0.062 s/18712 KB and fast 0.125 s/1284 KB pass BOTH. Rust has ZERO exact/current 1.75 rivals but TWO older 1.25/1.45 rivals: explicit all-version fallback uses ORDINARY ranks, not a sparse override. Base time 1/3,memory 3/3 and fast 1/3,1/3 pass BOTH top 10. No qualitative ledger is needed.

For fast graph variants define R=ceil(m/64). Logical packed matrices use n*R+m*Q words, plus O(n+m) counters/queue. Rust allocates these dimensions dynamically. C++/Go reserve MAXIMUM arrays even on small inputs: their two matrices always occupy 1016000 bytes at capacities 1000/4000, not the smaller logical expression. C++ input buffer is 65536 bytes; Go/Rust 8192. Missing counters≤1000 and queued figure indices≤999 fit uint 16/u 16; each new figure is enqueued once and each rule fires once, including empty prerequisites after input. Initialization, input, dependency scanning, gains and output together cost O(I+n*m+n+m), valid when m=0 and across partial final words. High padding bits remain zero. These are algorithm/storage bounds, not a repeatable-speedup claim from individual Accepted runs.

## Language notes

These notes describe the simple implementations.

The Python solution transposes the problem, because the passes are too
slow there when a chain of wishes is listed in reverse order. For every
figure it builds the set of wishes that need it as one big integer (a
column of the matrix of A strings). A segment tree over figures keeps the
union of these sets over the figures still missing, which is exactly the
set of wishes not yet enabled. Every round fires all newly enabled wishes
and clears the tree leaves of the newly owned figures. Each wish fires
at most once and each figure's leaf is cleared at most once.

For canonical input, use the following digit-operation derivation; add actual input bytes I for arbitrary whitespace.

Let w be the number of bits per Python integer digit, N = ceil(n / w),
M = ceil(m / w), and L = 1 + ceil(log2 n). For m > 0, the time is
O(nm + (nL + m)M + nN): reading and transposing cost O(nm), tree updates
and readiness checks cost O(nLM), enumerating enabled wishes costs
O(mM), and enumerating new figures costs O(nN). OR-ing the result sets
costs O(mN), already covered by O(nm). For m = 0, the time is O(n).

With the Python digit definitions below, total time for m>0 is O(I+n+(n*L+m)*M+n*N); storage is O(I+n*M+m*N+n+m) digits/objects/bytes, including whole input tokens, transposed text, needs columns, the OR tree and result masks. With m=0 it returns the original n-character set after O(I+n) work and storage. The maximum of Python integer sizes must be counted: per-set-bit operations can scan many digits, so the existing empty-results warning remains valid.

Pitfall (test 15, empty results): a wish that adds nothing still has to
be processed. Iterating set bits is not constant time per bit in Python:
`mask & -mask` and `mask ^= low` scan integer digits. With n = 1 and
m = 4000 wishes A = B = 0, the answer stays 0, but enumerating the
enabled wishes takes Θ(m² / w) digit operations. The repeated-pass
O(n^2 m / 64) bound therefore does not describe the Python solution.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [2108_bitmask.cpp](2108_bitmask.cpp) | G++ 13.2 x64 | bitmask | O(I+n+(n+1)*m*Q) time; O(m*Q+m+n) space | AC | 0.046 s | 1808 KB | 11294887 |
| [2108_bitmask.go](2108_bitmask.go) | Go 1.14 x64 | bitmask | O(I+n+(n+1)*m*Q) time; O(I+m*Q+m+n) space | AC | 0.062 s | 18712 KB | 11294892 |
| [2108_bitmask.java](2108_bitmask.java) | Java 1.8 | bitmask | O(I+n+(n+1)*m*Q) time; O(m*Q+m+n) space | AC | 0.234 s | 1792 KB | 11294899 |
| [2108_bitmask.py](2108_bitmask.py) | Python 3.12 x64 | bitmask | m=0: O(I+n); else O(I+n+(n*L+m)*M+n*N) time; O(I+n*M+m*N+n+m) space | AC | 0.187 s | 17428 KB | 11327499 |
| [2108_bitmask.rs](2108_bitmask.rs) | Rust 1.75 x64 | bitmask | O(I+n+(n+1)*m*Q) time; O(I+m*Q+m+n) space | AC | 0.062 s | 9312 KB | 11294901 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [2108_graphs_bitmask.cpp](2108_graphs_bitmask.cpp) | G++ 13.2 x64 | graphs, bitmask | O(I+n*m+n+m) time; fixed maximum arrays | AC | 0.062 s | 1140 KB | 11326657 |
| [2108_graphs_bitmask.go](2108_graphs_bitmask.go) | Go 1.14 x64 | graphs, bitmask | O(I+n*m+n+m) time; fixed maximum arrays | AC | 0.125 s | 1284 KB | 11315237 |
| [2108_graphs_bitmask.rs](2108_graphs_bitmask.rs) | Rust 1.75 x64 | graphs, bitmask | O(I+n*m+n+m) time; O(n*R+m*Q+n+m) space | AC | 0.046 s | 1072 KB | 11315242 |
