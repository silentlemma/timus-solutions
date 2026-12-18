# 1606. Slalom

[Timus 1606](https://acm.timus.ru/problem.aspx?space=1&num=1606) · difficulty 713 · greedy

Original problem by Alexander Toropov, prepared by Alexander Ipatov, from the Ninth Ural State University Open Personal Contest, March 1, 2008.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

Up to 50000 flags stand on a slope, all with different x and different
y. Petya skis down from the start line y = 100000 to the finish line
y = 0 along a broken line whose corners are flags, always going down,
and must change direction left/right at every flag touched; flags can
also be passed straight through without touching. Touch as many flags
as possible and print them in order. Any best list is accepted.

All coordinates are integers with `1 <= x_i, y_i <= 99999`.

Time limit: 1 second. Memory limit: 64 MB.

## Input

The first line contains one integer n, 1 ≤ n ≤ 50000. The next n lines contain integer pairs (xᵢ,yᵢ), 1 ≤ xᵢ,yᵢ ≤ 99999. All x coordinates are pairwise distinct, and all y coordinates are pairwise distinct. Flag i is the i-th input pair, numbered from 1; input order need not follow height.

## Output

Print the maximum number k of touched flags on the first line, then k distinct original input IDs in 1..n on the second line, in touch order. Their heights strictly decrease and successive horizontal steps alternate direction. Any maximum list is valid; the sample path is not unique.

## Checking

The local checker splits whitespace and requires digit-only integer tokens. It compares the reported count with the first integer of the reference output, then requires exactly that many distinct IDs in 1..n. It verifies strictly decreasing y and alternating signs of consecutive x differences. It does not require the reference path, and whitespace layout is irrelevant. Out-of-range/repeated IDs, missing/extra tokens, wrong counts, upward moves or a missing turn are rejected. The reference count supplies the optimum; the checker does not independently solve the optimization problem.

## Examples

### Example 1

Input:

```
6
4 7
9 3
2 9
5 1
8 8
1 5
```

Output:

```
5
3 5 6 2 4
```

### Example 2

Input:

```
3
3 3
1 1
2 2
```

Output:

```
2
1 2
```

## Solution

The skier always goes down, so the touched flags come in order of
falling y. Sorted that way, their x coordinates must zigzag: each step
goes the other way sideways from the step before. The start and the
finish lines can be reached at any point, so the first and the last
step impose nothing. The task is the longest zigzag subsequence of the
x coordinates.

Split the sorted sequence into maximal runs in which x only grows or
only falls. Taking the first flag, the flag where each run turns and the
last flag gives a zigzag with one flag more than there are runs, and no
zigzag can be longer, since each of its steps needs a run of its own.
After sorting this is a single pass: `O(n log n)`.

The tests use a checker that accepts any list of the right length that
goes down and turns at every flag. The length was checked against an
exhaustive search over all subsets of up to 8 flags.

Pitfalls:

- the answer is not unique: in the first example x = 4 or x = 1 can be
  the third flag, and the output may differ from the example;
- a single flag is a valid descent with one touch (test 03);
- if x only grows down the slope, at most two flags can
  be touched (test 05).

## Optimized solutions

Let H=100000, the largest height-array index, rather than the largest height present in the input. Every indexed implementation allocates and scans H+1 entries, even for n=1 or low heights. Including initialization and output, it takes O(n+H) time and O(n+H) storage, compared with O(n log n) time and O(n) stored flags/path for sorting. At most n−1 nonzero lateral differences give at most n touched flags. Keeping a farther endpoint while the direction stays the same preserves the number of turns and leaves at least the same choices for the next reversal; a reversal appends a new endpoint. The descending-height order is equivalent to sorting because y coordinates are unique.

Index flags by height and scan from the start line down to the finish. For each run in the same lateral direction, keep only the flag at its farthest end.

**Timus submissions for the optimized versions**

`1606_sorting_greedy.cpp` (G++ 13.2 x64) №11321028 · `1606_sorting_greedy.go` (Go 1.14 x64) №11317457 · `1606_sorting_greedy.java` (Java 1.8) №11317468.

**Timus submissions for the simple versions**

G++ 13.2 x64 №11322284 · Python 3.12 x64 №11321792 · Rust 1.75 x64 №11321797 · Go 1.14 x64 №11322427 · Java 1.8 №11322428.

## Language notes

C++/Go/Rust store indexed heights and path IDs as 16-bit unsigned values; Java uses unsigned 16-bit char arrays, and Python uses array("H") on the tested platforms. IDs up to 50000 fit, while x coordinates up to 99999 require the separate 32-bit int arrays (Python uses integer objects). C++ reserves fixed arrays for the maximum 50000 flags; Go/Java/Rust size the coordinate/path arrays from n. These choices reduce representation costs without changing the greedy algorithm. Python reads tokens line by line and emits 1024-ID blocks; C++/Go/Java/Rust use bounded input/output buffers. Teaching Python/Rust retain the complete input; raw text length I and a Python input line may add O(I) peak storage separately from the numeric arrays.

Current cached C++, Java, Python and Rust optimized versions qualify; the last three teaching versions also qualify, while teaching C++ remains a clear sorting alternative. Go has no eligible rival after compiler and language fallbacks: its numerical ranking is unknown, not a measured failure. Its exact Accepted indexed source has a separate, source-bound qualitative approval against C++; this is not an invented rank. Apply the common rating policy, comparing only time below strictly 1024 KB (optimized C++604 KB/Rust 596 KB); other rows still use both metrics. Preserve the teaching implementations and each paired Accepted ID/time/memory value.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|---|
| [1606_greedy.cpp](1606_greedy.cpp) | G++ 13.2 x64 | greedy | O(n log n) | AC | 0.062 s | 1372 KB | 11322284 |
| [1606_greedy.go](1606_greedy.go) | Go 1.14 x64 | greedy | O(n log n) | AC | 0.109 s | 7556 KB | 11322427 |
| [1606_greedy.java](1606_greedy.java) | Java 1.8 | greedy | O(n log n) | AC | 0.187 s | 7152 KB | 11322428 |
| [1606_greedy.py](1606_greedy.py) | Python 3.12 x64 | greedy | O(n log n) | AC | 0.187 s | 18324 KB | 11321792 |
| [1606_greedy.rs](1606_greedy.rs) | Rust 1.75 x64 | greedy | O(n log n) | AC | 0.031 s | 5976 KB | 11321797 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|---|
| [1606_sorting_greedy.go](1606_sorting_greedy.go) \* | Go 1.14 x64 | sorting, greedy | O(n + H) | AC | 0.031 s | 1544 KB | 11317457 |
| [1606_sorting_greedy.java](1606_sorting_greedy.java) | Java 1.8 | sorting, greedy | O(n + H) | AC | 0.14 s | 2936 KB | 11317468 |
| [1606_sorting_greedy.cpp](1606_sorting_greedy.cpp) | G++ 13.2 x64 | sorting, greedy | O(n + H) | AC | 0.031 s | 604 KB | 11321028 |
| [1606_sorting_greedy.py](1606_sorting_greedy.py) | Python 3.12 x64 | sorting, greedy | O(n + H) | AC | 0.14 s | 2996 KB | 11322429 |
| [1606_sorting_greedy.rs](1606_sorting_greedy.rs) | Rust 1.75 x64 | sorting, greedy | O(n + H) | AC | 0.046 s | 596 KB | 11322430 |

\* Retained Go marker: numerical ranking is unknown because no eligible rival exists; it does not assert a measured failure. The source-bound qualitative approval is separate from a ranking. Missing data or that approval alone does not automatically add or remove the marker.
