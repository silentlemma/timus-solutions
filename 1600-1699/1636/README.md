# 1636. Comparing Times Without Rejected Attempts

[Timus 1636](https://acm.timus.ru/problem.aspx?space=1&num=1636) · difficulty 61 · implementation

Original problem by Alex Samsonov, from the Thirteenth Ural State University Open Team Programming Championship.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

Two teams solved the same ten problems. The winner has penalty time T1 and the runner-up T2. Each rejected attempt on a solved problem contributes 20 minutes to the runner-up’s total. Given the ten rejected-attempt counts, decide whether removing these penalties would make the runner-up win. A tie still favors the original winner.

Time limit: 1 second. Memory limit: 64 MB.

## Input

The first line contains T1,T2 in minutes, 250≤T1≤T2≤2400. The second contains exactly ten nonnegative integer counts of the runner-up’s rejected attempts, one per problem.

## Output

`Dirty debug :(` if the attempts cost the runner-up the first place, otherwise
`No chance.`.

## Checking

Repository tests compare the output tokens exactly; whitespace between tokens is insignificant.

## Examples

### Example 1

Input:

```
450 550
1 0 0 2 0 0 0 1 0 1
```

Output:

```
No chance.
```

### Example 2

Input:

```
450 549
1 0 0 2 0 0 0 1 0 1
```

Output:

```
Dirty debug :(
```

## Solution

Subtract 20 minutes per rejected attempt from T2. The runner-up wins only if the result is strictly less than T1; equality preserves the original order. The ten additions and one comparison take O(1) arithmetic work. For raw input length I, parsing takes O(I); the Python token arrays and Rust whole-input String require O(I) storage, while the streaming C++/Go/Java computations keep bounded numeric state.

Pitfalls:

- equal clean time is still a loss (test 03), one minute less is a win
  (test 04);
- the answers end in a period and in a sad face, both part of the
  expected text.

The answers match an independent accepted implementation on 100 random
tests.

## Optimized solutions

The optimized Java parses numbers byte by byte from `System.in` instead of `Scanner`. Its paired Accepted is 0.093 s / 368 KB, versus 0.109 s / 1600 KB for the teaching file: 14.7% less displayed time and 77% less memory. This is one pair of measured runs, about one timer tick apart; it does not prove a stable speedup on every run.

`1636_implementation_optimized.py`. Keep the strict comparison T2-20*sum(rejections)<T1; equality must still produce No chance. Read integer byte tokens through a map and consume the remaining ten counts directly with sum, instead of building the separate integer attempts list and decoded input. Work is O(P) for P=10 rejected-attempt counts; parser token storage remains. The standalone judge program explicitly flushes stdout before os._exit(0), skipping normal interpreter finalization. Its own Accepted measures the memory gain. The exit change alone does not improve asymptotic complexity, and its runtime benefit is not a portable guarantee. The simple version remains unchanged.

Compared with `1636_implementation.py`: time 0.078 s → 0.109 s; memory 428 KB → 216 KB.

## Language notes

The historical 18 November 2026 snapshot used other authors on then-current compilers, with no ID/date cutoff. It recorded the retained PyPy file at time place 62/80 and memory place 1/80. Those ranks describe that snapshot only.

Use the current shared [rating criteria](../../RATING_CRITERIA.md) for every family: top ten or top 15% when the usual cohort applies, with the documented reference/tick override for 1–10 rivals on the exact compiler. Exclude rival times below 0.015 s, floor only our own time, and compare only time when our memory is strictly below 1024 KB. A 30% improvement or separate first-place target is not an admission rule; missing rivals do not create a numerical pass.

The current cached audit finds C++, Go, Rust and the teaching CPython qualifying; optimized Java supplies Java coverage. The slower retained PyPy alternative is Accepted but still misses the time target, so its existing star remains. Python’s token split still allocates O(I) storage even with lazy integer conversion and no separate attempts list; flushing before os._exit preserves output only for this standalone program. Simple Java is preserved for clarity and does not need the optimized speed target. All seven source bytes and their actual compiler/Accepted/time/memory pairs remain unchanged.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|------------|
| [1636_implementation.cpp](1636_implementation.cpp) | G++ 13.2 x64 | implementation | O(1) | AC | 0.015 s | 116 KB | 11303772 |
| [1636_implementation.go](1636_implementation.go) | Go 1.14 x64 | implementation | O(1) | AC | 0.031 s | 1064 KB | 11288447 |
| [1636_implementation.java](1636_implementation.java) | Java 1.8 | implementation | O(1) | AC | 0.109 s | 1600 KB | 11288449 |
| [1636_implementation.py](1636_implementation.py) | Python 3.12 x64 | implementation | O(1) | AC | 0.078 s | 428 KB | 11288448 |
| [1636_implementation.rs](1636_implementation.rs) | Rust 1.75 x64 | implementation | O(1) | AC | 0.015 s | 244 KB | 11303773 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|------------|
| [1636_implementation_optimized.java](1636_implementation_optimized.java) | Java 1.8 | implementation | O(1) | AC | 0.093 s | 368 KB | 11303765 |
| [1636_implementation_optimized.py](1636_implementation_optimized.py) \* | PyPy 3.10 x64 | implementation | O(P), P=10 | AC | 0.109 s | 216 KB | 11325073 |

\* Accepted; the rating target is not yet met. This version may be optimized further.
