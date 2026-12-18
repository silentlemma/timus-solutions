# 1783. Nuclear Arms Race

[Timus 1783](https://acm.timus.ru/problem.aspx?space=1&num=1783) · difficulty 473 · simulation

Original problem by Pavel Atnashev, from the XV Open USU Championship.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

One country plans to hold exactly aᵢ warheads at the end of month i.
Its rival starts with none, and at the start of month i, knowing the
plans aᵢ, …, aᵢ₊ₘ₋₁, picks the smallest whole change xᵢ such that
changing its stock by xᵢ in each of the next m months would keep it at
or above the plan at the end of each of them. Only that month's change
is made; the next month the choice is made again. Print x₁, …, xₙ.

Time limit: 0.5 seconds. Memory limit: 64 MB.

## Input

n and m (1 ≤ n ≤ 10000, 1 ≤ m ≤ 50), then a₁, …, aₙ₊ₘ₋₁
(0 ≤ aᵢ ≤ 10⁵).

## Output

Print exactly n signed integer orders x₁..xₙ in month order, separated by spaces. Negative values mean disposal; only the current month is actually executed.

## Checking

Exact token comparison: require the unique sequence of n minimal integer orders, not merely any feasible plan. Whitespace does not matter. Negative canonical tokens are allowed; leading zeroes, explicit plus signs, fractions, wrong values and extra/missing tokens fail if they differ from the expected spelling. No numerical tolerance applies.

## Examples

### Example 1

Input:

```
5 3
4 0 9 0 0 1 0
```

Output:

```
4 3 2 -2 -2
```

## Solution

With actual stock s at month i, a constant hypothetical order x must satisfy s+t·x≥aᵢ₊ₜ₋₁ for every t = 1..m. Each constraint requires x≥ceil((aᵢ₊ₜ₋₁−s)/t); their maximum is therefore both feasible and the unique minimal integer. Apply ONLY s←s+x, then replan next month. Do not carry out m copies of an earlier hypothetical order.

For nonnegative delta use (delta+t−1)/t. For negative delta, truncation toward zero (C++/Go) is already its ceiling; applying the positive formula blindly is wrong. Java uses −floorDiv(s−target, t), Python −((s−target)//t), Rust −(s−target).div_euclid(t) with positive t. All avoid floating-point rounding.

The actual stock stays 0..100000 by induction: x≥aᵢ−s implies s+x≥0; every candidate ceiling is≤100000−s, since that is a nonnegative feasible upper bound, so s+x≤100000. Thus orders/deltas lie in−100000..100000. This bound concerns actual monthly stock, not every hypothetical future stock. Time O(nm), at most 500000 candidate evaluations. C++/Go bases retain n+m−1 plans and stream answers: O(n+m) plan space plus fixed I/O. Java/Python/Rust bases also retain O(n) output, and their whole-input text/tokens add O(I) physical input space. Python additionally materializes integer/token lists, Rust output strings/join, Java input/output StringBuilders. None is an O(m)-space base.

Our example has orders 4, 3, 2, −2, −2 and actual stocks 4, 7, 9, 7, 5. The last negative ceilings are rounded upward correctly. An independent monotone search for the smallest feasible x verifies outputs and rejects x−1, rather than reusing the ceiling formula. Tests include maximum n/m, m=1, negative halves, final lookahead changes, zero/plateau/spiky plans and maximum-width alternating orders.

## Optimized solutions

All three compact sources keep only the m-value window. Initially read m targets; after executing month i, replace the oldest slot with the next target only if another output month remains, then advance the head. Exactly m+n−1 targets are read. C++/Go walk with a wrapped index; Rust scans plan[first..] then plan[..first] in chronological order. Time remains O(nm), plan storage O(m) plus bounded I/O, with no full input/answer retention.

C++ seeds best with the t=1 bound and divides for t≥2 only if delta>best·t. For integer best this is equivalent to ceil(delta/t)>best for either sign. With |best|≤100000, t≤50, |best·t|≤5000000 fits signed 32-bit integers; positive numerator≤100049. Go evaluates every ceiling and keeps the maximum. C++ uses 16 KiB input/output each; Go 8192 bytes each and reserves 8 bytes before writing a signed number plus separator. Magnitude≤100000 needs 6 digits plus optional minus and one separator, at most 8 bytes. Rust uses 4096-byte input, 8192-byte output and 20-digit signed-magnitude scratch, handles partial native writes and Windows binary-mode setup. All stream at most 8 n output bytes.

Accepted formatting-only base revisions are Java#11327472, C++#11327473, Python#11327474, Rust#11327475; they keep their own table pairs, with no speedup attributed to formatting. Compact C++#11326998 is 0.015 s/104 KB; previous#11315303 was 0.031 s/88 KB, a distinct historical pair with lower memory. Current teaching C++#11327473 is 0.031 s/264 KB. Go compact#11315305 remains 0.031 s/300 KB versus base 0.031 s/1384 KB. Compact Rust#11329204 remains 0.015 s/72 KB versus base#11327475 at 0.031 s/828 KB. All readable simple sources remain.

## Language notes

Use shared [criteria](../../RATING_CRITERIA.md): top 10 OR top 15%, time alone below 1024 KB, sparse reference for 1–10 EXACT compiler peers, larger relative/one-tick time limit, excluding foreign times below 0.015 s. There is no separate first-place or 30% improvement target.

Current cache: C++42 peers, base 264 KB time 25/43 fails, compact 104 KB time 1/43 passes alone; the preserved teaching base is not fast coverage. Java 15 peers, base 2388 KB time 7/16 and memory 4/16 both pass. CPython has TWO exact peers, second#11125404(0.203 s/2516 KB) gives 0.23345 s/2893.40 KB: base 0.187 s/2584 KB passes BOTH, not merely a family top-ten claim. Rust has one exact#11251266(0.015 s/928 KB), time cap 0.031 s from one displayed tick: base 828 KB at 0.031 s and compact 72 KB at 0.015 s both pass time alone.

Go has no foreign entries even after same-language fallback. Its unchanged compact source is individually reviewed against exact Accepted compact C++ for the signed-ceiling recurrence, ring window, bounded work/stock and buffer writes. This is qualitative admission, not a numeric rank or a proven numerical failure. The earlier model-assisted review is preserved verbatim under the new individual review; the obsolete star and unused footnote are removed. Basic Go remains available, with its own Accepted evidence and O(n+m) plan storage.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1783_simulation.cpp](1783_simulation.cpp) | G++ 13.2 x64 | simulation | O(n m) | AC | 0.031 s | 264 KB | 11327473 |
| [1783_simulation.go](1783_simulation.go) | Go 1.14 x64 | simulation | O(n m) | AC | 0.031 s | 1384 KB | 11289783 |
| [1783_simulation.java](1783_simulation.java) | Java 1.8 | simulation | O(n m) | AC | 0.14 s | 2388 KB | 11327472 |
| [1783_simulation.py](1783_simulation.py) | Python 3.12 x64 | simulation | O(n m) | AC | 0.187 s | 2584 KB | 11327474 |
| [1783_simulation.rs](1783_simulation.rs) | Rust 1.75 x64 | simulation | O(n m) | AC | 0.031 s | 828 KB | 11327475 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1783_simulation_optimized.cpp](1783_simulation_optimized.cpp) | G++ 13.2 x64 | simulation | O(n·m) | AC | 0.015 s | 104 KB | 11326998 |
| [1783_simulation_optimized.go](1783_simulation_optimized.go) | Go 1.14 x64 | simulation | O(n·m) | AC | 0.031 s | 300 KB | 11315305 |
| [1783_implementation_parsing_optimized.rs](1783_implementation_parsing_optimized.rs) | Rust 1.75 x64 | implementation, parsing | O(nm) time; O(m) space + bounded I/O buffers | AC | 0.015 s | 72 KB | 11329204 |
