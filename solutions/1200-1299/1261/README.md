# 1261. Payment and tip with powers of three

[Timus 1261](https://acm.timus.ru/problem.aspx?space=1&num=1261) · difficulty 329 · number_theory

Original problem by Alexander Ipatov, from the Open Team Programming Contest for Schoolchildren of the Sverdlovsk Region, October 11, 2003.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

Bills come in 1, 3, 9, 27, … trits, and the guest has exactly one bill
of each value. The bill is N trits (1 ≤ N ≤ 10⁷). The guest pays some
amount and the waiter keeps the change as a tip. The waiter is offended
unless the tip is positive and could itself be paid with distinct bills.
Find a payment and a tip; the payment may not exceed 4 294 967 291. Any
valid pair is accepted; if there is none, print 0.

Time limit: 1 second. Memory limit: 64 MB.

## Input

The only line contains one integer N (1 ≤ N ≤ 10⁷).

## Output

Print the payment and the tip on one line, separated by a space. The statement allows 0 if no solution exists, but the construction below always gives a valid pair.

## Checking

The checker reads two decimal integers and accepts any pair whose difference is N, with a positive tip and a payment within the limit. It converts each amount to base three to check that only digits 0 and 1 occur.

## Examples

### Example 1

Input:

```
20
```

Output:

```
30 10
```

## Solution

Both the payment P and the tip T are sums of distinct powers of 3, and
P − T = N. Write N in balanced ternary, with digits −1, 0 and 1: the
digits 1 make up P and the digits −1 make up T. Going from the low
digit, a remainder 1 gives a digit 1, a remainder 2 gives a digit −1
with a carry into the next place.

If N has no digit 2 in base 3, this leaves T = 0. Then take the lowest
power of 3 missing from P and add it to both sums: P keeps distinct
bills and T is that single bill. So the answer always exists and 0 is
never printed. P stays below 3¹⁶ ≈ 4.3 · 10⁷, far under the limit.
`O(log N)`.

Pitfalls:

- the tip must be positive: N = 1 cannot be paid as 1 with tip 0, and
  4 3 is one answer (test 02);
- the payment may need a bill larger than N: N = 10⁷ is paid with
  14 960 143 and a tip of 4 960 143 (test 03);
- the payment and the tip may share a bill: the tip is only a sum that
  could be paid, not bills taken from the guest.

Every N from 1 to 3000 and the two largest were run through the
checker.

The O(log N) bound counts arithmetic operations on bounded machine words, including the fallback scan for a missing bill. Only a constant number of counters is kept: O(1) words, with no stored ternary-digit array. For N≤10⁷ there are at most 16 balanced-ternary positions; payment, tip and the loop powers fit 64 bits. In an unbounded-integer model those counters each need O(log N) bits; division, multiplication and decimal conversion cannot be counted as constant-time bit operations. Input storage is separate: both Rust files retain the complete input String, O(I) for I bytes; Python retains its input line during parsing. Native stream readers use bounded storage; fast Go uses a 64-byte input buffer, a 32-byte output buffer and a 20-digit scratch array, Java FastInput 1024 bytes. Reading consumed input adds linear byte work.

## Optimized solutions

Go converts successive remainders into balanced ternary. It tracks the remaining amount, current power, payment, tip and the smallest unused denomination. Remainder 1 adds a bill to the payment. Remainder 2 encodes −1, so the bill goes into the tip and 1 is carried to the next position. If the tip is still zero, add the smallest unused bill to both sums. Fixed byte buffers handle input and decimal output without a general-purpose scanner or number formatter. Go accesses the standard input and output handles directly.

Java reads through a fixed byte buffer. Rust parses decimal digits directly. Both keep the mathematical method of the basic versions.

Compared with the basic versions in the tables, the recorded runs show these differences. A single timing tick does not establish a repeatable speedup.

- **Go** — same time, less memory.
- **Java** — less time, less memory.
- **Rust** — less time, less memory.

## Language notes

These notes describe the simple implementations.

- All languages build the balanced ternary digits in one loop.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1261_number_theory.cpp](1261_number_theory.cpp) | G++ 13.2 x64 | number_theory | O(log N) | AC | 0.015 s | 128 KB | 11284132 |
| [1261_number_theory.go](1261_number_theory.go) | Go 1.14 x64 | number_theory | O(log N) | AC | 0.031 s | 1068 KB | 11284133 |
| [1261_number_theory.java](1261_number_theory.java) | Java 1.8 | number_theory | O(log N) | AC | 0.125 s | 1612 KB | 11284139 |
| [1261_number_theory.py](1261_number_theory.py) | Python 3.12 x64 | number_theory | O(log N) | AC | 0.078 s | 432 KB | 11284137 |
| [1261_number_theory.rs](1261_number_theory.rs) | Rust 1.75 x64 | number_theory | O(log N) | AC | 0.046 s | 232 KB | 11284140 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1261_number_theory_optimized.go](1261_number_theory_optimized.go) | Go 1.14 x64 | number_theory | O(log N) | AC | 0.031 s | 308 KB | 11311230 |
| [1261_number_theory_optimized.java](1261_number_theory_optimized.java) | Java 1.8 | number_theory | O(log N) | AC | 0.109 s | 472 KB | 11324798 |
| [1261_number_theory_optimized.rs](1261_number_theory_optimized.rs) | Rust 1.75 x64 | number_theory | O(log N) | AC | 0.015 s | 228 KB | 11328531 |
