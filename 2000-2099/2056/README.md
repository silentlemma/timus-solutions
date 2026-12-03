# 2056. Determine the scholarship category

[Timus 2056](https://acm.timus.ru/problem.aspx?space=1&num=2056) · difficulty 41 · implementation

Folklore problem, from the Ural Sport Programming Championship 2015.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

**Current comment-revision Accepted.** `2056_implementation_optimized.py` — #11335458, 0.078 s / 748 KB. Executable algorithms are unchanged. Each time/memory pair belongs to that exact source-matched submission; earlier comparisons below are historical.

**Current source verification.** The current solution tables below now use source-verified Accepted receipts for the revised files. Earlier review notes mentioning pending submissions or historical table pairs describe the checkpoint before resubmission; those pending-Accepted statements are superseded by this verification. Time and memory in each current row come from its single listed submission. Separate simple versions are retained for clarity and are not optimization targets.

## Task

A student passed n exams with integer grades from 3 through 5, inclusive. Name the scholarship:
`None` if there is any 3, otherwise `Named` if all grades are 5,
otherwise `High` if the average is at least 4.5, and `Common` in all
other cases. The limits are 1 second and 64 MB.

## Input

The number of exams n, 1 ≤ n ≤ 10, and then n lines with one grade each.

## Output

One word, case-sensitive.

## Checking

Outputs are compared token by token.

## Examples

```
6
5
4
4
5
5
4
```

```
High
```

```
5
5
5
3
5
5
```

```
None
```

Our first example has six grades totaling 27, so the average is exactly 4.5: High. It includes fours, so it is not Named. In the second, four fives and a three average 4.6, but the three takes priority and gives None.

## Solution

Read the grades keeping their sum S and their minimum. Then apply the
rules in order: a 3 anywhere gives `None`; all fives give `Named`; an
average of at least 4.5 gives `High`, checked in integers as 2S ≥ 9n;
everything else is `Common`. `O(n)`.

The classification scan takes O(n) time and O(1) aggregate state. Let I be the input-text size and T the longest token or input line. Both Python files retain the whole input and split tokens, and the simple Rust file retains an input String: their auxiliary storage is O(I). The C++, Go and Java simple files process grades incrementally; apart from input buffering and a temporary token/line bounded by O(T), their retained state is constant. With ordinary bounded-size integer spellings, T is constant and these ports use O(1) auxiliary space. The custom Go parser keeps only its fixed 256-byte refill buffer and numeric accumulator, O(1) auxiliary space across refills. Reading actual text costs O(I); O(n) classification assumes bounded-size grade tokens.

Pitfalls:

- a 3 beats any average;
- all fives is `Named`, not `High`;
- the 4.5 threshold is inclusive: one 4 and one 5 give `High`.

## Optimized solutions

`2056_implementation_optimized.py`. Parse the grades numerically and keep whether a 3 occurs and the number f of 4s. Without 3s the sum is 5n−f, so average ≥ 4.5 exactly when 2f ≤ n; f=0 gives Named. All four output strings remain unchanged. The classification takes O(n) time and O(1) numeric state, while reading and splitting retain O(I) input bytes. Keep the sum/minimum teaching source. The current CPython 3.12 Accepted #11335458 is 0.078 s / 748 KB, compared with base #11293667 at 0.078 s / 472 KB: equal observed time and more memory. The earlier PyPy memory reduction is historical and runtime-specific, not a portable or asymptotic speedup. stdout is flushed before os._exit(0) bypasses normal Python shutdown.

**Historical measurements before the comment-only resubmission.** Compared with `2056_implementation.py`: time 0.078 s → 0.125 s; memory 472 KB → 228 KB.

The optimized C++ solution reads with `scanf` and prints with `puts`
instead of `iostream` and `std::string`: 116 KB instead of 420 KB, with
the same time.

`2056_parsing_optimized.go`. Parse decimal grades through a bounded byte buffer and use direct standard-stream reads and complete writes. A grade of 3 determines None immediately, so later grades need not be read. Otherwise retain the same minimum, sum and integer comparison for the 4.5 threshold. Worst-case time is O(n) with O(1) auxiliary space; the simple implementation remains unchanged.

**Historical Go measurement.** Accepted #11329388 (Go 1.14 x64): **0.015 s / 260 KB**.

The current Go source, including its write-loop comment, is verified by Accepted #11333017 at 0.015 s / 268 KB. Earlier #11329388 at 0.015 s / 260 KB is a separate historical pair; the current bytes no longer await source verification.

## Language notes

The 18 November 2026 discussion used a saved snapshot without submission-ID or date cutoffs; named paired Accepted observations retain their historical meaning. Under the current shared policy, exclude foreign results below 0.015 s before counting or selecting cohorts, and floor only our own faster times. Equal eligible results share a rank. These are cached comparisons, not a fresh leaderboard fetch.

Current CPython #11335458 has time rank 18/297 in the saved comparable cohort and qualifies by time; its 748 KB waives memory comparison. The earlier PyPy pair had time rank 272/297 and memory rank 1/297. Those PyPy ranks describe that historical run, not the current CPython table row.

Current admission and asterisks follow the shared [rating criteria](../../RATING_CRITERIA.md): top 10 or top 15%, replaced by the specified reference comparison in small exact-compiler samples. With our memory below 1024 KB, only time is compared. Earlier measurements describe their own historical runs.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|------------|
| [2056_implementation.cpp](2056_implementation.cpp) | G++ 13.2 x64 | implementation | O(n) | AC | 0.015 s | 420 KB | 11293663 |
| [2056_implementation.go](2056_implementation.go) | Go 1.14 x64 | implementation | O(n) | AC | 0.046 s | 1096 KB | 11293666 |
| [2056_implementation.java](2056_implementation.java) | Java 1.8 | implementation | O(n) | AC | 0.093 s | 420 KB | 11303532 |
| [2056_implementation.py](2056_implementation.py) | Python 3.12 x64 | implementation | O(n) | AC | 0.078 s | 472 KB | 11293667 |
| [2056_implementation.rs](2056_implementation.rs) | Rust 1.75 x64 | implementation | O(n) | AC | 0.015 s | 224 KB | 11293678 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|------------|
| [2056_implementation_optimized.cpp](2056_implementation_optimized.cpp) | G++ 13.2 x64 | implementation | O(n) | AC | 0.015 s | 116 KB | 11303966 |
| [2056_implementation_optimized.py](2056_implementation_optimized.py) | Python 3.12 x64 | implementation | O(n) time; O(I) space | AC | 0.078 s | 748 KB | 11335458 |
| [2056_parsing_optimized.go](2056_parsing_optimized.go) | Go 1.14 x64 | parsing | O(n) time; O(1) auxiliary space | AC | 0.015 s | 268 KB | 11333017 |