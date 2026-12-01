# 2056. Determine the scholarship category

[Timus 2056](https://acm.timus.ru/problem.aspx?space=1&num=2056) · difficulty 41 · implementation

Folklore problem, from the Ural Sport Programming Championship 2015.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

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

`2056_implementation_optimized.py`. Parse each grade numerically, retaining only whether a 3 occurs and how many 4s occur. With grades 3,4,5, the average threshold 4.5 is equivalent to twice the number of 4s being at most n when no 3 occurs. Preserve all four scholarship strings. This avoids per-grade minimum and sum updates; unlike the rejected byte-spelling experiment, plus signs and leading zeros are parsed numerically. Time O(n), total input-token storage O(I); the simple average-based source is retained. The Accepted row identifies the actual judge runtime and its paired time/memory. Output is flushed before os._exit(0) skips interpreter teardown; the measured memory improvement is runtime-specific and does not imply an asymptotic speedup.

Compared with `2056_implementation.py`: time 0.078 s → 0.125 s; memory 472 KB → 228 KB.

The optimized C++ solution reads with `scanf` and prints with `puts`
instead of `iostream` and `std::string`: 116 KB instead of 420 KB, with
the same time.

`2056_parsing_optimized.go`. Parse decimal grades through a bounded byte buffer and use direct standard-stream reads and complete writes. A grade of 3 determines None immediately, so later grades need not be read. Otherwise retain the same minimum, sum and integer comparison for the 4.5 threshold. Worst-case time is O(n) with O(1) auxiliary space; the simple implementation remains unchanged.

Accepted #11329388 (Go 1.14 x64): **0.015 s / 260 KB**.

The current Go revision only corrects the write-loop comment; executable code is unchanged. It requires a fresh exact-source Accepted. Submission #11329388 and its 0.015 s / 260 KB row remain historical evidence for the previous bytes, not a receipt for this comment revision.

## Language notes

The 18 November 2026 discussion used a saved snapshot without submission-ID or date cutoffs; named paired Accepted observations retain their historical meaning. Under the current shared policy, exclude foreign results below 0.015 s before counting or selecting cohorts, and floor only our own faster times. Equal eligible results share a rank. These are cached comparisons, not a fresh leaderboard fetch.

`2056_implementation_optimized.py`: time place 272/297, memory place 1/297 in this comparable sample.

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
| [2056_implementation_optimized.py](2056_implementation_optimized.py) \* | PyPy 3.10 x64 | implementation | O(n) time; O(I) space | AC | 0.125 s | 228 KB | 11325602 |
| [2056_parsing_optimized.go](2056_parsing_optimized.go) | Go 1.14 x64 | parsing | O(n) time; O(1) auxiliary space | AC | 0.015 s | 268 KB | 11333017 |

\* Accepted; the rating target is not yet met. This version may be optimized further.
