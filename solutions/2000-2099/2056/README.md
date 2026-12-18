# 2056. Determine the scholarship category

[Timus 2056](https://acm.timus.ru/problem.aspx?space=1&num=2056) · difficulty 41 · implementation

Folklore problem, from the Ural Sport Programming Championship 2015.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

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

Python retains full input and split tokens; basic Rust retains an input String, O(I) storage. Basic C++/Go/Java classify incrementally, O(1) aggregate state plus their current token/line and I/O buffers. The Go custom parser has a fixed 256-byte refill buffer. Time is O(n) for ordinary bounded-width grades, or O(I) counting actual text.

Pitfalls:

- a 3 beats any average;
- all fives is `Named`, not `High`;
- the 4.5 threshold is inclusive: one 4 and one 5 give `High`.

## Optimized solutions

The optimized C++ solution reads with `scanf` and prints with `puts` instead of `iostream` and `std::string`. It uses the same scholarship conditions.

optimized Go implementation. Parse decimal grades through a bounded byte buffer and use direct standard-stream reads and complete writes. A grade of 3 determines None immediately, so later grades need not be read. Otherwise retain the same minimum, sum and integer comparison for the 4.5 threshold. Worst-case time is O(n) with O(1) auxiliary space; the simple implementation remains unchanged.

## Language notes

The 18 November 2026 discussion used a saved snapshot without submission-ID or date cutoffs; named paired Accepted observations retain their historical meaning. Under the current shared policy, exclude foreign results below 0.015 s before counting or selecting cohorts, and floor only our own faster times. Equal eligible results share a rank. These are cached comparisons, not a fresh leaderboard fetch.

Current admission and asterisks follow the shared [rating criteria](../../RATING_CRITERIA.md): top 10 or top 15%, replaced by the specified reference comparison in small exact-compiler samples. With our memory below 1024 KB, only time is compared. Earlier measurements describe their own historical runs.

Current table roles follow the [implementation policy](../../IMPLEMENTATION_POLICY.md). The basic table preserves readable solutions and useful different algorithms; a qualifying basic already closes its language. Separate optimized rows are selected by recorded time first and lower memory at equal time. Historical tuning names do not override the table roles.

The C++ pair ties after applying the shared time floor, while the optimized receipt records lower memory. These paired observations support its role without establishing a general speedup.

Current paired comparisons with the shared time floor: C++: equal comparison time with lower recorded memory; Go: lower recorded time and memory. These are whole-process observations, separate from the asymptotic storage bounds above; they do not establish causal or repeatable general speedups.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [2056_implementation.cpp](2056_implementation.cpp) | G++ 13.2 x64 | implementation | O(n) | AC | 0.015 s | 420 KB | 11293663 |
| [2056_implementation.go](2056_implementation.go) | Go 1.14 x64 | implementation | O(n) | AC | 0.046 s | 1096 KB | 11293666 |
| [2056_implementation.java](2056_implementation.java) | Java 1.8 | implementation | O(n) | AC | 0.093 s | 420 KB | 11303532 |
| [2056_implementation.py](2056_implementation.py) | Python 3.12 x64 | implementation | O(n) | AC | 0.078 s | 472 KB | 11293667 |
| [2056_implementation.rs](2056_implementation.rs) | Rust 1.75 x64 | implementation | O(n) | AC | 0.015 s | 224 KB | 11293678 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [2056_implementation_optimized.cpp](2056_implementation_optimized.cpp) | G++ 13.2 x64 | implementation | O(n) | AC | 0.015 s | 116 KB | 11303966 |
| [2056_parsing_optimized.go](2056_parsing_optimized.go) | Go 1.14 x64 | parsing | O(n) time; O(1) auxiliary space | AC | 0.015 s | 268 KB | 11333017 |
