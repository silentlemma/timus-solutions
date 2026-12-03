# 1224. Turns of a robot that sweeps a rectangle in a spiral

[Timus 1224](https://acm.timus.ru/problem.aspx?space=1&num=1224) · difficulty 65 · math

Original problem from the Central Russia regional quarterfinal of the ACM ICPC 2002–2003, Rybinsk, October 2002.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

**Current comment-revision Accepted.** `1224_math_optimized.java` — #11335681, 0.093 s / 380 KB. Executable algorithms are unchanged. Each time/memory pair belongs to that exact source-matched submission; earlier comparisons below are historical.

## Task

A robot starts at the top left cell of a field of `N` rows and `M`
columns, both up to `2³¹ − 1`, heading right, and covers every cell along
a clockwise spiral that winds towards the middle. Count its turns.

Time limit: 1 second. Memory limit: 64 MB.

## Input

Two positive integers, in order: rows `1 ≤ N ≤ 2³¹ − 1` and columns `1 ≤ M ≤ 2³¹ − 1`.

## Output

The number of turns.

## Checking

Repository tests compare the output tokens exactly; whitespace between tokens is insignificant.

## Examples

### Example 1

Input:

```
5 2
```

Output:

```
3
```

## Acceptance update

Refreshed files: [1224_math.py](1224_math.py), [1224_math.rs](1224_math.rs). Their new exact-source Accepted results are listed in the solution tables. Earlier comparison measurements and rankings for these files refer to preceding source snapshots and are retained as historical evidence. The cached audit confirms qualifying coverage in every available language. Teaching versions are retained for clarity; a source that also serves as the fast version must meet the performance criterion.

## Solution

The path alternates horizontal and vertical runs, starting with a
horizontal one, and turns once between two runs. Each horizontal run
uses up a row and each vertical run a column, as the spiral peels the
field from the outside.

If `N ≤ M`, the rows run out first, after `N` horizontal and `N − 1`
vertical runs, which is `2N − 1` runs and `2(N − 1)` turns. Otherwise the
columns run out first, after `M` runs of each kind: `2M` runs and
`2M − 1` turns. `O(1)`.

Pitfalls:

- a single row needs no turn at all, but a single column with `N > 1` needs one,
  since the robot starts heading right;
- the answer reaches about `4.3·10⁹`, beyond signed 32-bit integers.

The formula was checked by simulating the robot on every field up to
14 × 14, and compared with a separately written solution on every test.

## Optimized solutions

The current exact-source CPython 3.12 receipt for `1224_math_optimized.py` is #11327019 at 0.062 s / 660 KB. Saved 2026-11-20 ranks are time 3/296, memory 291/296. It passes on time alone below 1024 KB, without a separate language target or asterisk. Current simple Python #11330226 is 0.078 s / 352 KB: the selected optimized run records less time and more memory. Earlier PyPy 3.10 #11324840 at 0.125 s / 196 KB is a distinct historical pair; do not combine its memory with the CPython time or present it as the current selected receipt.

**Historical measurements before the comment-only resubmission.** The optimized Java solution reads the input in 1 KB blocks and parses
the two numbers by hand instead of using `Scanner`: 348 KB instead of
1564 KB, with the same time.

`1224_math_optimized.py` uses the same spiral-turn formula, bounded integer arithmetic and direct byte-token input. It flushes stdout before os._exit(0), without a new spiral algorithm or a portable teardown speedup guarantee. The historical PyPy pair lowered recorded memory relative to an earlier base; the currently selected CPython pair instead uses more memory than the current base. Both Python readers retain the complete two-dimension input bytes/tokens, so input storage is O(I) for I bytes, separate from O(1) arithmetic state.

Historical comparison: earlier base Python 0.078 s / 372 KB versus optimized PyPy 0.125 s / 196 KB. These are earlier source/runtime measurements, not the current simple/optimized CPython table pair.

`1224_math_optimized.rs`. Keep the spiral-turn formula: 2*(N-1) when N<=M, otherwise 2*M-1. It handles a single row or column without simulation. The result can exceed signed 32-bit range for the stated dimensions, so Rust uses i64 and Python exact integers. O(1) bounded arithmetic and storage. Retain only the two dimensions and answer rather than the input String and value vector. The Rust variant reads and writes through the C runtime, without retaining a decoded input String or building a formatted output String. The simple Accepted source is preserved.

Historical comparison: earlier simple Rust 0.031 s / 208 KB versus optimized 0.015 s / 56 KB. Current simple Rust #11330227 is 0.015 s / 212 KB, so it ties optimized #11324853 in time. All three pairs remain distinct; no new speedup is inferred from the old base.

## Language notes

Use the shared [rating criteria](../../RATING_CRITERIA.md) with cached exact-source receipts. Simple C++/Go, optimized Java/Python and both Rust versions qualify. Simple Java/Python remain unstarred teaching sources where they miss the numerical target. Every qualifying row except Go is below 1024 KB and requires time only; Go at 1076 KB requires both metrics and its exact-compiler reference comparison. Rust uses the same-language fallback, not admission from an empty sample or memory gain. Earlier PyPy ranks 283/296 in time and 4/296 in memory are historical. No separate first-place or 30%-gain rule applies.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|------------|
| [1224_math.cpp](1224_math.cpp) | G++ 13.2 x64 | math | O(1) | AC | 0.015 s | 128 KB | 11283705 |
| [1224_math.go](1224_math.go) | Go 1.14 x64 | math | O(1) | AC | 0.015 s | 1076 KB | 11283706 |
| [1224_math.java](1224_math.java) | Java 1.8 | math | O(1) | AC | 0.093 s | 1564 KB | 11283708 |
| [1224_math.py](1224_math.py) | Python 3.12 x64 | math | O(1) | AC | 0.078 s | 352 KB | 11330226 |
| [1224_math.rs](1224_math.rs) | Rust 1.75 x64 | math | O(1) | AC | 0.015 s | 212 KB | 11330227 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|------------|
| [1224_math_optimized.java](1224_math_optimized.java) | Java 1.8 | math | O(1) | AC | 0.093 s | 380 KB | 11335681 |
| [1224_math_optimized.py](1224_math_optimized.py) | Python 3.12 x64 | math | O(1) | AC | 0.062 s | 660 KB | 11327019 |
| [1224_math_optimized.rs](1224_math_optimized.rs) | Rust 1.75 x64 | math | O(1) | AC | 0.015 s | 56 KB | 11324853 |
