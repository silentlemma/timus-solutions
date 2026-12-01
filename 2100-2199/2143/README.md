# 2143. Seating a group with no two members side by side

[Timus 2143](https://acm.timus.ru/problem.aspx?space=1&num=2143) · difficulty 665 · dp, bitmask

Original problem by Alexey Kungurtsev, from the Ural Team Programming Contest 2019.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

A plane has n rows of seats A B C | D E F with an aisle in the middle,
and some seats are taken. Two seats are adjacent when they are on the
same side of the aisle and both their rows and their letters differ by
at most one. Seat a group of k people on free seats so that no two of
them are adjacent, or report that it is impossible. Any valid seating is
accepted. The limits are 0.5 seconds and 256 MB.

## Input

First line:integers n,k with 1≤n≤100 and 1≤k≤6 n. Each of the next n lines has EXACTLY nine characters:three seats A,B,C, the literal aisle |_|, then three seats D,E,F. A dot is free, an asterisk occupied. At least k seats are free, but that does not guarantee a non-adjacent seating.

## Output

If impossible, print PORAZHENIE on its own line. Otherwise print POBEDA on the first line, then EXACTLY k following lines, one seat identifier per line in any order. A seat is the 1-based row 1..n immediately followed by an uppercase letter A..F, for example 1A. Any valid choice is allowed.

## Checking

Local checker.py tokenizes output, compares the verdict to the stored/reference verdict, and checks exactly k free, distinct, pairwise non-adjacent identifiers on success; no extra token follows failure. It accepts alternative seat choices and orders. Its whitespace-token protocol is more permissive than the original one-seat-per-line layout above. The checker itself does not prove impossibility:stored/reference verdicts must be independently validated. No floating tolerance.

## Examples

### Example 1

Input:

```
3 2
.**|_|***
**.|_|*.*
***|_|***
```

Output:

```
POBEDA
1A
2C
```

### Example 2

Input:

```
1 3
...|_|***
```

Output:

```
PORAZHENIE
```

## Solution

The two sides of the aisle never touch, so each side is a separate n × 3
grid where adjacency is the king's move. Any subset of a valid seating
is valid, so it is enough to find the largest valid seating on each
side and check that together they have at least k seats.

On one side the seats of a row form a 3-bit mask. A mask is allowed in
a row when it uses only free seats and has no two neighbouring bits, and
two masks fit in consecutive rows when no bit of one is in the same or a
neighbouring column of a bit of the other: (m | m << 1 | m >> 1) & m′ = 0.
A DP over rows and the mask of the last row keeps the largest number of
people and the previous mask, so the best seating is rebuilt from the
last row. There are 8 masks, so the work is O(64 n).

In the second example the three free seats 1A, 1B and 1C hold at most
two people, 1A and 1C, so three cannot be seated.

With I input bytes and k≤6 n, complete time is O(I+n) under n≤100 (row labels have at most three digits). The simple DP examines at most 8×8 pairs per row on each side; optimized scores use five states, at most 5×5 pairs. Basic score AND predecessor tables occupy O(8 n) words; reconstruction, row storage and the basic list of selected seat strings add O(n+k). Rolling scores alone are O(1), but byte predecessors still need 5 n bytes per side:the optimized algorithms are NOT constant-space whole programs.

C++/Go optimized allocate arrays for the fixed MAX_ROWS=100 bound, including 5×100 predecessor bytes reused for each side; if that bound scales, storage is O(MAX_ROWS), not O(1) independent of the bound. Java/Rust/Python optimized allocate predecessors proportional to actual n. Full-input Python and both Rust versions also require O(I) input storage; with fixed-width row descriptions, total auxiliary space is O(I+n+k) there and O(n+k) in the dynamic streaming versions. Fixed buffers and output storage are counted separately below. All ten source files/comments/five simple versions remain unchanged.

## Optimized solutions

The optimized versions keep scores for just one row at a time. Only five masks are legal on each side of a row, and a byte per mask and row stores the predecessor for reconstruction.

C++ submission 11317658 took 0.015 s and used 120 KB. The simple version took 0.015 s and used 396 KB.

Python submission 11317670 took 0.078 s and used 716 KB. The simple version took 0.078 s and used 808 KB.

**Timus submissions for the simple versions**

G++ 13.2 x64 №11321394 · Java 1.8 №11321629 · Python 3.12 x64 №11321450 · Rust 1.75 x64 №11321543 · Go 1.14 x64 №11322325.

Java submission 11322363 took 0.125 s and used 520 KB. The simple version took 0.125 s and used 1752 KB.

Go submission 11322373 took 0.031 s and used 316 KB. The simple version took 0.031 s and used 1168 KB.

Rust 1.75 x64, submission 11317691. Time 0.046 → 0.015 s, memory 252 → 232 KB.

Java basic uses Scanner, full 8-state integer score/predecessor tables and a list of seat strings. Its optimized source uses BufferedReader/StringTokenizer, two 5-element score arrays,5 n predecessor BYTES, two byte arrays for the row masks, and a StringBuilder for the first k seats. Python basic keeps full 8-state lists; optimized Python precomputes the fixed compatible-state lists once, uses bytearray predecessors and bytearray chosen masks, and reads via open(0).read().split(). It still retains the complete input, not a streaming reader.

Go optimized uses syscall.Read/Write with a 1024-byte refill input buffer, retries EINTR and partial writes as inspected, and reserves 3007 output bytes for at most 600 labels of at most 5 bytes plus POBEDA newline. C++ optimized parses 9-character rows with scanf, uses fixed row arrays and prints only the needed labels directly. Rust optimized retains the input String, uses two byte-mask vectors,5-state rolling scores and byte predecessors, then prints seats directly. Basic Rust retains 8-state score/predecessor rows and formatted seat strings. Different tie-breaking or traversal order is valid; taking any k seats from a maximum seating remains independent.

## Language notes

Use the shared [rating criteria](../../RATING_CRITERIA.md):ordinary top 10 OR top 15% for all families, ties sharing ranks and rounded-up percentages. EXACT-compiler 1–10 foreign rivals REPLACE ranks with reference 1/2/3,15% slack and at least one displayed tick. OUR memory<1024 KB waives memory; otherwise BOTH metrics apply. Exclude our author and foreign times below 0.015 s BEFORE selecting a cohort; floor only our faster times. No separate first-place,30%-gain,ID/date or empty-cohort admission rule.

Current C++ basic 396 KB and optimized 120 KB both pass time 1/46. Go has ONE exact 1.14 rival#10539115 at 0.046 s/1124 KB, limits 0.062 s/1292.60 KB:basic 0.031 s/1168 KB passes BOTH, optimized 316 KB uses time only. Java has FIVE exact 1.8 rivals, THIRD#9877936 at 0.140 s/2016 KB:limits 0.1610 s/2318.40 KB admit basic 0.125 s/1752 KB in BOTH; optimized 520 KB uses time only. Python has SEVEN exactCPython 3.12 rivals, THIRD#11167062 at 0.093 s/1152 KB gives 0.109 s; both our 0.078 s rows use time only at 808/716 KB. These four families already have qualifying simple sources, so distinct optimized versions do not require duplicate basics.

Rust has ZERO foreign submissions even across older compilers. Its numerical ranking remains UNKNOWN, not a proven failure or invented first place. The selected optimized source has exact Accepted#11317691,0.015 s/232 KB and a source-bound qualitative algorithm approval against Accepted C++ optimized#11317658. The current complete contract is individually revalidated in the private ledger. Its existing star is retained as an unresolved NUMERICAL comparison, not as evidence of a missed known threshold. Basic Rust 0.046 s/252 KB remains a simple implementation. All paired measurements above and table IDs remain unchanged; timing observations alone do not prove causal speedup.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|---|
| [2143_dp_bitmask.cpp](2143_dp_bitmask.cpp) | G++ 13.2 x64 | dp, bitmask | O(I+n) | AC | 0.015 s | 396 KB | 11321394 |
| [2143_dp_bitmask.go](2143_dp_bitmask.go) | Go 1.14 x64 | dp, bitmask | O(I+n) | AC | 0.031 s | 1168 KB | 11322325 |
| [2143_dp_bitmask.java](2143_dp_bitmask.java) | Java 1.8 | dp, bitmask | O(I+n) | AC | 0.125 s | 1752 KB | 11321629 |
| [2143_dp_bitmask.py](2143_dp_bitmask.py) | Python 3.12 x64 | dp, bitmask | O(I+n) | AC | 0.078 s | 808 KB | 11321450 |
| [2143_dp_bitmask.rs](2143_dp_bitmask.rs) | Rust 1.75 x64 | dp, bitmask | O(I+n) | AC | 0.046 s | 252 KB | 11321543 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|---|
| [2143_dp_bitmask_optimized.cpp](2143_dp_bitmask_optimized.cpp) | G++ 13.2 x64 | dp, bitmask | O(I+n) | AC | 0.015 s | 120 KB | 11317658 |
| [2143_dp_bitmask_optimized.py](2143_dp_bitmask_optimized.py) | Python 3.12 x64 | dp, bitmask | O(I+n) | AC | 0.078 s | 716 KB | 11317670 |
| [2143_dp_bitmask_optimized.java](2143_dp_bitmask_optimized.java) | Java 1.8 | dp, bitmask | O(I+n) | AC | 0.125 s | 520 KB | 11322363 |
| [2143_dp_bitmask_optimized.go](2143_dp_bitmask_optimized.go) | Go 1.14 x64 | dp, bitmask | O(I+n) | AC | 0.031 s | 316 KB | 11322373 |
| [2143_dp_bitmask_optimized.rs](2143_dp_bitmask_optimized.rs) \* | Rust 1.75 x64 | dp, bitmask | O(I+n) | AC | 0.015 s | 232 KB | 11317691 |

\* Rust has no foreign comparison sample:its numerical target is unknown. The optimized source has source-bound qualitative approval; the existing marker is retained without asserting a numerical failure.
