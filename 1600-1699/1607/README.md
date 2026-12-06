# 1607. Negotiating a Common Price

[Timus 1607](https://acm.timus.ru/problem.aspx?space=1&num=1607) · difficulty 46 · implementation

Original problem by Denis Musin, from the Ninth Ural State University Open Personal Contest, March 1, 2008.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

A buyer and a seller negotiate a price. the buyer starts at a and raises the offer
by b each time; the seller starts at c and lowers the price by d each
time; they speak in turns, the buyer first. Neither names a price past the
other's: the seller accepts the buyer's offer instead of asking less than
it, and the buyer accepts the seller's price instead of offering more than
it. How much does the buyer pay? All numbers are from 1 to 10000.

Time limit: 0.5 seconds. Memory limit: 64 MB.

## Input

One line contains four integers a, b, c, d, each in 1..10000: the buyer’s initial offer, the positive increase per reply, the seller’s initial demand and the positive decrease per reply, respectively.

## Output

The agreed price.

## Checking

Repository tests compare the complete output text, ignoring only trailing whitespace. Preserve meaningful spaces, line breaks, case and punctuation.

## Examples

### Example 1

Input:

```
20 7 50 6
```

Output:

```
38
```

## Solution

Play the haggle out. If a is already at least c, the seller takes it.
Otherwise the buyer raises by b; if that reaches the seller's price, the buyer
agrees to it. Then the seller lowers by d; if that reaches the buyer's
offer, the seller agrees to the offer. The gap shrinks by at least 2 per
round, so at most about 5000 rounds are played: `O(max(1, c - a))`. The results
were compared with an independent implementation on 800 random
inputs.

Pitfalls:

- the side that would cross the other's price gives in at the other's
  price, so the answer is always a price that was actually named
  (tests 04 and 05);
- the buyer can start above the seller's price; then no haggling happens and
  the buyer pays a (test 02).

## Optimized solutions

optimized Java implementation and optimized Python implementation use the same exact formula. Return a if a≥c. Otherwise let q=⌊(c−a−1)/(b+d)⌋. After q complete rounds the prices are still apart: q(b+d)<c−a, while the next round reaches or crosses agreement. The buyer next offers a+(q+1)b; if it reaches c−qd, that seller price is accepted, otherwise the seller accepts the buyer offer on the following cut. Thus the answer is min(a+(q+1)b,c−qd). The subtraction of one handles exact equality correctly. All intermediate proposed prices remain below 20000 under the input bounds, so ordinary signed integers suffice. This is O(1) bounded integer arithmetic and auxiliary storage; the separate simulation versions remain unchanged.

The formula Java version uses byte-wise System.in input and raw buffered decimal output. The separate optimized simulation specializes numeric parsing while preserving the round-by-round algorithm. The readable Scanner-based simulation remains available alongside both alternatives.

Python with the formula explicitly flushes stdout before os._exit(0). The same source can run under different interpreters without duplicating files. Skipping interpreter finalization does not change the mathematical complexity, and individual judge runs do not establish a portable speedup.

The Java and Python math versions supply qualifying coverage under the shared criteria. The separate Java simulation with a manual parser remains Accepted but misses the time threshold, so it retains its asterisk.

## Language notes

Use the shared [rating criteria](../../RATING_CRITERIA.md) for all five language families: top 10 or top 15% in applicable metrics; memory strictly below 1024 KB means time only. The small-cohort reference and one-tick allowance also apply. C++, Go and Rust already obtain qualifying coverage from their teaching files; Java and Python use their math versions. Separate teaching versions need correctness and remain readable; a missed speed target does not remove them. There is no separate first-place target or 30% improvement admission rule.

Simulation needs O(max(1,c−a)) time as a loose bound, or O(1+max(0,c−a)/(b+d)) rounds more precisely, and O(1) numeric state. The formula skips all full rounds in constant work. Python and teaching Rust retain raw input of length I, adding O(I) space; parsing takes O(I) time. Java math uses a fixed 1024-byte output buffer. Source contents, meaningful comments and paired Accepted metadata are unchanged.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|------------|
| [1607_implementation.cpp](1607_implementation.cpp) | G++ 13.2 x64 | implementation | O(max(1, c - a)) | AC | 0.015 s | 132 KB | 11288177 |
| [1607_implementation.go](1607_implementation.go) | Go 1.14 x64 | implementation | O(max(1, c - a)) | AC | 0.015 s | 1112 KB | 11288180 |
| [1607_implementation.java](1607_implementation.java) | Java 1.8 | implementation | O(max(1, c - a)) | AC | 0.140 s | 1600 KB | 11288188 |
| [1607_implementation.py](1607_implementation.py) | Python 3.12 x64 | implementation | O(max(1, c - a)) | AC | 0.093 s | 416 KB | 11288185 |
| [1607_implementation.rs](1607_implementation.rs) | Rust 1.75 x64 | implementation | O(max(1, c - a)) | AC | 0.031 s | 224 KB | 11288189 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|------------|
| [1607_implementation_optimized.java](1607_implementation_optimized.java) \* | Java 1.8 | implementation | O(max(1, c - a)) | AC | 0.125 s | 316 KB | 11303763 |
| [1607_math.java](1607_math.java) | Java 1.8 | math | O(1) | AC | 0.109 s | 368 KB | 11335517 |
| [1607_math.py](1607_math.py) | Python 3.12 x64 | math | O(1) | AC | 0.078 s | 692 KB | 11327029 |

\* Accepted; the rating target is not yet met. This version may be optimized further.
