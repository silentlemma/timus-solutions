# 1576. Bills for separately rounded phone calls

[Timus 1576](https://acm.timus.ru/problem.aspx?space=1&num=1576) · difficulty 147 · implementation

Original problem: folklore, from the USU Junior Contest (the Fourteenth Open Team Programming Contest for Schoolchildren of the Sverdlovsk Region), October 2007.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

Three tariffs: basic, a fee N1 plus C1 per minute; combined, a fee N2
that includes T minutes, plus C2 for each minute over T; unlimited, a
fee N3. Calls of at most 6 seconds are free, and longer calls are
rounded up to whole minutes. Given up to 1000 calls as mm:ss, print the
monthly bill under each tariff.

Time limit: 1 second. Memory limit: 64 MB.

## Input

Line 1 contains N1 and C1; line 2 contains N2, T and C2; line 3 contains N3. These six integers are from 1 to 1000. Line 4 contains K (1 ≤ K ≤ 1000). Each of the next K lines contains one duration `mm:ss`, with 0 ≤ mm, ss ≤ 59.

## Output

Three lines in the format of the examples.

## Checking

Repository tests compare the complete output text, ignoring only trailing whitespace. Preserve meaningful spaces, line breaks, case and punctuation.

## Examples

### Example 1

Input:

```
120 3
200 5 4
600
5
00:06
00:07
01:00
01:01
02:59
```

Output:

```
Basic:     141
Combined:  208
Unlimited: 600
```

### Example 2

Input:

```
25 2
80 6 3
250
2
02:00
00:06
```

Output:

```
Basic:     29
Combined:  80
Unlimited: 250
```

## Solution

Add up the paid minutes: a call of s seconds adds nothing when s ≤ 6
and ⌈s / 60⌉ otherwise. With M minutes the bills are N1 + C1·M,
N2 + C2·max(0, M − T) and N3. They stay below 7·10⁷. `O(K)`.

Pitfalls:

- a call of exactly 6 seconds is free, one of 7 seconds costs a whole
  minute, and a call of exactly one minute costs one (test 03);
- the combined tariff charges nothing extra while the minutes stay
  within T, so the overage is never negative;
- the labels are padded to the same width: `Basic:` with five spaces,
  `Combined:` with two, `Unlimited:` with one.

The bill formula and running minute total use O(1) numeric state. Simple C++/Go/Java consume one bounded mm:ss call at a time, with ordinary stream/parser buffers; no list of K calls is retained. Simple Python retains the full input and split tokens, O(I+K) storage; simple Rust retains its input String, O(I), and scans it with iterators. Distinct Java/Rust variants use fixed input/output buffers. Input work is O(I), and call arithmetic is O(K); temporary per-call text is bounded by the duration format. Formatting emits only three bounded-width bill lines.

## Optimized solutions

Java optimized implementation. Java reads each mm:ss call as two integers without splitting a string. Calls of at most six seconds are free; otherwise paid minutes are mm+(ss>0). Only their sum is retained. The same three tariff formulas use int arithmetic: at most 1000 calls of 60 paid minutes and tariff values up to 1000 bound the largest bill by 60001000. Reusable 1024-byte input/output buffers emit the exact labels, spaces and decimal values without StringBuilder concatenation. Time O(K), auxiliary space O(1). All 3600 minute/second pairs were checked against second-based rounding.

The selected table measurements give Java lower time and memory than the readable base, while all three billing formulas remain the same.

Rust optimized implementation. Keep free calls of at most six seconds and rounding every charged call up to a whole minute. Stream k mm:ss durations directly: the integer reader consumes the colon between the two fields, avoiding token searches and string splits. Accumulate only total charged minutes and preserve all three tariff formulas, labels and alignment spaces. O(k) time, O(1) auxiliary storage; no sorting or change to billing rules.

Compared with Rust basic implementation: time 0.015 s → 0.015 s; memory 232 KB → 52 KB.

### Measured gains

The selected pairs in the tables describe observed complete-program costs. The implementation details above explain the actual storage and algorithm differences; useful basic versions remain.

## Language notes

Qualification follows the shared [rating criteria](../../RATING_CRITERIA.md), using paired measurements from each source and runtime. A candidate strictly below 1024 KB is compared on time only. Basic versions remain for correctness and readability; an already qualifying basic covers its family without a duplicate. Different runtimes and single timer ticks do not establish causal algorithmic speedups.

Current coverage uses qualifying unchanged simple C++/Go/Python/Rust and the distinct optimized Java. The simple Java remains for teaching. Rust has eligible same-family numerical evidence in the current audit, so the older no-rival/improvement narrative is superseded. All versions apply the same per-call free threshold and rounding, then the same three billing formulas; parsing and retained input account for their space differences.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1576_implementation.cpp](1576_implementation.cpp) | G++ 13.2 x64 | implementation | O(K) | AC | 0.015 s | 132 KB | 11287847 |
| [1576_implementation.go](1576_implementation.go) | Go 1.14 x64 | implementation | O(K) | AC | 0.015 s | 1168 KB | 11287851 |
| [1576_implementation.java](1576_implementation.java) | Java 1.8 | implementation | O(K) | AC | 0.109 s | 2244 KB | 11287858 |
| [1576_implementation.py](1576_implementation.py) | Python 3.12 x64 | implementation | O(K) | AC | 0.078 s | 508 KB | 11287853 |
| [1576_implementation.rs](1576_implementation.rs) | Rust 1.75 x64 | implementation | O(K) | AC | 0.015 s | 232 KB | 11287860 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1576_implementation_optimized.java](1576_implementation_optimized.java) | Java 1.8 | implementation | O(K) time; O(1) auxiliary space | AC | 0.093 s | 376 KB | 11341099 |
| [1576_implementation_optimized.rs](1576_implementation_optimized.rs) | Rust 1.75 x64 | implementation | O(k) time; O(1) space | AC | 0.015 s | 52 KB | 11325528 |
