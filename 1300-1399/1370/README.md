# 1370. Reading a Circular Digit Window

[Timus 1370](https://acm.timus.ru/problem.aspx?space=1&num=1370) · difficulty 89 · implementation

Original problem by Stanislav Vasiliev, from the Ninth Ural Team Student Programming Championship, Yekaterinburg, April 19–24, 2005.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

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

The exact-text runner normalizes CRLF and CR to LF, removes trailing whitespace from each whole output and compares the remaining text literally. Leading zeros, meaningful spaces and internal line breaks are significant.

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

The basic streaming Python alternative reduces rotation to start=M mod N. While reading digit i, retain it only when offset=(i-start) mod N is below ten, storing it at that output offset. N>=11 makes the ten offsets distinct. This preserves wrapping and leading zeros without retaining a wheel list. Work is O(N), with ten answer bytes plus the bounded65536-byte tokenizer, split tokens and partial-token storage. Only the answer is decoded, stdout is flushed before os._exit(0), and no portable whole-process time or memory benefit is guaranteed. The readable version remains.

## Optimized solutions

The Java alternative parses numbers manually, stores wheel digits as bytes and writes the ten selected digits in one output array. It retains the same circular-window indexing.

The C++ alternative reads digit characters into a fixed array and emits the ten selected ones with putchar, without numeric conversion or an output std::string.

optimized Rust implementation. Reduce the rotation to start=M mod N. While reading digit i, store it only if offset=(i-start) mod N is below ten, at that output offset. Since N>=11, these ten offsets are distinct and each is filled once. This preserves wraparound and leading zeros while dropping the stored wheel. O(N) time and ten output bytes. Use a fixed ten-byte array and O(1) numeric state; emit digits as ASCII bytes with no output String. The Rust variant reads and writes through the C runtime, without retaining a decoded input String or building a formatted output String. The simple Accepted source is preserved.

## Language notes

The [shared criteria](../../RATING_CRITERIA.md) apply. Both C++ sources and both CPython sources qualify. Java uses its alternative for qualifying coverage; its distinct basic version remains readable teaching code. Go passes both metrics against its exact-compiler sparse reference. Rust explicitly uses eligible older versions of the same family and both sources qualify by numerical ranking. The current rows record exact-source paired observations, not controlled evidence of startup or memory gains.

Reading all digits costs O(N), or O(I+N) including I input bytes; only the ten lookups after reading are O(1). Simple C++/Go/Java retain O(N) wheel data plus bounded I/O buffers; Python/Rust retain full input and wheel references, O(I+N). Fast Java retains O(N) bytes plus its fixed parser/output buffers. Fast C++ has a fixed 1000-byte array, O(MAX_N), constant for this cap. Fast Rust retains ten answer bytes and constant numeric state, O(1) storage. Streaming Python retains ten answer bytes plus a bounded 65536-byte parser chunk, split tokens and an unfinished token, O(B+L) for chunk size B and partial-token length L; it avoids a separate wheel array. The suspended tokenizer can still retain a block and tokens containing the entire ordinary input.

Current table roles follow the [implementation policy](../../IMPLEMENTATION_POLICY.md). The basic table preserves readable solutions and useful different algorithms; a qualifying basic already closes its language. Separate optimized rows are selected by recorded time first and lower memory at equal time. Historical tuning names do not override the table roles.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1370_implementation.cpp](1370_implementation.cpp) | G++ 13.2 x64 | implementation | O(N) | AC | 0.015 s | 196 KB | 11285595 |
| [1370_implementation.go](1370_implementation.go) | Go 1.14 x64 | implementation | O(N) | AC | 0.015 s | 1108 KB | 11285596 |
| [1370_implementation.java](1370_implementation.java) | Java 1.8 | implementation | O(N) | AC | 0.125 s | 1892 KB | 11285599 |
| [1370_implementation.py](1370_implementation.py) | Python 3.12 x64 | implementation | O(N) | AC | 0.062 s | 404 KB | 11285597 |
| [1370_implementation.rs](1370_implementation.rs) | Rust 1.75 x64 | implementation | O(N) | AC | 0.015 s | 244 KB | 11285600 |
| [1370_implementation_parsing.py](1370_implementation_parsing.py) | Python 3.12 x64 | implementation | O(N) | AC | 0.062 s | 776 KB | 11340809 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1370_implementation_optimized.cpp](1370_implementation_optimized.cpp) | G++ 13.2 x64 | implementation | O(N) | AC | 0.015 s | 120 KB | 11303744 |
| [1370_implementation_optimized.java](1370_implementation_optimized.java) | Java 1.8 | implementation | O(N) | AC | 0.093 s | 340 KB | 11303603 |
| [1370_implementation_optimized.rs](1370_implementation_optimized.rs) | Rust 1.75 x64 | implementation | O(N) | AC | 0.015 s | 52 KB | 11324865 |
