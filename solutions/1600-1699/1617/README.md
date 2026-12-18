# 1617. Matching Wheel Sets by Diameter

[Timus 1617](https://acm.timus.ru/problem.aspx?space=1&num=1617) · difficulty 65 · implementation

Original problem by Vladimir Yakovlev, from the Twelfth Ural Championship in Sports Programming, March 29, 2008.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

A depot has n wheel pairs (1 ≤ n ≤ 150), each of an integer diameter
from 600 to 700 mm. A tram car needs four wheel pairs of the same
diameter. How many cars can be equipped?

Time limit: 0.5 seconds. Memory limit: 64 MB.

## Input

The first line contains n. Each of the next n lines contains one diameter.

## Output

The number of cars.

## Checking

Repository tests compare the output tokens exactly; whitespace between tokens is insignificant.

## Examples

### Example 1

Input:

```
12
600
700
600
650
700
600
650
700
600
700
650
650
```

Output:

```
3
```

## Solution

Count the pairs of each diameter. A diameter with c pairs equips ⌊c / 4⌋
cars, and the diameters do not interact, so the answer is the sum over
all diameters. `O(n)`.

Pitfalls:

- leftover pairs of different diameters cannot be combined (test 04);
- eight pairs of one size equip two cars, not one (test 03).

## Optimized solutions

optimized Python implementation counts the 101 diameters 600..700 and sums floor(frequency/4). It reads binary input and all remaining tokens after n; the valid input contains exactly n diameters. The token list retains the input, so storage is O(I+101), not constant-space streaming; I is the input length. Arithmetic takes O(n+101). It writes the complete short answer directly to fd 1 with os.write before os._exit(0). This bypasses Python buffered stdout, so there is no Python output buffer to flush; exit then skips interpreter cleanup in the standalone judge process. It does not change the grouping algorithm or guarantee portable performance. The teaching Counter version remains.

optimized Java implementation keeps one byte per diameter with the count modulo four. On reaching four, it increments the answer and resets the remainder. Between inputs each bin is 0..3, so signed byte is safe and no final sum over bins is needed. All n numeric inputs are consumed before output, allowing the 256-byte input array to be reused for the answer without destroying needed values. Its generic integer writer reserves 12 bytes and reverses only newly written digits; long magnitude also handles a signed int’s minimum. The actual answer is only 0..37. Grouping uses 101 bytes and fixed I/O storage, O(n) arithmetic and O(I) parsing/output work.

## Language notes

Teaching C++/Go/Java use 701 integer counters indexed directly by diameter 0..700, rather than 101 offset bins. With that fixed domain their numeric space is O(701), and initialization/final summation cost O(701) in addition to n inputs. Teaching Python uses a Counter with U≤min(n,101) keys and retains all input tokens plus a temporary n-token slice, O(I+U) storage. Teaching Rust retains the whole input String as well as 701 usize counters: O(I+701). Scanner/buffer/runtime object overhead is separate from grouping state. Python’s optimized 101-bin list still retains split input, O(I+101), while optimized Java has 101 byte remainders and one shared 256-byte I/O array. The maximum answer is floor(150/4)=37.

The current source-bound audit confirms coverage in all five families under the shared [rating policy](../../RATING_CRITERIA.md). C++, Go and Rust teaching files already qualify; the distinct optimized Java and Python sources have their own exact-source Accepted evidence and qualify. Meaningful teaching versions remain. The policy compares only time strictly below 1024 KB, uses the prescribed reference for 1–10 exact-compiler rivals, taking the larger time allowance of 15% or one displayed tick and allowing 15% more memory when our usage is at least 1024 KB, excludes rivals below 0.015 s and floors only our own faster times. Numerical admission has no separate first-place or percentage-improvement requirement. Selecting a separate optimized row still requires lower paired recorded time, or equal normalized time with strictly lower memory, under the implementation policy.

The paired table receipts record lower time at higher memory for optimized Python. A single favorable observation does not establish a general speedup.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|------------|
| [1617_implementation.cpp](1617_implementation.cpp) | G++ 13.2 x64 | implementation | O(n) | AC | 0.015 s | 128 KB | 11288341 |
| [1617_implementation.go](1617_implementation.go) | Go 1.14 x64 | implementation | O(n) | AC | 0.015 s | 1092 KB | 11288342 |
| [1617_implementation.java](1617_implementation.java) | Java 1.8 | implementation | O(n) | AC | 0.140 s | 1680 KB | 11288344 |
| [1617_implementation.py](1617_implementation.py) | Python 3.12 x64 | implementation | O(n) | AC | 0.093 s | 368 KB | 11288343 |
| [1617_implementation.rs](1617_implementation.rs) | Rust 1.75 x64 | implementation | O(n) | AC | 0.015 s | 240 KB | 11303771 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|------------|
| [1617_implementation_optimized.java](1617_implementation_optimized.java) | Java 1.8 | implementation | O(N) time; 101 byte remainders | AC | 0.078 s | 336 KB | 11333996 |
| [1617_implementation_optimized.py](1617_implementation_optimized.py) | Python 3.12 x64 | implementation | O(N+101) time; O(I+101) storage | AC | 0.062 s | 724 KB | 11333475 |
