# 1648. Yachts

[Timus 1648](https://acm.timus.ru/problem.aspx?space=1&num=1648) · difficulty 387 · greedy

Original problem by Alexey Samsonov, from the USU Junior Contest, October 2008.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

A shipyard builds at most d yachts a month. In month i, aᵢ new
billionaires come at the end of the month, each wanting a yacht at once;
anyone who finds none leaves for good. Yachts can be built in advance,
but keeping one for a month costs one gold bar. Find the largest number
of yachts that can be sold in n months, and the least storage cost for
selling that many.

Time limit: 1 second. Memory limit: 64 MB.

## Input

The first line contains integers n and d, 1≤n≤20000 and 1≤d≤100000. The second contains exactly n integers a_i, 0≤a_i≤100000, in month order. Initially no yachts are stored; production in a month is available for that month's end-of-month buyers. Unsatisfied buyers cannot be served later.

## Output

Print two space-separated decimal integers: maximum total sales, then minimum storage cost among schedules attaining that sales total. One yacht crossing one month boundary costs one gold bar; production and sale in the same month incur no storage cost.

## Examples

### Example 1

Input:

```
4 2
3 0 5 1
```

Output:

```
7 2
```

## Solution

Selling: by the end of month i the yard has built at most i · d yachts,
and buyers of month i only buy then. Serving every buyer that stock
allows is optimal, so the running total of sales is
Sᵢ = min(Sᵢ₋₁ + aᵢ, i · d), and Sₙ is the answer. Selling as early as
possible also leaves the least stock behind each month.

Storage: with the sales of each month fixed, build every yacht as late
as possible. Going from the last month backwards, a month builds what it
sells plus what later months could not build themselves, up to d; the
rest moves one month earlier and costs one bar for every month boundary
it waits across. The total of those carried amounts is the least
storage cost. `O(n)`.

Sales are at most 20000 · 100000 = 2,000,000,000 and fit signed 32-bit
integers. Storage needs 64 bits: it can reach about n² · d / 2.

Pitfalls:

- buyers of a month cannot be served later, so the sales of a month are
  capped by its buyers and by what exists by then (test 03);
- buyers bunched at the end force long storage (tests 04, 05), past
  32-bit integers (gen3).

An independent exhaustive schedule oracle checks every production and sales
choice on 2340 small inputs plus 120 random inputs against each actual Python
main. All eight unmodified programs also pass 64 independent process inputs
each, including five maximum-size cases with proved answers, and all 13 current
repository fixtures. These are correctness checks, not new judge timings.

The sales vector also minimizes cost among all maximum-sales plans. If a plan leaves an earlier buyer unserved despite sufficient production capacity up to then, move a later sale to that buyer (or add it if none is displaced), using an available earlier production slot. This never decreases total sales or increases holding time. Repeating gives the forward greedy sales. For these sales, the backward carry is the minimum number of units that must already exist across the next month boundary, since later production is capped by d. Building those units as late as possible attains every boundary lower bound. Unused capacity need not produce unsold yachts. Storage is bounded by d·n·(n−1)/2 < 2·10^13, so signed 64-bit arithmetic and a 32-byte final output buffer suffice; total sales are at most 2·10^9.

## Checking

The repository uses `judging: tokens`: exactly two integer tokens in the stated order, matching the expected decimal spelling. Whitespace layout is ignored; swapped fields, extra/missing tokens, leading zeros and decimal-point notation fail. The local small-instance oracle enumerates every allowed monthly production quantity and sales choice, retains the minimum cost for each (inventory,total sales) state, and finally maximizes sales before minimizing cost. It does not use either greedy recurrence. The former published sample remains test 07; test 08 forces inventory 2,4,6 across three boundaries and cost 12. Generator cases cover maximum n and storage beyond 32 bits.

## Optimized solutions

C++ `1648_greedy_optimized.cpp` stores unused cumulative production capacity `B_i=i*d-S_i`, not physical stock. Its recurrence is `B_i=max(0,B_(i-1)+d-a_i)`. Required inventory after month i is `B_i-min(B_j,j>=i)`; summing these differences in a suffix-minimum scan gives minimum cost. Including j=i makes it nonnegative, and the final month contributes zero. The fixed 20000-element int array has 80000 bytes of element payload. Input uses a 16384-byte block plus sentinel; output uses 128 bytes and 20 digit bytes. Intermediate deficits plus capacity fit signed 32 bits; storage uses 64 bits. Same linear greedy objective, different coordinates. #11327771 is 0.015 s / 168 KB. Saved 20 November 2026 ranks 1/35 in both metrics are historical; there is no separate current C++ target. The earlier #11310644 at 0.031 s / 208 KB is another historical measurement pair.

Go `1648_greedy_optimized.go` retains the per-month sales algorithm in a fixed 20000-element int32 array, 4096-byte input and 32-byte output buffers. Cumulative sales/capacity are at most 2000000000, and total plus one demand is at most 2000100000, safely below the int32 limit. Backward carry and summed cost use int64. #11311107 is 0.031 s / 876 KB versus teaching #11288507 at 0.062 s / 1584 KB.

Both current Python files already read and split the complete byte input. The teaching file materializes all integers plus a buyers slice; `1648_greedy_implementation_optimized.py` instead retains the byte-token iterator and converts one integer at a time, without those integer/buyer lists. It uses explicit comparisons rather than min/max in the loops. The old `words()` streaming helper is still present but is not called by main; it does not bound this program's input storage. Both versions keep a sales list and two greedy passes. The optimized standalone path flushes stdout/stderr before os._exit(0), after the complete answer. It does not change the optimization objective. Exact-source #11329019 is 0.093 s / 2692 KB; teaching #11328284 is 0.109 s / 2968 KB. The old streaming-generator comparison described a prior revision, not the current simple source.

## Language notes

Teaching C++/Go/Java store n sales in 64-bit elements, with stdio/bufio or BufferedReader/StreamTokenizer input. Rust retains the input String, parsed i64 vector and sales vector. Python teaching storage includes the integer input list, buyers reference slice and sales list; optimized Python still retains split byte tokens, so its memory is not constant. Dynamic versions use O(n) numerical storage plus O(I) for any retained raw input of I bytes; the fixed C++/Go alternatives allocate for MAX_MONTHS=20000 even on a one-month input. Work is O(n) numerical operations plus O(I) input parsing, asymptotically optimal to inspect every demand.

Use the shared [rating criteria](../../RATING_CRITERIA.md) for every family: time only strictly below 1024 KB, otherwise both metrics; exact-compiler small-cohort reference and timer-tick rules override ranks where applicable. The current cached audit confirms optimized C++, both Go versions, Java, both Python versions and Rust. The teaching C++ is retained for correctness/clarity despite its slower rank. Python has six exact-version rivals and selects their third result #11243152, 0.093 s / 4260 KB: the time limit is 0.109 s including the one-tick allowance, memory limit 4899 KB. Both current Python pairs pass. Rust has one exact-version rival #10811215 at 0.015 s; its 0.031 s time passes the one-tick allowance, with memory excluded. Thus Rust does not need to match the first-place tick. Historical blanket top-ten/top-15%-both-metrics descriptions are not current admission grounds. Meaningful bases, all eight exact sources and every paired Accepted/compiler/time/memory table entry are preserved; qualifying bases need no duplicate fast file.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1648_greedy.cpp](1648_greedy.cpp) | G++ 13.2 x64 | greedy | O(n) | AC | 0.031 s | 360 KB | 11288506 |
| [1648_greedy.go](1648_greedy.go) | Go 1.14 x64 | greedy | O(n) | AC | 0.062 s | 1584 KB | 11288507 |
| [1648_greedy.java](1648_greedy.java) | Java 1.8 | greedy | O(n) | AC | 0.109 s | 688 KB | 11288509 |
| [1648_greedy.py](1648_greedy.py) | Python 3.12 x64 | greedy | O(n) | AC | 0.109 s | 2968 KB | 11328284 |
| [1648_greedy.rs](1648_greedy.rs) | Rust 1.75 x64 | greedy | O(n) | AC | 0.031 s | 840 KB | 11328286 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1648_greedy_optimized.cpp](1648_greedy_optimized.cpp) | G++ 13.2 x64 | greedy | O(N) time; O(N) storage | AC | 0.015 s | 168 KB | 11327771 |
| [1648_greedy_optimized.go](1648_greedy_optimized.go) | Go 1.14 x64 | greedy | O(n) | AC | 0.031 s | 876 KB | 11311107 |
| [1648_greedy_implementation_optimized.py](1648_greedy_implementation_optimized.py) | Python 3.12 x64 | greedy, implementation | O(n) | AC | 0.093 s | 2692 KB | 11329019 |
