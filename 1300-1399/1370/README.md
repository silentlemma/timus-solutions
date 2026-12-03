# 1370. Reading a Circular Digit Window

[Timus 1370](https://acm.timus.ru/problem.aspx?space=1&num=1370) · difficulty 89 · implementation

Original problem by Stanislav Vasiliev, from the Ninth Ural Team Student Programming Championship, Yekaterinburg, April 19–24, 2005.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

**Current comment-revision Accepted.** `1370_implementation_optimized.py` — #11335769, 0.062 s / 732 KB. Executable algorithms are unchanged. Each time/memory pair belongs to that exact source-matched submission; earlier comparisons below are historical.

## Task

A wheel carries N digits, 11 ≤ N ≤ 1000, around its rim, and a window
shows 10 consecutive ones, at first digits 1 to 10. Every click turns
the wheel by one digit, so after one click the window shows digits 2 to
11. Given M clicks (1 ≤ M ≤ 32 767), print the 10 digits in the window.

Time limit: 1 second. Memory limit: 64 MB.

## Input

N and M, then the N digits, one per line.

## Output

The 10 digits in the window, leading zeros included.

## Checking

Repository tests compare the complete output text, ignoring only trailing whitespace. Preserve meaningful spaces, line breaks, case and punctuation.

## Examples

### Example 1

Input:

```
11 9
0
1
2
3
4
5
6
7
8
9
0
```

Output:

```
9001234567
```

## Solution

After M clicks the window starts at digit M (counting from 0), and the
wheel wraps around, so the answer is digits (M + i) mod N for
i = 0 … 9. `O(1)` after reading the input.

Pitfalls:

- M can be many times larger than N (test 05);
- the window can wrap past the last digit (example);
- the answer is printed as digits, with its leading zeros (test 03).

## Optimized solutions

The optimized Java solution parses the numbers by hand instead of
`Scanner`, keeps the digits as bytes and writes the ten digits of the
window as one byte array: 0.093 s instead of 0.125 s and 340 KB instead
of 1892 KB.

The optimized C++ solution reads the digits as characters into a fixed
array and prints the ten of them with `putchar`, with no conversion to
numbers and no `std::string`: 120 KB instead of 196 KB, with the same
time.

`1370_implementation_optimized.py`. Reduce the rotation to start=M mod N. While reading digit i, store it only if offset=(i-start) mod N is below ten, at that output offset. Since N>=11, these ten offsets are distinct and each is filled once. This preserves wraparound and leading zeros while dropping the stored wheel. O(N) time and ten output bytes. Use a bytearray of ten positions and the bounded 65536-byte chunk tokenizer. Parser token/block storage remains, but no N-element digit list is retained; only the ten-byte answer is decoded. The standalone judge program explicitly flushes stdout before os._exit(0), skipping normal interpreter finalization. The current CPython Accepted #11335769 uses 732 KB versus 404 KB for the simple CPython receipt #11285597: 328 KB more, with both at 0.062 s. Avoiding the wheel does not guarantee a lower whole-process measurement; the parser still keeps its block and tokens. The earlier 244 KB PyPy observation below is historical. The exit change alone does not improve asymptotic complexity, and its runtime benefit is not a portable guarantee. The simple version remains unchanged.

**Historical measurements before the comment-only resubmission.** Compared with `1370_implementation.py`: time 0.062 s → 0.14 s; memory 404 KB → 244 KB.

`1370_implementation_optimized.rs`. Reduce the rotation to start=M mod N. While reading digit i, store it only if offset=(i-start) mod N is below ten, at that output offset. Since N>=11, these ten offsets are distinct and each is filled once. This preserves wraparound and leading zeros while dropping the stored wheel. O(N) time and ten output bytes. Use a fixed ten-byte array and O(1) numeric state; emit digits as ASCII bytes with no output String. The Rust variant reads and writes through the C runtime, without retaining a decoded input String or building a formatted output String. The simple Accepted source is preserved.

**Historical measurements before the comment-only resubmission.** Compared with `1370_implementation.rs`: time 0.015 s → 0.015 s; memory 244 KB → 52 KB.

## Language notes

Use the shared [criteria](../../RATING_CRITERIA.md), without separate first-place or 30% improvement admission. Only memory strictly below 1024 KB excludes memory; exactly 1024 KB requires both metrics. Exclude rivals below 0.015 s and floor only our own time. C++ base/fast time 1/133 passes. Go has two exact-compiler rivals: the second reference gives limits 0.046 s / 1628.40 KB, both required and passed by 0.015 s / 1108 KB. Java fast time 14/165 passes the top-15% cutoff 25; its base fails both ranks 92/165 and 42/165. Python base time 5/179 passes. The earlier PyPy result (time rank 170/179, cutoff 27) is historical. The current streaming CPython receipt #11335769 qualifies; its paired measurements and current marker are shown in the table. Rust has two eligible older-compiler rivals in the same-language fallback; both time ranks 1/3 pass, not an empty sample or improvement admission. Paired runtime-specific measurements and meaningful simple versions remain.

Reading all digits costs O(N), or O(I+N) including I input bytes; only the ten lookups after reading are O(1). Simple C++/Go/Java retain O(N) wheel data plus bounded I/O buffers; Python/Rust retain full input and wheel references, O(I+N). Fast Java retains O(N) bytes plus its fixed parser/output buffers. Fast C++ has a fixed 1000-byte array, O(MAX_N), constant for this cap. Fast Rust retains ten answer bytes and constant numeric state, O(1) storage. Fast Python retains ten answer bytes plus a bounded 65536-byte parser chunk, split tokens and an unfinished token, O(B+L) for chunk size B and partial-token length L; it does not retain the wheel.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|------------|
| [1370_implementation.cpp](1370_implementation.cpp) | G++ 13.2 x64 | implementation | O(N) | AC | 0.015 s | 196 KB | 11285595 |
| [1370_implementation.go](1370_implementation.go) | Go 1.14 x64 | implementation | O(N) | AC | 0.015 s | 1108 KB | 11285596 |
| [1370_implementation.java](1370_implementation.java) | Java 1.8 | implementation | O(N) | AC | 0.125 s | 1892 KB | 11285599 |
| [1370_implementation.py](1370_implementation.py) | Python 3.12 x64 | implementation | O(N) | AC | 0.062 s | 404 KB | 11285597 |
| [1370_implementation.rs](1370_implementation.rs) | Rust 1.75 x64 | implementation | O(N) | AC | 0.015 s | 244 KB | 11285600 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|------------|
| [1370_implementation_optimized.cpp](1370_implementation_optimized.cpp) | G++ 13.2 x64 | implementation | O(N) | AC | 0.015 s | 120 KB | 11303744 |
| [1370_implementation_optimized.java](1370_implementation_optimized.java) | Java 1.8 | implementation | O(N) | AC | 0.093 s | 340 KB | 11303603 |
| [1370_implementation_optimized.py](1370_implementation_optimized.py) | Python 3.12 x64 | implementation | O(N) | AC | 0.062 s | 732 KB | 11335769 |
| [1370_implementation_optimized.rs](1370_implementation_optimized.rs) | Rust 1.75 x64 | implementation | O(N) | AC | 0.015 s | 52 KB | 11324865 |