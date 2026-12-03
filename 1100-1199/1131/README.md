# 1131. Copying a program to N computers with K cables, one copy per cable per hour

[Timus 1131](https://acm.timus.ru/problem.aspx?space=1&num=1131) · difficulty 77 · math

Original problem by Stanislav Vasiliev and Alexander Mironenko, from the Sixth Ural State University Collegiate Programming Contest, October 21, 2001.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

**Current comment-revision Accepted.** `1131_math.cpp` — #11335760, 0.001 s / 112 KB; `1131_math.go` — #11335738, 0.031 s / 1 060 KB; `1131_math.java` — #11335741, 0.14 s / 1 564 KB; `1131_math.py` — #11335747, 0.078 s / 460 KB; `1131_math.rs` — #11335750, 0.015 s / 212 KB; `1131_math_implementation_optimized.rs` — #11335751, 0.062 s / 168 KB; `1131_math_optimized.java` — #11335753, 0.093 s / 356 KB. Executable algorithms are unchanged. Each time/memory pair belongs to that exact source-matched submission; earlier comparisons below are historical.

## Task

A program is on one of `N` computers. In one hour a computer that has it
can copy it to one other computer over a cable, and there are `K` cables.
Find the least number of hours until all `N` computers have the program,
for `1 ≤ N, K ≤ 10⁹`.

Time limit: 0.25 seconds. Memory limit: 64 MB.

## Input

`N` and `K` on one line.

## Output

The least number of hours.

## Checking

Repository tests compare the output tokens exactly; whitespace between tokens is insignificant.

## Examples

### Example 1

Input:

```
13 4
```

Output:

```
5
```

## Solution

In an hour, `min(have, K, N − have)` new computers get the program, where
`have` is the number of computers that already have it; copying as much
as possible every hour is clearly best. While `have < min(N, K)`, double
`have` and count one hour. If this reaches or exceeds `N`, all remaining
computers can receive the program in that hour, so stop; the counter may
overshoot `N` without changing the answer. This takes at most 30 hours.
Otherwise, once `have ≥ K`, each hour adds up to `K` computers, so the
remaining `N − have` computers need `⌈(N − have) / K⌉` more hours.
`O(log min(N, K))`.

The doubling algorithm keeps only N, K, have and hours: O(1) numeric
words, with no recursion or per-computer arrays. The bit-length Python
variant likewise uses a constant number of bounded integers. These
are arithmetic-kernel bounds; reading I input bytes also takes O(I)
time. Rust retains the full input String and a vector of the two
parsed integers; Python retains its input line or raw input and split
tokens. Their input-storage peak is O(I), not a per-computer state
array. Other readers process bounded tokens/buffers; the answer is
one bounded integer under N,K<=10^9.

Pitfalls:

- `N = 1` needs no hours;
- with `K = 1` and `N = 10⁹` the answer is almost `10⁹`, so the hours after
  the doubling must be computed by division, not one by one;
- the last hour can copy to fewer than `K` computers (test 11), so use
  ceiling division;
- the doubling counter can exceed `N` (test 05), but reaches at most
  `2³⁰`; 64-bit integers are safe, though signed 32-bit integers suffice.

The answers were compared with a binary search over the number of hours on
every test and with an hour-by-hour simulation for all `N < 200` and
`K < 70`.

## Optimized solutions

**Historical measurements before the comment-only resubmission.** The optimized Java solution parses the two numbers byte by byte from
`System.in` instead of using `Scanner`: 0.093 s instead of 0.125 s and
344 KB instead of 1592 KB.

`1131_math_optimized.py`. Replace the doubling loop by d=(min(N,K)-1).bit_length(), the exact ceiling of log2(min(N,K)), including d=0 at one computer or cable. After d hours the working count is 2^d and min(N,2^d) computers have the program. Add max(0,ceil((N-2^d)/K)) hours; clamping the tail at zero handles working-count overshoot. This is the same two-phase model computed without floating logarithms. Raw-byte input and bounded integer arithmetic use O(1) time and state under N,K<=10^9. The standalone judge program explicitly flushes stdout before os._exit(0), skipping normal interpreter finalization. Its own Accepted measures the memory gain. The exit change alone does not improve asymptotic complexity, and its runtime benefit is not a portable guarantee. The simple version remains unchanged.

**Historical measurements before the comment-only resubmission.** Compared with `1131_math.py`: time 0.078 s → 0.125 s; memory 424 KB → 196 KB.

### Accepted source update

The entries below use the shared [rating criteria](../../RATING_CRITERIA.md) and exact-source Accepted evidence. Earlier performance discussions describe historical runs and snapshots, not a separate current admission rule. Meaningful simple versions and earlier distinct implementations remain available.

`1131_math_implementation_optimized.rs`. The C entry calls the solver
and explicitly flushes Rust stdout before returning. It also replaces
the generic string parser with direct decimal accumulation (negative
values are accumulated negatively). It still reads the full input
String, splits it and collects the two integers in a Vec; the doubling
loop and ceiling division are unchanged. This is no bounded streaming
reader or different mathematical algorithm. The ordinary-entry simple
source remains available.

**Historical measurements before the comment-only resubmission.** Accepted #11328944 (Rust 1.75 x64): **0.015 s / 180 KB**. Archived comparison: `1131_math.rs` (Rust 1.75 x64) — 0.046 s / 216 KB (#11279381).

## Language notes

The 18 November 2026 notes describe a historical snapshot. Current
comparisons discard rival times below 0.015 s before cohort selection,
while our own smaller times are floored only for comparison. Paired
Accepted measurements remain raw. Use the shared current policy.

`1131_math_optimized.py`: time place 53/66, memory place 1/66 in this comparable sample. Historical snapshot of 18 November 2026; not a current admission rule.

Current admission uses the shared [rating criteria](../../RATING_CRITERIA.md):
ordinary top-ten/top-15% comparisons or the exact-compiler small-cohort
reference when applicable, with time only below 1 MiB. A 30% gain and a
separate first-place language target are not admission criteria. Keep
meaningful teaching versions without optimization-target stars.

The current exact-source Accepted receipts qualify the simple C++, Python,
and Rust versions by time only below 1 MiB, and simple Go by both
small-cohort metrics. Simple Java misses the target; its optimized
version qualifies by time only. The separate PyPy bit-length and
alternative Rust implementation miss their time targets and retain
their stars. Their lower memory does not exempt them from the time
criterion. The qualifying CPython and ordinary Rust bases provide
their language-family coverage without identical optimized copies.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|------------|
| [1131_math.cpp](1131_math.cpp) | G++ 13.2 x64 | math | O(log min(N, K)) | AC | 0.001 s | 112 KB | 11335760 |
| [1131_math.go](1131_math.go) | Go 1.14 x64 | math | O(log min(N, K)) | AC | 0.031 s | 1 060 KB | 11335738 |
| [1131_math.java](1131_math.java) | Java 1.8 | math | O(log min(N, K)) | AC | 0.14 s | 1 564 KB | 11335741 |
| [1131_math.py](1131_math.py) | Python 3.12 x64 | math | O(log min(N, K)) | AC | 0.078 s | 460 KB | 11335747 |
| [1131_math.rs](1131_math.rs) | Rust 1.75 x64 | math | O(log min(N, K)) | AC | 0.015 s | 212 KB | 11335750 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|------------|
| [1131_math_optimized.java](1131_math_optimized.java) | Java 1.8 | math | O(log min(N, K)) | AC | 0.093 s | 356 KB | 11335753 |
| [1131_math_optimized.py](1131_math_optimized.py) \* | PyPy 3.10 x64 | math | O(1) | AC | 0.125 s | 196 KB | 11324846 |
| [1131_math_implementation_optimized.rs](1131_math_implementation_optimized.rs) \* | Rust 1.75 x64 | math, implementation | O(log min(N, K)) | AC | 0.062 s | 168 KB | 11335751 |

\* Accepted; the rating target under [RATING_CRITERIA.md](../../RATING_CRITERIA.md) is not yet met. This version may be optimized further.
