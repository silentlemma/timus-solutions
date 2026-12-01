# 1162. Can a chain of currency exchanges with commissions increase the money

[Timus 1162](https://acm.timus.ru/problem.aspx?space=1&num=1162) · difficulty 185 · shortest_paths

Original problem by Nick Durov, from the Northern Subregion of the ACM ICPC Northeastern European Regional Contest 2001.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

**Current source verification.** The current solution tables below now use source-verified Accepted receipts for the revised files. Earlier review notes mentioning pending submissions or historical table pairs describe the checkpoint before resubmission; those pending-Accepted statements are superseded by this verification. Time and memory in each current row come from its single listed submission. Separate simple versions are retained for clarity and are not optimization targets.

## Task

There are `N ≤ 100` currencies and `M ≤ 100` exchange points, each
working between two currencies in both directions with its own rate and
commission per direction: exchanging `x` gives `(x − commission)·rate`,
and the amount may never become negative. Starting with `V` units of
currency `S`, decide whether some sequence of exchanges ends in currency
`S` with more than `V`.

Time limit: 1 second. Memory limit: 64 MB.

## Input

First N, M, S, V; then M lines in the order
A B R_AB C_AB R_BA C_BA. A,B are currency IDs in 1..N; R_AB,C_AB
are the A-to-B rate and fee, R_BA,C_BA the reverse. A fee is paid
in the source currency. Different exchange points may serve the
same pair.

`1 ≤ S ≤ N ≤ 100`, `1 ≤ M ≤ 100`, and `0 ≤ V ≤ 1000`.
Rates are in `[0.01, 100]` and commissions in `[0, 100]`, each with at most
two fractional digits. The number of fractional digits in `V` is not
restricted. For any exchange sequence using each exchange point at most
once, the ratio of the final amount to the initial amount is less than
`10000`.

## Output

`YES` or `NO`.

## Checking

Compare exact YES/NO tokens, ignoring whitespace. The reference
is 1162_shortest_paths.cpp. Historical validation and prior Accepted
measurements remain recorded; current revisions awaiting their own
Accepted are identified below.

## Examples

### Example 1

Input:

```
3 2 1 10.0
1 2 1.0 1.0 1.0 1.0
2 3 1.1 1.0 1.1 1.0
```

Output:

```
NO
```

### Example 2

Input:

```
3 2 1 20.0
1 2 1.0 1.0 1.0 1.0
2 3 1.1 1.0 1.1 1.0
```

Output:

```
YES
```

## Solution

Represent each currency as a vertex and each exchange direction as
an edge. A feasible exchange sends `x` to `(x−fee)·rate` with `x≥fee`.
The five readable bases use synchronous Bellman–Ford: `best[c]` is the
largest reachable amount after at most `j` exchanges, and pass `j+1`
reads only that array while updating a separate next array. Positive
rates make every suffix monotone, so keeping only the largest amount
per currency loses no feasible or better continuation. Keep unreachable
states distinct from a reachable zero.

Arithmetic is exact. Put `P=max(2, fractional digits in V)` and start
with denominator `D=10^P`. Store rates and fees as integer hundredths
`R,C`. For numerator `x`, skip if `x<C·D/100`; otherwise the next
numerator is `(x−C·D/100)·R` with denominator `100D`. Scale retained
amounts and the initial capital by 100 on every pass as well. No initial
precision is discarded and no epsilon or floating comparison is used.

Return YES as soon as the source amount exceeds its initial value. A
pass without improvements is a fixed point and proves NO. A strict
improvement on pass `N` exposes a gaining repeated-vertex cycle: if
every cycle in an improving walk failed to increase its entry amount,
deleting those cycles would preserve feasibility and could only help
the monotone suffix, yielding a simple walk of at most `N−1` edges.
A gaining cycle is an affine map `A·x−B`, `B≥0`; a strict gain at `x≥0`
implies `A>1`, so repetition grows capital without bound. Every exchange
point has a positive-rate reverse direction: eventually the return path
to `S` is affordable and profitable. Zero initial capital never grows.

With `P` fractional digits, states have `O(P+N)` digits after at most `N`
passes. Relaxation and state copying cost `O(N(N+M)(P+N))` digit-time;
a conservative bound including decimal parsing is
`O(P²+N(N+M)(P+N))`. Live state storage is `O(N(P+N))` digits plus
`O(M)` fixed-size edge records. C++/Rust bases use base-100 digit arrays;
Go uses `big.Int`, Java `BigInteger`, and Python arbitrary integers.
Only names for existing literal-100 roles and repository formatting
change in these bases. Each has its own new exact-SHA Accepted, and all
five original byte sequences are backed up. The algorithms stay intact.

## Language notes

Use the shared [rating criteria](../../RATING_CRITERIA.md). There
is no language-specific first-place requirement, submission-ID
cutoff, first-1000-row cutoff or separate 30% gain admission. Exclude
rivals faster than 0.015 s before selection; floor only our time.
Below 1024 KB compare time only, otherwise both metrics; use ordinary
ranks or the exact-version small-cohort override as specified there.
The source-bound cache confirms optimized C++, both optimized Go
variants, optimized Java and both Rust sources. Python is covered
by its qualifying CPython teaching base; optimized PyPy misses time
and retains its star. Simple files remain available.

Historical filtered snapshots of 1–2 November 2026 recorded Go
time/memory places 3/5 with 5/5 rival entries, Java 43/46 with
117/117 entries, and Python/PyPy 75/1 with 77/77 entries. These
old samples are not the current qualification test. The old empty
Rust sample established no competitive rank. The later source-bound
audit has eligible Rust rivals and confirms both Rust time results.

## Optimized solutions

`1162_shortest_paths_optimized.java`. Keep exact synchronous Bellman-Ford/Jacobi on the start currency's undirected component. Only previous-pass amounts feed edges; reusable independently owned base-10^9 limbs and denominator scaling preserve arbitrary fractional precision of the initial capital. Parse its token right to left directly into nine-digit limbs, with at most two virtual trailing zeros, and construct the power-of-ten unit in its final limb position. Parse bounded rates/fees as exact hundredths using a 1024-byte reader; emit YES/NO directly, avoiding BigInteger/String parsing and formatting initialization in this optimized source. Affordability is checked before subtraction; zero capital is rejected and disconnected exchanges are irrelevant. With P initial fractional digits and C retained vertices, a conservative bound is O(P^2+C*(C+M)*(P+C)) digit work and O(C*(P+C)+N+M) storage. The implementation does not round the initial capital to cents. Constructor/limb arithmetic was independently compared with BigInteger, including thousands of fractional digits; the readable BigInteger teaching version is preserved.

Exact-source Java 1.8 Accepted #11327477: 0.093 s / 524 KB.
Saved 2026-11-20 comparison: time 4/353, memory 3/353. Below
1024 KB only time governs admission, so this version qualifies
without a star; there is no separate first-place target. The
previous #11308454 at 0.125 s / 1224 KB remains a separate
historical pair, not this source measurement. Teaching sources remain.

- `1162_shortest_paths_optimized.java`: 0.093 s / 524 KB; retained teaching base `1162_shortest_paths.java`: 0.125 s / 4932 KB.

`1162_shortest_paths_optimized.cpp`. Keep exact synchronous Bellman–Ford, source-component compression and reusable base-10^9 limb buffers. Parse bounded rates and commissions directly into integer hundredths, without temporary token strings or exception-based conversion. The initial capital still retains its arbitrary decimal precision through the existing string-to-limb path; no epsilon or floating comparison is introduced. Relaxation, denominator scaling and the profitable-cycle criterion remain unchanged. With D the maximum limb count and I input bytes, time is O(N(N+M)D+I) and storage O(ND+M+I); D grows with precision and passes.

Exact-source Accepted #11326984: 0.001 s / 248 KB. Saved G++ 13.2 comparison, 2026-11-20: time rank 1/437, memory rank 118/437.

`1162_shortest_paths_optimized.rs`. Keep exact synchronous Bellman–Ford relaxations and the shared denominator multiplied by 100 each pass. Replace base-100 limbs with base-10⁹ u32 limbs and u64 carries; reuse two amount layers plus subtraction/product scratch buffers. Rates/fees remain exact hundredths, initial decimal precision is retained, and comparisons never use floating point. With D maximum limb length and I input bytes, conservative O(N(N+M)D+I) time and O(ND+M+I) storage; D grows with input precision and passes, not constant-time big integers.

Compared with `1162_shortest_paths.rs`: time 0.046 s → 0.046 s; memory 300 KB → 128 KB.

**C++, Go, Java.** The three optimized versions keep the same exact Jacobi algorithm
and use `_optimized` filenames. First restrict the graph to the undirected
component of `S`: exchange points work both ways, so other components
can never help. With `C` retained vertices, `C` passes suffice. This is
only structural pruning, not a claim that every commission is affordable.

Go reuses independently owned `big.Int` buffers and scratch values;
copy amounts with `Set`, not a shallow struct assignment. C++ and Java
store nonnegative amounts in base `10^9`, use nine-digit parsing chunks,
and reuse scratch/capacity instead of short decimal limbs or immutable
intermediate objects. Zero fees skip a cost subtraction. All edge reads
still use the previous-pass states; buffer reuse does not turn the
algorithm into an in-place relaxation.

For radix `B=10^9`, a limb is below `B` and a rate/fee factor is at most
10000. Limb multiplication plus carry is below `B·10000=10^13`, fitting
C++ `uint64_t` and Java `long`. Subtraction is used only when affordable;
borrow is 0 or 1 and a limb plus its borrow fits the chosen types.
An aliased multiplication reads each old limb before writing it, so
`value.multiply(value,factor)` is valid. Separate buffers own their
storage. Bounds include zero, powers of the radix and long borrow chains.
The asymptotic bound is unchanged; fewer limbs, allocations and vertices
reduce constants.

For the two optimized Go files let D=O(P+N) be the largest
fixed-radix digit/limb length and I the input byte count. Their
big.Int operations multiply by bounded rates/fees or 100, compare,
subtract and copy: O(D) work each, not constant-time arithmetic.
Component-pruned Go needs at most C<=N passes; parsing Go still
uses N passes. A conservative common time bound is
O(I+P²+N(N+M)D), including decimal conversion; live storage is
O(ND+M), including owned DP/scratch limbs, initial token and edge
records. Component pruning can reduce the DP term to C(C+M)D.
Neither Go file calls Python garbage collection.

**Python/PyPy.** Python keeps exact synchronous Bellman–Ford and the reserve 100^N: each of at most N exchanges can divide by 100 without losing a digit. Initial decimals are converted in blocks of at most 1000 digits, so arbitrarily long inputs do not hit a single-conversion limit. The edge tuples keep their precomputed exact fees. Every eight exchange-input lines, collect dead parsing objects before they accumulate; this changes memory lifetime only, never an amount or reachability. It trades collection time for peak memory. All five readable exact-decimal versions remain.

For optimized Python put D=O(P+N), counting fixed-base integer
digits, and let G be total work of its explicit collect() calls.
The N-pass loop performs O(N(N+M)) updates/copies, each O(D),
including multiplication/division by bounded 100 or rate. Decimal
chunk conversion and reserve construction have conservative
O(P²+N²+I) cost. Total time is
O(I+P²+N(N+M)D+G). Each of O(M) precomputed fees can retain
D digits as well as the O(N) DP integers: space
O((N+M)D+I), conservatively including retained input-line/token
bytes. O(N+M) numeric records is not O(N+M) fixed-size storage.
GC runs at most floor(M/8) times during edge input and is accounted
for by G, not a claim of free or already measured overhead.

- `1162_shortest_paths_optimized.cpp`: 0.001 s / 248 KB; base: `1162_shortest_paths.cpp`, 0.046 s / 676 KB; time change -67.4%; memory change -63.3%; timer floor 0.015 s.
- `1162_shortest_paths_optimized.go`: 0.031 s / 1304 KB; base `1162_shortest_paths.go`: 0.031 s / 5436 KB; relative change: time -0.0%, memory -76.0%.

- `1162_shortest_paths_optimized.py`: 0.156 s / 416 KB; base `1162_shortest_paths.py`: 0.078 s / 708 KB; relative change: time +100.0%, memory -41.2%.

### Accepted source update

The entries below use the shared [rating criteria](../../RATING_CRITERIA.md) and exact-source Accepted evidence. Earlier performance discussions describe historical runs and snapshots, not a separate current admission rule. Meaningful simple versions and earlier distinct implementations remain available.

`1162_parsing_optimized.go`. Parse two-place rates and fees directly as exact hundredths in int64, avoiding temporary big integers on every edge. Keep arbitrary-precision initial amounts, common-denominator Bellman-Ford and reused independent big.Int buffers; no floating approximation is introduced. Specialize token conversion and numeric output to the types actually used, removing unused generic branches while retaining the algorithm and comments. Convert complete digit runs within the current input block, keeping the cursor local until a token or block boundary. Negative accumulation handles the full signed minimum and removes a sign branch or byte-reader call per digit; EOF and optional signs are preserved.

Accepted #11329137 (Go 1.14 x64): **0.015 s / 1168 KB**. Archived comparison: `1162_shortest_paths.go` (Go 1.14 x64) — 0.031 s / 5436 KB (#11308459).

The current parsing Go revision corrects only two misleading
I/O comments. Accepted #11329137 (0.015 s / 1168 KB) and the
table describe its preceding bytes; this comment-only revision
awaits fresh exact-source Accepted. Its algorithm, I/O and all
meaningful simple sources remain unchanged.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1162_shortest_paths.cpp](1162_shortest_paths.cpp) | G++ 13.2 x64 | shortest_paths | O(P^2 + N(N+M)(P+N)) | AC | 0.046 s | 676 KB | 11308458 |
| [1162_shortest_paths.go](1162_shortest_paths.go) | Go 1.14 x64 | shortest_paths | O(P^2 + N(N+M)(P+N)) | AC | 0.031 s | 5436 KB | 11308459 |
| [1162_shortest_paths.java](1162_shortest_paths.java) | Java 1.8 | shortest_paths | O(P^2 + N(N+M)(P+N)) | AC | 0.125 s | 4932 KB | 11308466 |
| [1162_shortest_paths.py](1162_shortest_paths.py) | Python 3.12 x64 | shortest_paths | O(P^2 + N(N+M)(P+N)) | AC | 0.078 s | 708 KB | 11308471 |
| [1162_shortest_paths.rs](1162_shortest_paths.rs) | Rust 1.75 x64 | shortest_paths | O(P^2 + N(N+M)(P+N)) | AC | 0.046 s | 300 KB | 11308481 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1162_shortest_paths_optimized.cpp](1162_shortest_paths_optimized.cpp) | G++ 13.2 x64 | shortest_paths | O(N(N+M)D+I) time; O(ND+M+I) space | AC | 0.001 s | 248 KB | 11326984 |
| [1162_shortest_paths_optimized.go](1162_shortest_paths_optimized.go) | Go 1.14 x64 | shortest_paths | O(I+P²+N(N+M)D) time; O(ND+M) space | AC | 0.031 s | 1304 KB | 11308453 |
| [1162_shortest_paths_optimized.java](1162_shortest_paths_optimized.java) | Java 1.8 | shortest_paths | O(P^2+C*(C+M)*(P+C)) digit time; O(C*(P+C)+N+M) storage | AC | 0.093 s | 524 KB | 11327477 |
| [1162_shortest_paths_optimized.py](1162_shortest_paths_optimized.py) \* | PyPy 3.10 x64 | shortest_paths | O(I+P²+N(N+M)D+G) time; O((N+M)D+I) space | AC | 0.156 s | 416 KB | 11309920 |
| [1162_shortest_paths_optimized.rs](1162_shortest_paths_optimized.rs) | Rust 1.75 x64 | shortest_paths | O(N(N+M)D+I) time; O(ND+M+I) space | AC | 0.046 s | 128 KB | 11325629 |
| [1162_parsing_optimized.go](1162_parsing_optimized.go) | Go 1.14 x64 | parsing | O(P^2 + N(N+M)(P+N)) | AC | 0.015 s | 1180 KB | 11331010 |

\* Accepted; the rating target under [RATING_CRITERIA.md](../../RATING_CRITERIA.md) is not yet met. This version may be optimized further.
