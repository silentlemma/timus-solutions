# 1247. No segment heavier than its length plus N

[Timus 1247](https://acm.timus.ru/problem.aspx?space=1&num=1247) · difficulty 240 · bitmask, dp, prefix_sums

Original problem by Alexander Mironenko, from the Ural State University Personal Contest, March 1, 2003.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

Given positive `S, N ≤ 30000` and `S` integers `0 ≤ A_i ≤ 100`, with the PROMISE `sum(A_i) = S + N`, decide whether every nonempty contiguous segment satisfies `A_i + … + A_j ≤ (j − i + 1) + N`. Time limit: 0.5 seconds. Memory limit: 64 MB.

## Input

`S N`, followed by `S` lines, one sequence value per line.

## Output

Print uppercase `YES` if all segments satisfy the bound, otherwise `NO`.

## Checking

Exact answer tokens. Each new source has its own full target-runtime checks, independent mathematical comparisons and source-bound Accepted; retained simple versions keep their own metrics.

## Examples

### Example 1

Input:

```
5 3
2
0
2
1
3
```

Output:

```
YES
```

### Example 2

Input:

```
4 2
0
3
1
2
```

Output:

```
NO
```

## Solution

Subtract one from each value and write `p_0 = 0`,
`p_i = sum(A_1 − 1, …, A_i − 1)`. The given total says `p_S = N`.
The condition for a segment is `p_j − p_(i−1) ≤ N`.

Necessity: each prefix is a segment, so `p_i ≤ N`; each suffix after a
prefix is a segment, so `N − p_i ≤ N` and therefore `p_i ≥ 0`.
Sufficiency: if every prefix lies in `[0, N]`, every segment difference
is at most `N − 0 = N`. Thus check just `0 ≤ p_i ≤ N` while streaming
the input. A prefix above `N` is already a violating segment; a negative
prefix makes the remaining suffix too heavy. The program may stop with
`NO` immediately. This equivalence uses the promised total and is not
claimed for arbitrary inputs without it.

These five `prefix_sums` programs are the preferred simple versions:
`O(S)` time and one running prefix, `O(1)` algorithm state. Rust retains
its input text; that input buffer is additional to the scan state.
All earlier Accepted sources remain byte for byte. Their general Kadane
DP keeps the largest sum ending at each position,
`ending = max(0, ending) + A_i − 1`, and compares the maximum with `N`.
It also takes `O(S)` time and works without needing the total-sum promise.

The older Kadane alternatives do not all use constant total space: C++/Go/Java stream bounded tokens and retain two scalar DP values plus I/O buffers; Python reads the complete input and builds the integer list and a sequence slice, O(I+S), while Rust retains the input string and parsed vector, O(I+S), for I input bytes. The preferred prefix versions have scalar scan state, but Rust still stores O(I) input and Python retains its current line H. Fast Python uses iterator state plus that line and standard buffers, O(H+B), not a stored sequence. Both explicit fast native parsers reserve 4096-byte input buffers.

## Optimized solutions

Conditional on the promised total sum(A_i)=S+N, the all-segment bound is equivalent to every adjusted prefix p_i=sum(A_1..A_i)-i lying in[0,N]. The total alone does not imply those prefix inequalities: S=4,N=2,A=[0,3,1,2] obeys the total but has p_1=-1 and a violating suffix. Keep the older DP alternatives and five preferred prefix bases. Fast C++ uses the same prefix test with bounded 4096-byte read buffer and direct fixed-text output. Fast Python chains accumulate, subtraction of increasing positions and floor division by N+1: p//(N+1)==0 exactly for 0<=p<=N, including correct rejection of negative p. any stops at the first nonzero quotient. Time O(S), scalar iterator state plus line/I/O buffers. Compare with the current 0.109 s/328 KB prefix base, not old 1312 KB DP.

- `1247_prefix_sums_optimized.cpp`: 0.015 s / 64 KB; base `1247_prefix_sums.cpp`: 0.031 s / 104 KB; relative change: time -51.6%, memory -38.5%.
- `1247_prefix_sums_optimized.py`: 0.078 s / 416 KB; base `1247_prefix_sums.py`: 0.109 s / 328 KB; relative change: time -28.4%, memory +26.8%.

### Accepted source update

The entries below use the shared [rating criteria](../../RATING_CRITERIA.md) and exact-source Accepted evidence. Earlier performance discussions describe historical runs and snapshots, not a separate current admission rule. Meaningful simple versions and earlier distinct implementations remain available.

`1247_parsing_optimized.rs` retains the prefix decision and a 4096-byte native input buffer. Its output consists only of fixed b"YES\n" or b"NO\n" through native_write_all: it contains no signed/unsigned numeric output writer. The numeric routines parse input, converting complete digit runs inside a checked block and committing the cursor at token/block boundaries; negative accumulation supports the signed minimum, EOF and optional signs. Simple sources remain.

Accepted #11329217 (Rust 1.75 x64): **0.015 s / 52 KB**. Archived comparison: `1247_prefix_sums.rs` (Rust 1.75 x64) — 0.031 s / 468 KB (#11308248).

## Language notes

Current source-bound cache and shared [rating criteria](../../RATING_CRITERIA.md): C++ is covered by the 0.015 s optimized source; its 0.031 s teaching variants miss time. Both Go versions require both metrics and qualify against their sole exact-compiler peer. Both Java versions qualify by time only. Python prefix0.109 s misses the 0.093 s exact-compiler allowance; DP 0.093 s/1312 KB qualifies both metrics, iterator0.078 s/416 KB qualifies time only. Rust prefix0.031 s and parser 0.015 s qualify time only; old DP 0.062 s misses its 0.031 s allowance. Retain meaningful teaching sources unstarred. No first-place-for-non-C++, submission-ID cutoff or 30%-gain exception applies. Empty peer sets would mean unknown, not competitive admission. The five following bullets retain the historical 2/4 November 2026 filtered snapshot, not current qualification or source coverage:

- C++: preferred teaching base `1247_prefix_sums.cpp`; covering source `1247_prefix_sums_optimized.cpp`; time/memory places 1/1, other-author entries 75/75.

- Go: preferred teaching base `1247_prefix_sums.go`; covering source `1247_prefix_sums.go`; time/memory places 1/1, other-author entries 0/0.

- Java: preferred teaching base `1247_prefix_sums.java`; covering source `1247_prefix_sums.java`; time/memory places 1/1, other-author entries 3/3.

- Python/PyPy: preferred teaching base `1247_prefix_sums.py`; covering source `1247_prefix_sums_optimized.py`; time/memory places 1/1, other-author entries 17/17.

- Rust: preferred teaching base `1247_prefix_sums.rs`; covering source `1247_prefix_sums.rs`; time/memory places 1/1, other-author entries 0/0.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1247_prefix_sums.cpp](1247_prefix_sums.cpp) | G++ 13.2 x64 | prefix_sums | O(S) | AC | 0.031 s | 104 KB | 11308243 |
| [1247_prefix_sums.go](1247_prefix_sums.go) | Go 1.14 x64 | prefix_sums | O(S) | AC | 0.046 s | 1316 KB | 11308245 |
| [1247_prefix_sums.java](1247_prefix_sums.java) | Java 1.8 | prefix_sums | O(S) | AC | 0.109 s | 444 KB | 11308247 |
| [1247_prefix_sums.py](1247_prefix_sums.py) | Python 3.12 x64 | prefix_sums | O(S) | AC | 0.109 s | 328 KB | 11308241 |
| [1247_prefix_sums.rs](1247_prefix_sums.rs) | Rust 1.75 x64 | prefix_sums | O(S) | AC | 0.031 s | 468 KB | 11308248 |

### Other Accepted approaches

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1247_dp.cpp](1247_dp.cpp) | G++ 13.2 x64 | dp | O(S) | AC | 0.031 s | 124 KB | 11283945 |
| [1247_dp.go](1247_dp.go) | Go 1.14 x64 | dp | O(S) | AC | 0.031 s | 1348 KB | 11283948 |
| [1247_dp.java](1247_dp.java) | Java 1.8 | dp | O(S) | AC | 0.109 s | 528 KB | 11283951 |
| [1247_dp.py](1247_dp.py) | Python 3.12 x64 | dp | O(S) | AC | 0.093 s | 1312 KB | 11283950 |
| [1247_dp.rs](1247_dp.rs) | Rust 1.75 x64 | dp | O(S) | AC | 0.062 s | 840 KB | 11283953 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1247_prefix_sums_optimized.cpp](1247_prefix_sums_optimized.cpp) | G++ 13.2 x64 | prefix_sums | O(S) time; O(1) working storage | AC | 0.015 s | 64 KB | 11309382 |
| [1247_prefix_sums_optimized.py](1247_prefix_sums_optimized.py) | Python 3.12 x64 | prefix_sums | O(S) time; O(1) working storage | AC | 0.078 s | 416 KB | 11309921 |
| [1247_parsing_optimized.rs](1247_parsing_optimized.rs) | Rust 1.75 x64 | parsing | O(S) | AC | 0.015 s | 52 KB | 11329217 |
