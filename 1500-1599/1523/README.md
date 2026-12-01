# 1523. K-inversions

[Timus 1523](https://acm.timus.ru/problem.aspx?space=1&num=1523) · difficulty 296 · fenwick

Original problem by Dmitry Gozman, from Dmitry Gozman Contest 1 at the Petrozavodsk Winter Training Camp, January 2007.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

**Current source verification.** The current solution tables below now use source-verified Accepted receipts for the revised files. Earlier review notes mentioning pending submissions or historical table pairs describe the checkpoint before resubmission; those pending-Accepted statements are superseded by this verification. Time and memory in each current row come from its single listed submission. Separate simple versions are retained for clarity and are not optimization targets.

## Task

Given a permutation a1, …, an of 1 … n (1 ≤ n ≤ 20000), count its
k-inversions (2 ≤ k ≤ 10): index sequences i1 < i2 < … < ik with
ai1 > ai2 > … > aik. Print the count modulo 10⁹.

Time limit: 1 second. Memory limit: 64 MB.

## Input

n and k, then the permutation.

## Output

The number of k-inversions modulo 10⁹.

## Checking

Repository tests compare the complete text after stripping trailing whitespace only. Output the residue as one decimal integer. Leading whitespace, internal line changes and extra tokens are significant.

## Examples

### Example 1

Input:

```
4 2
3 1 4 2
```

Output:

```
3
```

### Example 2

Input:

```
6 4
6 5 4 3 2 1
```

Output:

```
15
```

## Solution

Let ends[i] count the decreasing runs of length L that end at position
i; for L = 1 it is 1 everywhere. A run of length L + 1 ending at i is a
run of length L ending at some earlier position p with ap > ai, followed
by i. So each level is one pass from left to right with a Fenwick tree
over the values: query the sum over values above ai, then add ends[i]
at ai. Counting values from the top turns "above" into a prefix. k − 1
passes give `O(n·k·log n)`.

Pitfalls:

- k can exceed the length of the longest decreasing run, or even n, and
  then the answer is 0 (tests 04, 05, gen3);
- the counts grow like C(20000, 10), so reduce them modulo 10⁹ as
  they are added (gen2, gen5).

Both sets keep only a constant number of n-element arrays, so live DP storage is O(n), not O(nk): the teaching version has old/new counts and a Fenwick tree, while the optimized version overwrites counts after saving each old entry and reuses its tree. Native optimized residues use 32-bit cells and coordinates fit 16 bits where used; Go keeps coordinates in uint32. Python packed arrays reduce object overhead. Retained whole-input text/tokens in teaching Python/Rust and optimized Rust are additional O(I) storage for I input bytes; optimized Python retains a line while parsing. The typed Go parser uses a bounded refill buffer. No layer history is retained for all k lengths.

## Optimized solutions

The layered inversion DP uses one array in place. At each position, save its old-layer count, query a Fenwick tree containing only earlier old-layer positions, overwrite the array cell, then insert the saved old count. Inserting the newly computed count would mix layers and is incorrect. Clear and reuse the tree for the next layer. Bounded residues and coordinates permit compact cells; conditional subtraction replaces division for sums of two residues.

- `1523_fenwick_optimized.cpp`: 0.015 s / 192 KB; base `1523_fenwick.cpp`: 0.031 s / 596 KB; relative change: time -51.6%, memory -67.8%.
- `1523_fenwick_optimized.java`: 0.140 s / 624 KB; base `1523_fenwick.java`: 0.125 s / 3512 KB; relative change: time +12.0%, memory -82.2%.
- `1523_fenwick_optimized.py`: 0.859 s / 2000 KB; base `1523_fenwick.py`: 0.562 s / 5172 KB; relative change: time +52.8%, memory -61.3%.
- `1523_fenwick_optimized.rs`: 0.031 s / 472 KB; base `1523_fenwick.rs`: 0.031 s / 1292 KB; relative change: time -0.0%, memory -63.5%.

### Accepted source update

The entries below use the shared [rating criteria](../../RATING_CRITERIA.md) and exact-source Accepted evidence. Earlier performance discussions describe historical runs and snapshots, not a separate current admission rule. Meaningful simple versions and earlier distinct implementations remain available.

`1523_implementation_parsing_optimized.go`. Retain uint32 residues, the reused Fenwick tree and in-place DP. Return n immediately for subsequence length one and use direct typed input/output for the remaining cases. Specialize token conversion and numeric output to the types actually used, removing unused generic branches while retaining the algorithm and comments.

Accepted #11329123 (Go 1.14 x64): **0.031 s / 1056 KB**. Archived comparison: `1523_fenwick.go` (Go 1.14 x64) — 0.031 s / 4576 KB (#11287383).

Pending exact-source validation: the Go file now names its existing 24-byte decimal capacities and accurately describes draining partial writes. Values and computations are unchanged. Its table retains the preceding #11329123 pair as historical evidence; this revision needs a fresh Accepted.

## Language notes

Use the shared [rating criteria](../../RATING_CRITERIA.md): top ten or top 15% for all five families; below 1024 KB compare time only. With 1–10 eligible rivals on the exact compiler, replace ranks by the robust first/second/third reference and the 15% allowance, with at least one displayed timer tick for time. Rival runs below 0.015 s are excluded before cohort selection; a candidate time below 0.015 s is instead floored to 0.015 s. Ties share a rank. A 30% improvement or a separate first-place language target is not a current admission route.

Current source-bound coverage differs from the historical list below. Go is supplied by `1523_implementation_parsing_optimized.go` (#11329123), not the teaching Go source: with one same-compiler rival the reference comparison passes for the optimized 0.031 s / 1056 KB pair, while the teaching 4576 KB pair fails memory. The distinct teaching version stays for clarity. C++/Java use their optimized files; Python and Rust already have qualifying simple files as well as the distinct retained optimized versions.

Historical 1–2 November 2026 snapshot under the superseded profile (source labels/ranks below are historical, not the current admission decision):

- C++: preferred teaching base `1523_fenwick.cpp`; covering source `1523_fenwick_optimized.cpp`; time/memory places 1/1, other-author entries 95/95.

- Go: preferred teaching base `1523_fenwick.go`; covering source `1523_fenwick.go`; time/memory places 1/1, other-author entries 0/0.

- Java: preferred teaching base `1523_fenwick.java`; covering source `1523_fenwick_optimized.java`; time/memory places 4/1, other-author entries 5/5.

- Python/PyPy: preferred teaching base `1523_fenwick.py`; covering source `1523_fenwick_optimized.py`; time/memory places 7/1, other-author entries 7/7.

- Rust: preferred teaching base `1523_fenwick.rs`; covering source `1523_fenwick_optimized.rs`; time/memory places 2/1, other-author entries 2/2.

## Solutions

The simple table includes the preferred teaching sources and preserved Accepted alternatives. The language notes identify the preferred base for each family.

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1523_fenwick.cpp](1523_fenwick.cpp) | G++ 13.2 x64 | fenwick | O(n * k * log n) | AC | 0.031 s | 596 KB | 11287382 |
| [1523_fenwick.go](1523_fenwick.go) | Go 1.14 x64 | fenwick | O(n * k * log n) | AC | 0.031 s | 4576 KB | 11287383 |
| [1523_fenwick.java](1523_fenwick.java) | Java 1.8 | fenwick | O(n * k * log n) | AC | 0.125 s | 3512 KB | 11287388 |
| [1523_fenwick.py](1523_fenwick.py) | Python 3.12 x64 | fenwick | O(n * k * log n) | AC | 0.562 s | 5172 KB | 11287386 |
| [1523_fenwick.rs](1523_fenwick.rs) | Rust 1.75 x64 | fenwick | O(n * k * log n) | AC | 0.031 s | 1292 KB | 11287389 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1523_fenwick_optimized.cpp](1523_fenwick_optimized.cpp) | G++ 13.2 x64 | fenwick | O(NK log N) | AC | 0.015 s | 192 KB | 11309407 |
| [1523_fenwick_optimized.java](1523_fenwick_optimized.java) | Java 1.8 | fenwick | O(NK log N) | AC | 0.140 s | 624 KB | 11309408 |
| [1523_fenwick_optimized.py](1523_fenwick_optimized.py) | Python 3.12 x64 | fenwick | O(NK log N) | AC | 0.859 s | 2000 KB | 11309406 |
| [1523_fenwick_optimized.rs](1523_fenwick_optimized.rs) | Rust 1.75 x64 | fenwick | O(NK log N) | AC | 0.031 s | 472 KB | 11309409 |
| [1523_implementation_parsing_optimized.go](1523_implementation_parsing_optimized.go) | Go 1.14 x64 | implementation, parsing | O(n * k * log n) | AC | 0.031 s | 1048 KB | 11333253 |
