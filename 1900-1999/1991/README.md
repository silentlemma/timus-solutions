# 1991. Count unused supplies and unmatched targets

[Timus 1991](https://acm.timus.ru/problem.aspx?space=1&num=1991) · difficulty 48 · implementation

Original problem by Denis Dublennykh, prepared by Egor Shchelkonogov.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

**Current comment-revision Accepted.** `1991_implementation_optimized.rs` — #11335462, 0.015 s / 384 KB. Executable algorithms are unchanged. Each time/memory pair belongs to that exact source-matched submission; earlier comparisons below are historical.

## Task

There are `n` independent groups, each with exactly `k` targets. Group
`i` receives `a_i` supplies, each usable once to remove one target in
that same group. Every use succeeds. Supplies cannot be transferred
between groups. After every group removes as many targets as possible,
count the supplies left unused and the targets left unmatched.

The bounds are `1≤n,k≤10000` and `0≤a_i≤100000`. Time limit: 1 second;
memory limit: 64 MB.

## Input

The first line contains `n k`. The next line contains the `n` supply counts.

## Output

Two integers: total unused supplies, followed by total remaining targets.

## Checking

Outputs are compared token by token.

## Examples

Input:

```
5 4
1 7 4 0 6
```

Output:

```
5 7
```

The per-interval pairs `(unused,targets)` are `(0,3)`, `(3,0)`,
`(0,0)`, `(0,4)` and `(2,0)`. Their sum is `(5,7)`.

## Solution

Each group uses min(aᵢ, k) supplies on min(aᵢ, k) targets. So it leaves
aᵢ − k unused supplies when aᵢ > k, and k − aᵢ remaining targets
otherwise. Add these up over the groups. `O(n)` time.

The counting state uses O(1) auxiliary space. The streaming C++ (both files), Go and Java programs also use O(1) auxiliary storage for ordinary bounded-width input. Both Python files retain all split input tokens, so they use O(n) storage under that convention. Simple Python additionally materializes the integer list and a slice; optimized Python avoids those converted lists but is not a streaming parser. Both Rust files retain the complete input: a String in the simple version and a byte Vec in the optimized one. If L denotes actual input bytes, reading adds O(L) time and retained-input storage is O(L+n) for Python and O(L) for Rust; with bounded token widths and ordinary spacing, L=O(n).

Pitfalls:

- supplies do not move between groups, so one group can have spare
  supplies while another still has targets: comparing only the totals
  is wrong;
- the unused total reaches 10 000 · 99 999 ≈ 10⁹, which still fits a
  32-bit signed integer.

## Optimized solutions

The optimized C++ solution reads and writes with `scanf` and `printf`
instead of `iostream`: 132 KB instead of 448 KB. The totals are the
same.

### Accepted source update

The entries below use the shared [rating criteria](../../RATING_CRITERIA.md) and exact-source Accepted evidence. Earlier performance discussions describe historical runs and snapshots, not a separate current admission rule. Meaningful simple versions and earlier distinct implementations remain available.

`1991_implementation_optimized.rs` keeps the same per-group arithmetic and first reads the complete input into a byte Vec. It manually scans ASCII whitespace and folds decimal digits, rather than decoding a String and using split_ascii_whitespace/parse as in the simple Rust file. It writes the two totals backwards into a fixed 64-byte stack buffer and uses write_all, replacing println formatting. The C entry calls the solver directly and flushes Rust stdout before returning. The retained input still takes O(L) storage; the fixed output buffer is O(1). These changes affect setup/constants, not asymptotic time or space. The paired Accepted measurements below do not isolate the timing effect of each change. The ordinary-entry teaching implementation remains.

**Historical measurements before the comment-only resubmission.** Accepted #11328941 (Rust 1.75 x64): **0.015 s / 388 KB**. Archived comparison: `1991_implementation.rs` (Rust 1.75 x64) — 0.046 s / 480 KB (#11292387).

## Language notes

All files use the same per-group arithmetic. The stated maximum unused total is 999,990,000 and the maximum remaining-target total is 100,000,000, both within signed 32-bit range. C++, Go and Java nevertheless accumulate in signed 64-bit types; simple Rust uses u64, optimized Rust uses signed 64-bit totals, and Python uses exact integers. Input-storage differences are described above.

Accumulate the two totals while consuming the integer iterator, without materializing or slicing a list of integers. Accepted submission 11302034 took 0.078 s and used 984 KB. The simple version took 0.093 s and used 1380 KB.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|------------|
| [1991_implementation.cpp](1991_implementation.cpp) | G++ 13.2 x64 | implementation | O(n) | AC | 0.015 s | 448 KB | 11292383 |
| [1991_implementation.go](1991_implementation.go) | Go 1.14 x64 | implementation | O(n) | AC | 0.031 s | 1236 KB | 11292384 |
| [1991_implementation.java](1991_implementation.java) | Java 1.8 | implementation | O(n) | AC | 0.093 s | 472 KB | 11303526 |
| [1991_implementation.py](1991_implementation.py) | Python 3.12 x64 | implementation | O(n) | AC | 0.093 s | 1380 KB | 11292385 |
| [1991_implementation.rs](1991_implementation.rs) | Rust 1.75 x64 | implementation | O(n) | AC | 0.046 s | 480 KB | 11292387 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|------------|
| [1991_implementation_optimized.cpp](1991_implementation_optimized.cpp) | G++ 13.2 x64 | implementation | O(n) | AC | 0.015 s | 132 KB | 11303652 |
| [1991_implementation_optimized.py](1991_implementation_optimized.py) | Python 3.12 x64 | implementation | O(n) | AC | 0.078 s | 984 KB | 11302034 |
| [1991_implementation_optimized.rs](1991_implementation_optimized.rs) | Rust 1.75 x64 | implementation | O(n) | AC | 0.015 s | 384 KB | 11335462 |
