# 1496. Repeated Team Names

[Timus 1496](https://acm.timus.ru/problem.aspx?space=1&num=1496) · difficulty 49 · implementation

Original problem by Sergey Pupyrev, from the Thirteenth Team Programming Championship for Schoolchildren of the Sverdlovsk Region, October 14, 2006.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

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

Let L <= 30 be the maximum name length, D <= N the number of distinct teams, and I the input byte length.

Storage facts for the retained implementations, including input and output: C++/Go/Java/Python/Rust (basic): `O(D*L+I+N)`; optimized Go: `O(N*Lmax+B)`, where the map reserves capacity for N submissions, Lmax=30 is the fixed key width, and B denotes fixed I/O buffers; only D keys are populated; optimized C++: `O(D*L+L)`; optimized Java: `O(D*L+L+B)`. C++ emits each repeated name immediately; Java buffers at most one answer entry per distinct team. Here L is the longest name and D is the number of distinct teams. Here I denotes input bytes; N/n is the item count, D the digit or distinct-name count as defined above, L the relevant text/line length and B fixed I/O storage or a longest-token buffer. Bounded canonical fields can make these input terms constant. The mathematical algorithm and the time bounds in the solution tables are unchanged.

For name length L<=30, ordered-map counting takes O(N*L*log(N+1)). Hash-based counting is expected O(N*L) with ordinary hash operations; a collision-agnostic upper bound is O(N^2*L). These hashing assumptions do not establish an adversarial failure.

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

Optimized C++ reads names with `scanf` into a 31-byte buffer instead of `iostream`. Optimized Java reads 256-byte blocks and extracts each team name, at most 30 characters, manually instead of using `Scanner`.

The entries below use the shared [rating criteria](../../RATING_CRITERIA.md) and exact-source Accepted evidence. Earlier performance discussions describe historical runs and snapshots, not a separate current admission rule. Meaningful simple versions and earlier distinct implementations remain available.

The Go alternative hashes fixed-width value keys: 30 name bytes and a length. This avoids a temporary byte slice and string for each submission. A uint8 state records unseen, seen once and already reported; the second submission appends the stored name bytes and a newline directly to a fixed output buffer. Output order is unrestricted, so no first-seen order list is needed. With Lmax=30 the hash work is expected O(N·Lmax), conservatively O(N²·Lmax); storage consists of distinct value keys plus fixed input/output buffers bounded by the stated maximum of 100 submissions.

## Language notes

The readable basic implementations already provide source-verified qualifying coverage for Python; a separate fast file is not required for those families. The current solution tables retain each remaining implementation's own Accepted and paired measurements.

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
| [1496_implementation_optimized.go](1496_implementation_optimized.go) | Go 1.14 x64 | implementation | O(NL) expected; O(N²L) conservative worst | AC | 0.015 s | 836 KB | 11339605 |
