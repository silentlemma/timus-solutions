# 1082. Input that makes a quicksort count a given number of steps

[Timus 1082](https://acm.timus.ru/problem.aspx?space=1&num=1082) · difficulty 127 · constructive

Original problem by Nikita Shamgunov, from the Third Team Programming Contest for Schoolchildren of the Sverdlovsk Region, March 4, 2001.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

A given program reads `N` integers (`1 ≤ N ≤ 1000`) and applies the following counted quicksort. Every individual movement of `i` or `j` adds one, including the first movement of each scan. A singleton or empty range contributes zero. The first element is the pivot; swap only for `i < j`, otherwise split at `j`. Print `N` integers of absolute value at most `10^9` for which the total count is exactly `(N² + 3N − 4)/2`.

```text
Q(l, r):
    if l >= r: return 0
    x = A[l]; i = l - 1; j = r + 1; c = 0
    repeat:
        repeat: j -= 1; c += 1
        until A[j] <= x
        repeat: i += 1; c += 1
        until A[i] >= x
        if i >= j: break
        swap(A[i], A[j])
    return c + Q(l, j) + Q(j + 1, r)
```

Time limit: 1 second. Memory limit: 64 MB.

## Input

`N`.

## Output

`N` integers separated by spaces.

## Checking

Any suitable numbers are accepted. The checker requires exactly N integers on one physical output line, with an optional final newline. It runs the same partition on the candidate array and compares its movement count with `(N² + 3N − 4)/2`.

## Examples

### Example 1

Input:

```
3
```

Output:

```
1 2 3
```

## Solution

Print the sorted numbers `1, 2, …, N`. On a sorted range of length `k`
with the pivot at its left end, `j` walks from the right end all the way
to the pivot, `k` moves, and `i` makes one move onto the pivot; they meet
at once, so the range splits into the pivot alone and the other `k − 1`
elements, still sorted. The count is `k + 1` for every `k` from `N` down
to 2:

`(N + 1) + N + … + 3 = (N² + 3N − 4)/2`,

which is exactly the target. `O(N)`.

C++ streams the increasing sequence with O(1) auxiliary state. The Go, Rust and Python bases retain the joined answer; Java retains a StringBuilder, O(N+D) storage for D output bytes. The remaining Go/Rust alternatives retain those constructions, while Java uses bounded output buffers. N<=1000 bounds each number to four digits: generation is O(N) under that bounded width, or O(D) when counting output bytes.

Pitfalls:

- other orders give other counts: for `3 2 1` the program counts 8
  moves instead of 7, because the swap changes how the ranges split;
- for `N = 1` the program counts nothing, and the target is 0 too.

The checker simulates the partition with an explicit stack and compares
the count.

## Optimized solutions

optimized Java implementation. Keep the ascending 1..N construction that gives the required exact count through maximally unbalanced partitions. Emit each integer through a reusable digit array and a 4096-byte output buffer rather than building the complete StringBuilder. Work is proportional to the number of emitted digits, O(N log N); auxiliary output storage is fixed. The constructive argument and teaching source remain.

Exact-source Java 1.8 Accepted : 0.078 s / 336 KB. Saved 2026-11-20 compiler-cohort comparison: time 1/165, memory 1/165. Below 1024 KB strict admission uses time only: top ten or top 15%, with ties sharing a rank and percentile cutoff rounded up. The current time-only criterion is met; no separate language target applies and the row remains unstarred. The previously documented optimized run  was 0.109 s / 364 KB; that is a separate historical pair, not this source's current measurement. Teaching sources remain unchanged.

- optimized Java implementation: 0.078 s / 336 KB; retained teaching base basic Java implementation: 0.093 s / 1592 KB.

### Measured gains

Current admission follows the shared [rating criteria](../../RATING_CRITERIA.md), with time only below 1 MiB and no separate first-place language target. Earlier run pairs and measured gains remain historical evidence; teaching sources are retained.

The entries below use the shared [rating criteria](../../RATING_CRITERIA.md) and exact-source Accepted evidence. Earlier performance discussions describe historical runs and snapshots, not a separate current admission rule. Meaningful simple versions and earlier distinct implementations remain available.

optimized Rust implementation. Retain the archived algorithm and its integer types. Convert decimal integer tokens directly instead of calling the general string parser; negative values are accumulated with their sign so the minimum signed value remains representable. Existing input storage and algorithmic bounds are unchanged.

The entries below use the shared [rating criteria](../../RATING_CRITERIA.md) and exact-source Accepted evidence. Earlier performance discussions describe historical runs and snapshots, not a separate current admission rule. Meaningful simple versions and earlier distinct implementations remain available.

Go keeps strconv.Itoa for every integer and joins the entire parts
slice with strings.Join; the specialized fastPrint receives that one
string and appends it to a reusable buffer. It does not convert output
integers directly or stream them one by one. The input conversion is
specialized separately. All versions construct the same ascending sequence.

The Rust pair records one tick lower time with higher memory. Only the single positive input token, at most four digits, is parsed differently; retained input, the output vector and joined output remain. These paired observations do not establish a general or asymptotic speedup.

## Language notes

In the rating snapshot of 2026-10-31, the following base implementations
already meet the time and memory targets. Their existing files are kept
as the base solutions; the rating target needs no additional
implementation for these languages.

- basic C++ implementation.

- All languages print `1 … N` joined by spaces.

Current table roles follow the [implementation policy](../../IMPLEMENTATION_POLICY.md). The basic table preserves readable solutions and useful different algorithms; a qualifying basic already closes its language. Separate optimized rows are selected by recorded time first and lower memory at equal time. Historical tuning names do not override the table roles.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1082_constructive.cpp](1082_constructive.cpp) | G++ 13.2 x64 | constructive | O(N) | AC | 0.015 s | 128 KB | 11279016 |
| [1082_constructive.go](1082_constructive.go) | Go 1.14 x64 | constructive | O(N) | AC | 0.031 s | 1116 KB | 11279017 |
| [1082_constructive.java](1082_constructive.java) | Java 1.8 | constructive | O(N) | AC | 0.093 s | 1592 KB | 11279019 |
| [1082_constructive.py](1082_constructive.py) | Python 3.12 x64 | constructive | O(N) | AC | 0.062 s | 452 KB | 11279018 |
| [1082_constructive.rs](1082_constructive.rs) | Rust 1.75 x64 | constructive | O(N) | AC | 0.046 s | 252 KB | 11279020 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1082_constructive_optimized.java](1082_constructive_optimized.java) | Java 1.8 | constructive | O(N log N) time; O(1) auxiliary space | AC | 0.078 s | 336 KB | 11327337 |
| [1082_constructive_optimized.rs](1082_constructive_optimized.rs) | Rust 1.75 x64 | constructive | O(N) | AC | 0.031 s | 288 KB | 11328494 |
| [1082_constructive_parsing_optimized.go](1082_constructive_parsing_optimized.go) | Go 1.14 x64 | constructive, parsing | O(N) | AC | 0.015 s | 924 KB | 11328879 |
