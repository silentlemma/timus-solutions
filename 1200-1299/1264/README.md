# 1264. Counting lines in an expanded frequency function

[Timus 1264](https://acm.timus.ru/problem.aspx?space=1&num=1264) · difficulty 21 · math

Original problem by Den Raskovalov, from the Open Team Programming Contest for Schoolchildren of the Sverdlovsk Region, October 11, 2003.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

**Current Accepted receipts.** These revised files now have their own source-matched Accepted: `1264_math_optimized.go` — #11334923, 0.031 s / 804 KB; `1264_math_optimized.java` — #11334941, 0.078 s / 360 KB. The tables use the time and memory from each single listed submission. Comparisons and rank observations labelled historical below refer to earlier receipts and do not override the current tables. Readable basic versions remain.

**Current rating check (saved cohorts).** Covered language families: cpp, go, java, python, rust. Memory below 1024 KB is ignored; at or above 1024 KB both time and memory are checked. Basic teaching versions are retained regardless of speed when another source covers the language.

## Task

A function counts how many times each value from 0 to M occurs in an
array of N elements, written as one `if` line for every element and
every value (0 ≤ N, M ≤ 40 000). One line takes one second to write.
How many seconds does the whole function take?

Time limit: 1 second. Memory limit: 64 MB.

## Input

One line contains N and M.

## Output

The number of seconds.

## Checking

Repository tests compare the output tokens exactly; whitespace between tokens is insignificant.

## Examples

### Example 1

Input:

```
7 3
```

Output:

```
28
```

## Solution

There are N elements and M + 1 values, so the answer is N · (M + 1).
`O(1)`.

Pitfalls:

- the values run from 0 to M, so there are M + 1 of them, not M;
- the answer reaches 40 000 · 40 001 = 1 600 040 000, close to the
  32-bit signed limit; C++, Go, Java and Rust use 64 bits (test 05);
- N = 0 gives 0 whatever M is (tests 02, 03).

## Optimized solutions

`1264_math_optimized.java`. Keep the direct product N*(M+1), including either zero boundary. N, M<=40000 bound the result by 1600040000, so int arithmetic is exact. Fixed 256-byte input and 128-byte output buffers plus reusable digits reduce input/formatting overhead. O(1) arithmetic and auxiliary space; no array simulation or changed counting algorithm, and the simple source is preserved.

**Historical measurements.** Exact-source Java 1.8 Accepted #11327465 remains 0.093 s / 340 KB. The saved 2026-11-20 cohort recorded time 42/1224, memory 11/1224. Below 1024 KB only time is required; the shared top-ten/top-15% rule admits it without any separate first-place asterisk. Earlier #11303732 was a distinct historical pair 0.14 s / 296 KB. All teaching files and paired measurements remain unchanged.

- `1264_math_optimized.java`: 0.093 s / 340 KB; retained teaching base `1264_math.java`: 0.109 s / 1552 KB.

**Historical measurements.** `1264_math_optimized.py` is reused byte for byte. Selected exact-source CPython 3.12 #11327022 is 0.046 s / 596 KB; saved 2026-11-20 time 1/597, memory 524/597. It qualifies by time only below 1024 KB. Against teaching CPython #11284180,0.093 s / 320 KB, observed time decreases 50.5% while memory increases 86.25%. The identical file’s older PyPy 3.10 #11324828 is the separate pair 0.109 s / 208 KB, not the selected table row. Do not attach PyPy memory to the CPython time or require a separate language first place.

`1264_math_optimized.go`. Keep the direct count N*(M+1), including zero elements and the value zero among the M+1 possibilities. No array simulation is introduced. With N, M<=40000 the product is at most 1600040000; Go retains int64 arithmetic and Python uses exact integers. Byte-number input and direct output reduce runtime overhead, while time and auxiliary state remain O(1). Portable os.Stdin.Read/os.Stdout.Write and direct integer conversion use fixed 4096-byte input and output buffers. Partial writes are handled before reusing the output buffer. The original simple Accepted source is preserved.

Compared with `1264_math.go`: time 0.031 s → 0.031 s; memory 1060 KB → 804 KB.

`1264_math_optimized.py` computes the same direct product N*(M+1), with no simulated array. It calls open(0,"rb", buffering=0).read().split(), converts the two byte tokens with int, and uses ordinary print at module scope. It flushes stdout and calls os._exit(0). There is no custom decimal-output buffer or special arithmetic algorithm. Arithmetic is O(1) for bounded inputs; reading/tokenizing uses O(I) peak input storage and linear byte work, not constant total storage for arbitrary whitespace. Exit only changes shutdown; these measurements do not isolate its causal effect or guarantee a portable gain. Simple Python remains available.

Historical teaching CPython / optimized PyPy comparison (different interpreters): Compared with `1264_math.py`: time 0.093 s → 0.109 s; memory 320 KB → 208 KB.

## Language notes

**Historical measurements.** previous source-bound saved audit: base C++ qualifies by ordinary time and base Rust by the sparse exact-compiler time reference. Base Go 1060 KB, Java 1552 KB and Python 320 KB miss required comparisons but remain meaningful teaching sources. All three fast files qualify by ordinary time; their memory 820/340/596 KB is below 1024 KB. The shared [rating criteria](../../RATING_CRITERIA.md) apply to every family: top ten or top 15% ordinarily, prescribed sparse first/second/third reference with 15% or a judge tick, and time only below 1024 KB. No separate first-place target or 30%-gain admission rule applies. Historical 18 November ranks for older snapshots: Go 1/16 time and 1/16 memory; PyPy 539/597 time and 1/597 memory. Those old ranks are not substituted for previous exact-source evidence.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|------------|
| [1264_math.cpp](1264_math.cpp) | G++ 13.2 x64 | math | O(1) | AC | 0.015 s | 128 KB | 11284168 |
| [1264_math.go](1264_math.go) | Go 1.14 x64 | math | O(1) | AC | 0.031 s | 1060 KB | 11284172 |
| [1264_math.java](1264_math.java) | Java 1.8 | math | O(1) | AC | 0.109 s | 1552 KB | 11284181 |
| [1264_math.py](1264_math.py) | Python 3.12 x64 | math | O(1) | AC | 0.093 s | 320 KB | 11284180 |
| [1264_math.rs](1264_math.rs) | Rust 1.75 x64 | math | O(1) | AC | 0.015 s | 232 KB | 11284182 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|------------|
| [1264_math_optimized.java](1264_math_optimized.java) | Java 1.8 | math | O(1) | AC | 0.078 s | 360 KB | 11334941 |
| [1264_math_optimized.go](1264_math_optimized.go) | Go 1.14 x64 | math | O(1) | AC | 0.031 s | 804 KB | 11334923 |
| [1264_math_optimized.py](1264_math_optimized.py) | Python 3.12 x64 | math | O(1) | AC | 0.046 s | 596 KB | 11327022 |
