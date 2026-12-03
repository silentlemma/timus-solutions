# 1496. Repeated Team Names

[Timus 1496](https://acm.timus.ru/problem.aspx?space=1&num=1496) · difficulty 49 · implementation

Original problem by Sergey Pupyrev, from the Thirteenth Team Programming Championship for Schoolchildren of the Sverdlovsk Region, October 14, 2006.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

**Current source verification.** The current solution tables below now use source-verified Accepted receipts for the revised files. Earlier review notes mentioning pending submissions or historical table pairs describe the checkpoint before resubmission; those pending-Accepted statements are superseded by this verification. Time and memory in each current row come from its single listed submission. Separate simple versions are retained for clarity and are not optimization targets.

## Task

N submissions (0 ≤ N ≤ 100) came in the last 10 minutes of a contest,
each from a team named by up to 30 lowercase letters and digits. Print
every team that submitted more than once, in any order.

Time limit: 1 second. Memory limit: 64 MB.

## Input

The first line contains N. Each of the next N lines contains one team name, using only a–z and 0–9, with length at most 30.

## Output

The teams with more than one submission, one per line.

## Checking

The repository checker splits the output into whitespace-separated team names and compares the set with the expected repeated teams. Every required name must appear exactly once; duplicates, missing names and extra names are rejected. Name order and whitespace layout are immaterial. With no repeated team, empty output is valid.

## Examples

### Example 1

Input:

```
8
alpha
beta
alpha
gamma
beta
beta
delta
alpha
```

Output:

```
alpha
beta
```

## Solution

Count the submissions for each team and print each name whose count exceeds one exactly once. Keeping first-appearance order is optional, but gives deterministic output. The C++ counting files use an ordered map; the other counting implementations use hash-based maps. Their detailed time and space bounds follow below.

Let L <= 30 be the maximum name length, D <= N the number of distinct teams, and I the input byte length. C++ uses an ordered map: O(N L log(N+1)) worst-case time, including string comparisons. Go, Java, Python and Rust counting implementations use hash-based maps: expected O(NL) time assumes ordinary constant-time table operations after hashing; O(N²L) is a conservative collision-agnostic upper bound, not a claim that every runtime reaches it. The maps and first-appearance/output lists use O(DL) storage including names. Python and Rust whole-input readers, and optimized Go, additionally retain O(I) input storage; simple Python also retains O(N) token references. The separate Python sorting file uses O(NL log(N+1)) comparison time and O(NL + I) storage, including all names and sorting workspace. L is bounded, so these reduce to the usual N-based bounds only with that qualification.

Pitfalls:

- a team that submitted many times is still printed once (test 01);
- names are text, so "0" and "00" are different teams (test 04);
- with no repeated team the output is empty (tests 02, 03, 05).

## Optimized solutions

The optimized solutions (C++, Java) keep no list of first appearances: a
team joins the answer as soon as its second submission is read. C++
prints it at once; Java appends it to a `StringBuilder` and prints the
whole answer at the end. The order of the output differs from the simple
solutions, which the statement allows.

The optimized C++ solution reads the names with `scanf` into a buffer of
31 bytes instead of `iostream`: 184 KB instead of 412 KB, with the same
time. The optimized Java solution reads the input in 256-byte blocks and
cuts out each team name, at most 30 characters, by hand instead of using
`Scanner`: 0.093 s instead of 0.156 s and 428 KB instead of 3944 KB.

Sort the team names and report each repeated adjacent name once, without retaining a dictionary of frequencies. Accepted submission 11324351 took 0.093 s and used 220 KB. The simple version took 0.062 s and used 336 KB. The recorded runtime is higher than for the simple version.

### Accepted source update

The entries below use the shared [rating criteria](../../RATING_CRITERIA.md) and exact-source Accepted evidence. Earlier performance discussions describe historical runs and snapshots, not a separate current admission rule. Meaningful simple versions and earlier distinct implementations remain available.

`1496_implementation_optimized.go`. Keep the archived algorithm and its boundary rules. Replace fmt scanning and printing with decimal/token conversion and a reused output buffer. Input is read into a byte buffer, trading full-input storage for less general-purpose I/O overhead.

Accepted #11328561 (Go 1.14 x64): **0.015 s / 992 KB**. Archived comparison: `1496_implementation.go` (Go 1.14 x64) — 0.015 s / 1116 KB (#11287228).

Pending exact-source revalidation: `1496_implementation_optimized.go` now names existing numeric constants required by the structural linter. Numeric values, branch conditions and algorithms are unchanged. Accepted #11328561 and the table measurements belong to the preceding source bytes. Coverage statements for that file describe that prior Accepted revision; this version needs a new Accepted before its measurements and coverage can be confirmed.

## Language notes

C++ and Java optimized files emit or collect a name on its second occurrence, so they omit a separate first-appearance list. Optimized Go retains the counting/order algorithm and changes input/output handling; it still retains all input bytes. The simple Python dictionary solution and its separate sorting alternative are different implementations, not the same dictionary optimization. The current source-bound audit qualifies simple C++, Python and Rust and the selected optimized Go/Java sources; the sorting PyPy alternative remains a retained Accepted below the current threshold, as its marker states. Current admission follows the shared [rating criteria](../../RATING_CRITERIA.md), with time-only comparison below 1024 KB.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|------------|
| [1496_implementation.cpp](1496_implementation.cpp) | G++ 13.2 x64 | implementation | O(NL log(N+1)) | AC | 0.015 s | 412 KB | 11287227 |
| [1496_implementation.go](1496_implementation.go) | Go 1.14 x64 | implementation | O(NL) expected; O(N²L) conservative worst | AC | 0.015 s | 1116 KB | 11287228 |
| [1496_implementation.java](1496_implementation.java) | Java 1.8 | implementation | O(NL) expected; O(N²L) conservative worst | AC | 0.156 s | 3944 KB | 11287230 |
| [1496_implementation.py](1496_implementation.py) | Python 3.12 x64 | implementation | O(NL) expected; O(N²L) conservative worst | AC | 0.062 s | 336 KB | 11287229 |
| [1496_implementation.rs](1496_implementation.rs) | Rust 1.75 x64 | implementation | O(NL) expected; O(N²L) conservative worst | AC | 0.031 s | 412 KB | 11287231 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|------------|
| [1496_implementation_optimized.cpp](1496_implementation_optimized.cpp) | G++ 13.2 x64 | implementation | O(NL log(N+1)) | AC | 0.015 s | 184 KB | 11303613 |
| [1496_implementation_optimized.java](1496_implementation_optimized.java) | Java 1.8 | implementation | O(NL) expected; O(N²L) conservative worst | AC | 0.093 s | 428 KB | 11303755 |
| [1496_sorting.py](1496_sorting.py) \* | PyPy 3.10 x64 | sorting | O(NL log(N+1)) | AC | 0.093 s | 220 KB | 11324351 |
| [1496_implementation_optimized.go](1496_implementation_optimized.go) | Go 1.14 x64 | implementation | O(NL) expected; O(N²L) conservative worst | AC | 0.031 s | 976 KB | 11333021 |

\* Accepted; the rating target under [RATING_CRITERIA.md](../../RATING_CRITERIA.md) is not yet met. This version may be optimized further.
