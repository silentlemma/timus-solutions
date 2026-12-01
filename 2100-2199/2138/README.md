# 2138. Swapping the byte order of a 32-bit number

[Timus 2138](https://acm.timus.ru/problem.aspx?space=1&num=2138) · difficulty 111 · math

Original problem by Aidar Islamov, from the Ural Team Programming Contest 2019.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

A number up to 2³² − 1 is sent as four base-256 digits. "Good" computers
read the digits from the most significant one, "bad" computers from the
least significant one. A computer of one type received a number from a
computer of the other type and read it as v. Print the number that was
actually sent. The limits are 0.5 seconds and 256 MB.

## Input

The first line is exactly GOOD or BAD, the SENDER'S type. The second line contains the received integer v, 0≤v≤4294967295. Sender and receiver are of opposite types. The four base-256 digits include leading zero bytes; decimal text is the input, not four separately entered bytes.

## Output

The number that was sent.

## Checking

Local judging is exact: run_tests.same compares the COMPLETE actual and expected strings after rstrip(). Only whole-output trailing whitespace is ignored. Leading/internal whitespace, extra numbers, a plus sign, leading decimal zeroes and decimal-point notation remain significant. Print one nonnegative decimal integer in 0..4294967295; no floating tolerance.

## Examples

### Example 1

Input:

```
GOOD
16909060
```

Output:

```
67305985
```

### Example 2

Input:

```
BAD
2147483649
```

Output:

```
16777344
```

## Solution

Whichever side is the sender, the receiver reads the same four digits in
the opposite order. So the answer is v with its four base-256 digits
reversed, and the sender type does not matter. Take the digits of v from
the lowest one with % 256 and / 256 and build the result from the top,
or use a byte swap.

Always reverse FOUR bytes. In own example 1,16909060 has bytes[1,2,3,4], giving[4,3,2,1] and 67305985. Example 2 starts with[128,0,0,1], giving[1,0,0,128] and 16777344; values above signed 32-bit range are valid. Reversal is its own inverse, which proves that the same operation fixes either sender type.

The arithmetic performs four steps with O(1) bounded words. With I input bytes the complete time bound is O(I+1), as shown in the tables; canonical two-line input is at most 16 bytes and therefore O(1). Input storage is separate:Rust versions and Python bitmask allocate O(I) bytes, while simple Python temporarily allocates its input lines, O(W) peak bytes for longest line W. All these are O(1) on the stated bounded fields. Native C++/Go/Java parsers use bounded input storage on the canonical format.

## Optimized solutions

All eight retained files have verified Accepted evidence and remain byte-for-byte unchanged. The optimized [Java reader](2138_math_optimized.java) reads System.in until EOF and collects digits into long. GOOD/BAD contain no digits and the legal input contains only ONE numeric field, so this is valid for the stated format; it is not a general multi-integer parser. Four base-256 steps then produce the answer.

Paired Java observations are unchanged:basic#11304060 at 0.109 s/1580 KB and optimized#11304333 at 0.109 s/344 KB, a 0.00% time reduction and 78.23% memory reduction. These observations are not admission by a 30% improvement or top 30% rule. Python bitmask#11324232 extracts four low bytes with masks/shifts:0.078 s/348 KB versus basic#11294919 at 0.078 s/424 KB. Rust#11328633 directly parses the one u32 token then calls swap_bytes:0.015 s/224 KB versus basic#11294921 at 0.031 s/236 KB. In this program the generic parser is instantiated as u32 on nonnegative input; its signed-input branch is not needed. Simple and distinct optimized versions are preserved.

## Language notes

The shared [rating criteria](../../RATING_CRITERIA.md) use ordinary top 10 OR top 15%, ties sharing ranks and rounded-up percentages. EXACT-compiler 1–10 foreign rivals REPLACE ranks with reference 1/2/3,15% slack and at least one timer tick. OUR memory<1024 KB waives memory; otherwise BOTH metrics apply. Exclude our author and foreign times below 0.015 s BEFORE cohort selection; floor only our faster times. There is no separate first-place,top 30%,30%-improvement or ID/date admission rule.

In the current saved comparison,C++basic 132 KB uses time only,1/180. Python basic 424 KB and bitmask 348 KB both use time only,3/87,so the basic source already covers its fast set. Rust has ONE exact 1.75 rival#11187908 at 0.015 s/464 KB:the one-tick allowance gives 0.031 s, time only for both our rows. Basic 0.031 s and optimized 0.015 s both pass. Go has SEVEN exact 1.14 rivals:THIRD#9230214 at 0.031 s/968 KB gives 0.046 s/1113.20 KB. OUR 1068 KB is above 1024, so BOTH must pass even though the reference is below 1024; our 0.031 s/1068 KB passes. No duplicate optimized file is needed for these basics.

Java basic 1580 KB has time 7/91 but memory 29/91 and fails the two-metric target; it remains a simple teaching version. Optimized 344 KB waives memory and passes time 7/91, supplying Java coverage. All selected families therefore have numerical coverage without a qualitative exception. The older 2026-10-31 snapshot was historical; it is not a separate rule. No rating markers change.

C++ unsigned and Rust u32 hold all four bytes; Go uses uint64 and Java long, avoiding signed 32-bit output. Intermediate result after k steps is below 256^k, so no C++unsigned overflow occurs through k=4. Python integers are exact; its basic source uses fixed-width to_bytes(4) plus from_bytes and its other source uses four mask/shift steps. Leading zero bytes must not be dropped. All source comments, simple versions, Accepted IDs and paired time/memory are preserved.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [2138_math.cpp](2138_math.cpp) | G++ 13.2 x64 | math | O(I+1) | AC | 0.015 s | 132 KB | 11304054 |
| [2138_math.go](2138_math.go) | Go 1.14 x64 | math | O(I+1) | AC | 0.031 s | 1068 KB | 11294918 |
| [2138_math.java](2138_math.java) | Java 1.8 | math | O(I+1) | AC | 0.109 s | 1580 KB | 11304060 |
| [2138_math.py](2138_math.py) | Python 3.12 x64 | math | O(I+1) | AC | 0.078 s | 424 KB | 11294919 |
| [2138_math.rs](2138_math.rs) | Rust 1.75 x64 | math | O(I+1) | AC | 0.031 s | 236 KB | 11294921 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [2138_math_optimized.java](2138_math_optimized.java) | Java 1.8 | math | O(I+1) | AC | 0.109 s | 344 KB | 11304333 |
| [2138_bitmask.py](2138_bitmask.py) | Python 3.12 x64 | bitmask | O(I+1) | AC | 0.078 s | 348 KB | 11324232 |
| [2138_math_optimized.rs](2138_math_optimized.rs) | Rust 1.75 x64 | math | O(I+1) | AC | 0.015 s | 224 KB | 11328633 |
