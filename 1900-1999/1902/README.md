# 1902. Meeting Times

[Timus 1902](https://acm.timus.ru/problem.aspx?space=1&num=1902) · difficulty 116 · math

Original problem by Denis Dublennykh, from Ural Championship 2012.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

**Current source verification.** The current solution tables below now use source-verified Accepted receipts for the revised files. Earlier review notes mentioning pending submissions or historical table pairs describe the checkpoint before resubmission; those pending-Accepted statements are superseded by this verification. Time and memory in each current row come from its single listed submission. Separate simple versions are retained for clarity and are not optimization targets.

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

Print the n encounter times in input order, separated by whitespace.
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
[1902_math_optimized.cpp](1902_math_optimized.cpp).

### Measured gains

The following Accepted pairs record observed tradeoffs, not an admission rule. C++ has equal displayed time and lower memory. Compact Rust uses less memory but its displayed time is higher; the simple Rust source remains available. Qualifying bases need no identical optimized copy.

- `1902_math_optimized.cpp`: time reduction +0.00%; memory reduction
  +71.30%; base: `1902_math.cpp`.

`1902_math_optimized.rs`. Process each encounter independently. Store twice its time as the exact integer start+duration+opponent_start, then print the quotient and either .0 or .5. No floating-point rounding, encounter list or output builder is needed: O(N) time and O(1) auxiliary space. Rust uses the C runtime for input/output, avoiding full decoded input/output String values and Rust formatting. The simple accepted source remains unchanged.

Compared with `1902_math.rs`: time 0.015 s → 0.046 s; memory 228 KB → 56 KB.

## Language notes

For L input bytes, all sources use O(L+n) time and O(1) arithmetic state per meeting. C++/Go stream numbers through buffered input and print each result; total working space is O(1) for canonical bounded-width tokens. Go reads each numeric token as text and uses strconv.Atoi explicitly in decimal: fmt.Fscan into an integer treats an initial zero as an octal prefix. This small input correction preserves the simple meeting formula. Python/Rust retain complete input tokens/String, so their conservative total space is O(L+n); Java streams input but stores O(n) output text. Compact Rust uses C getchar/putchar with fixed scalar/digit state, and no whole-input/output list. Its exact .0/.5 suffix is as valid as six decimal places. The integer numerator lies between 721 and 2599, so all ports avoid overflow and rounding. Reading exactly n entries matters; t is a duration, not an absolute time. For Go, B is the longest numeric token in bytes: the temporary string/scanner buffer uses O(B) total space if padding is not bounded; B is constant for canonical numbers. The Go table states that general bound.

Under the [shared criteria](../../RATING_CRITERIA.md), compare top ten or top 15% in the selected language cohort, except 1–10 exact-compiler rivals use the selected-reference test. Foreign times below 0.015 s are excluded first. Own memory strictly below 1024 KB means time only; otherwise both metrics apply. There is no 30% improvement or separate first-place waiver.

The complete saved C++ cohort has 80 current rivals: both time ranks are 1/81. Java has 96, time 10/97; Python has 48 current entries (30 CPython 3.12 and 18 PyPy 3.10), time 5/49. These sources are below 1024 KB and pass on time. Rust has no current rival and explicitly falls back to two Rust 1.25 entries; base 1/3 and compact 3/3 pass ordinary top ten on time. Go has two exact Go 1.14 rivals: selected SECOND #10802635 is 0.031 s / 1020 KB, giving limits 0.046 s (one judge tick) and 1173 KB. Historical #11291222 at 0.031 s / 1104 KB passes both; its descriptive 1/3 time rank is not the admission test.

The Go table row retains that historical Accepted pair. The decimal-input revision is locally checked but still needs a fresh Accepted for its exact bytes; no old measurements are assigned to the revision. All other six judged sources and every compiler/ID/time/memory pair remain unchanged. Saved positions are not a live ranking claim.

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
| [1902_math_optimized.rs](1902_math_optimized.rs) | Rust 1.75 x64 | math | O(L+n) time; O(1) space | AC | 0.046 s | 56 KB | 11324873 |
