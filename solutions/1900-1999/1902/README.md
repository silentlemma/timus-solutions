# 1902. Meeting Times

[Timus 1902](https://acm.timus.ru/problem.aspx?space=1&num=1902) · difficulty 116 · math

Original problem by Denis Dublennykh, from Ural Championship 2012.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

One object enters a segment at time s. Another n objects traverse the
same segment in the opposite direction, entering at times sᵢ. Every
object has the same constant speed and takes t time units to traverse
the segment. Find the encounter times. Limits: 1 second and 64 MB.

## Input

The first line gives the integers n, t, s, with 1 ≤ n ≤ 100, 1 ≤ t ≤ 100 and
360 ≤ s ≤ 1200. The next line contains n integer entry times in strictly
increasing order: s−t < s₁ < … < sₙ < s+t. Only feasible combinations
of these constraints occur.

## Output

Print the n encounter times in input order, separated by spaces or line breaks.
Absolute or relative error at most 10⁻⁶ is accepted.

## Checking

Numeric tokens are compared with absolute/relative tolerance 10⁻⁶.
There must be exactly n finite values. Tests use `float:1e-6` judging.

## Examples

```
4 9 517
509 516 517 525
```

```
517.500000
521.000000
521.500000
525.500000
```

## Solution

Measure distance in units traveled per unit time, so the segment length
is t and both speeds are 1. At an encounter time u, the first object
has covered u−s and the opposing object has covered u−sᵢ. Their distances
add to the segment length:

`(u − s) + (u − sᵢ) = t`, hence `2u = s + sᵢ + t`.

Output `(s + sᵢ + t) / 2` for each entry. The strict input bounds ensure
`max(s, sᵢ) < u < min(s+t, sᵢ+t)`, so neither trip has ended or is yet
to begin. No filtering or event simulation is necessary.

The encounter equation is necessary because the objects occupy the same
point. Their combined covered distance increases strictly at rate 2,
so the equation has exactly one solution. It lies within both trips by
the input bounds, proving that each printed time is the unique encounter.

All inputs are integers; the answer is an integer or half-integer.
Keep the numerator as an integer and print `.000000` when it is even
and `.500000` when it is odd. This is exact and avoids rounding and
locale issues. Do not perform integer division without printing the
remainder. Each numerator is below 2600, so 32-bit integers suffice.

In the own example, the entries 509, 516, 517 and 525 give times 517.5, 521, 521.5 and 525.5. The permitted entry window is strictly between 508 and 526; both parity cases and entries before/at/after s are covered.

Time is `O(n)`. Each encounter needs `O(1)` arithmetic state; implementations
that retain input tokens or buffered output use `O(n)` total space.

## Optimized solutions

The optimized C++ solution reads with `scanf` and prints with `printf`
instead of `std::cin` and `std::cout`, so the program does without
`iostream` and the memory it sets up; the output is the same:
optimized C++ implementation.

## Language notes

Each meeting uses O(1) arithmetic state; total time is O(I+n) for I input bytes. C++/Go stream numbers and answers; canonical bounded tokens give O(1) space. Go explicitly converts token text in decimal with strconv.Atoi, avoiding fmt.Fscan integer interpretation of a leading zero as octal. Python/Rust retain full input tokens/String, conservatively O(I+n) space; Java streams input but stores O(n) output text. The exact numerator is between 721 and 2599, so no overflow or floating-point rounding is needed. Read exactly n entries: t is a duration, not an absolute time. General Go space is O(B) for longest numeric token B, as stated in its table.

Under the [shared criteria](../../RATING_CRITERIA.md), compare top ten or top 15% in the selected language cohort, except 1–10 exact-compiler rivals use the selected-reference test. Foreign times below 0.015 s are excluded first. Own memory strictly below 1024 KB means time only; otherwise both metrics apply.

All current solution-table rows have verified exact-source Accepted receipts.

The readable basic implementations already provide source-verified qualifying coverage for Rust; a separate fast file is not required for those families. The current solution tables retain each remaining implementation's own Accepted and paired measurements.

The tables use L=I for the input byte count, so O(L+n) and O(I+n) denote the same bound.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1902_math.cpp](1902_math.cpp) | G++ 13.2 x64 | math | O(L+n) time; O(1) space | AC | 0.015 s | 432 KB | 11304061 |
| [1902_math.go](1902_math.go) | Go 1.14 x64 | math | O(L+n) time; O(B) space | AC | 0.015 s | 1108 KB | 11333027 |
| [1902_math.java](1902_math.java) | Java 1.8 | math | O(L+n) time; O(n) space | AC | 0.109 s | 444 KB | 11304348 |
| [1902_math.py](1902_math.py) | Python 3.12 x64 | math | O(L+n) time/space | AC | 0.078 s | 336 KB | 11291224 |
| [1902_math.rs](1902_math.rs) | Rust 1.75 x64 | math | O(L+n) time/space | AC | 0.015 s | 228 KB | 11291229 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1902_math_optimized.cpp](1902_math_optimized.cpp) | G++ 13.2 x64 | math | O(L+n) time; O(1) space | AC | 0.015 s | 124 KB | 11304349 |
