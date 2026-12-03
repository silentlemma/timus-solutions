# 1617. Matching Wheel Sets by Diameter

[Timus 1617](https://acm.timus.ru/problem.aspx?space=1&num=1617) · difficulty 65 · implementation

Original problem by Vladimir Yakovlev, from the Twelfth Ural Championship in Sports Programming, March 29, 2008.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

**Current source verification.** The current solution tables below now use source-verified Accepted receipts for the revised files. Earlier review notes mentioning pending submissions or historical table pairs describe the checkpoint before resubmission; those pending-Accepted statements are superseded by this verification. Time and memory in each current row come from its single listed submission. Separate simple versions are retained for clarity and are not optimization targets.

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

`1617_implementation_optimized.py` counts the 101 diameters 600..700 and sums floor(frequency/4). It reads binary input and all remaining tokens after n; the valid input contains exactly n diameters. The token list retains the input, so storage is O(I+101), not constant-space streaming; I is the input length. Arithmetic takes O(n+101). It writes the complete short answer directly to fd 1 with os.write before os._exit(0). This bypasses Python buffered stdout, so there is no Python output buffer to flush; exit then skips interpreter cleanup in the standalone judge process. It does not change the grouping algorithm or guarantee portable performance. The teaching Counter version remains.

`1617_implementation_optimized.java` keeps one byte per diameter with the count modulo four. On reaching four, it increments the answer and resets the remainder. Between inputs each bin is 0..3, so signed byte is safe and no final sum over bins is needed. All n numeric inputs are consumed before output, allowing the 256-byte input array to be reused for the answer without destroying needed values. Its generic integer writer reserves 12 bytes and reverses only newly written digits; long magnitude also handles a signed int’s minimum. The actual answer is only 0..37. Grouping uses 101 bytes and fixed I/O storage, O(n) arithmetic and O(I) parsing/output work.

The two current optimized sources now add English explanatory comments only; executable statements are unchanged. Their exact final bytes await new Accepted receipts. The unchanged table pairs below remain historical measurements of the previous files without these added comments, not evidence for the revised bytes: Python 3.12 #11327789, 0.062 s / 660 KB; Java 1.8 #11327764, 0.078 s / 368 KB. Archived 2026-11-20 ranks were time/memory 1/104 and 90/104 for Python, 1/221 and 6/221 for Java. Both historical runs meet the shared time criterion below 1024 KB; there is no separate first-place-in-both target or current asterisk on either row.

Still earlier distinct optimized runs retain their own historical pairs: Python #11325072, 0.125 s / 244 KB; Java #11303764, 0.109 s / 336 KB. Teaching Python #11288343 is 0.093 s / 368 KB and teaching Java #11288344 is 0.140 s / 1680 KB. These values belong to separate submissions and cannot be mixed or assigned to the comment revisions. Teaching sources and all table metadata remain unchanged.

## Language notes

Teaching C++/Go/Java use 701 integer counters indexed directly by diameter 0..700, rather than 101 offset bins. With that fixed domain their numeric space is O(701), and initialization/final summation cost O(701) in addition to n inputs. Teaching Python uses a Counter with U≤min(n,101) keys and retains all input tokens plus a temporary n-token slice, O(I+U) storage. Teaching Rust retains the whole input String as well as 701 usize counters: O(I+701). Scanner/buffer/runtime object overhead is separate from grouping state. Python’s optimized 101-bin list still retains split input, O(I+101), while optimized Java has 101 byte remainders and one shared 256-byte I/O array. The maximum answer is floor(150/4)=37.

Use the common [rating policy](../../RATING_CRITERIA.md) for all languages: top 10 or top 15% in applicable metrics, with the specified small-cohort reference and one-tick allowance; below strictly 1024 KB compare only time. C++, Go and Rust teaching files already qualify. Optimized Java/Python historical receipts meet the numerical threshold, but their comment revisions require fresh exact-byte Accepted before they restore source-verified coverage. Separate teaching versions remain for correctness and clarity. Historical 18 November 2026 cohort notes do not define a new rank; own times below 0.015 s are floored while rival times below 0.015 s are excluded under the current policy. No separate 30% improvement rule applies.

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
