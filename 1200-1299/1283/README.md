# 1283. Years of proportional balance loss

[Timus 1283](https://acm.timus.ru/problem.aspx?space=1&num=1283) · difficulty 116 · math

Original problem by Leonid Volkov (prepared by Ivan Dashkevich), from the Ural State University Personal Contest 2004.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

An initial balance G loses p percent of its current value each year. Find the first year when it is at most L. The input gives integers G and L at most 2³¹−1, and an integer p from 1 to 99; it supplies no explicit lower bounds for the amounts. If G ≤ L the answer is zero. The finite positive-amount interpretation and the zero-threshold ambiguity are explained in the solution.

Time limit: 1 second. Memory limit: 64 MB.

## Input

Three space-separated integers G, L and p, in that order.

## Output

The number of years.

## Checking

Repository tests compare the output tokens exactly; whitespace between tokens is insignificant.

## Examples

### Example 1

Input:

```
81 64 20
```

Output:

```
2
```

### Example 2

Input:

```
625 256 20
```

Output:

```
4
```

## Solution

After k years the gold is exactly G · ((100 − p)/100)^k, and the answer
is the first k with that at most L. In whole numbers the test is

```text
G · (100 − p)^k ≤ L · 100^k
```

Multiply the two sides each year by 100−p and 100 until the left is no larger. For bounded positive initial amounts this needs at most about 2140 iterations, and products have O(Y+1) digits or fixed-base limbs after Y years. The simple C++ and Rust programs use their own little-endian base-10⁹ vectors, multiplying by one factor with carry and comparing length followed by high limbs. Go uses math/big, Java BigInteger and Python native integers. The simple arithmetic therefore takes O((Y+1)²) digit operations and O(Y+1) live arithmetic storage, including temporaries and the zero-year case. Input buffers are additional: Rust retains its input String, while Python’s input line and tokens are temporary parsing storage released after unpacking the integers. The other readers use scanner/stdio buffers for the three bounded fields.

The bound on the loop assumes positive G and L, while the statement
gives no lower bounds for them: with G > 0 and L = 0, the gold stays
positive after every finite number of years, and there is no finite
answer.

Pitfalls:

- the gold can land exactly on the limit, and floating point then
  misses it: 300 · 0.81 comes out as 243.00000000000003, one year too
  many for L = 243 (test 05), and ln(9801/10000) / ln(0.99) rounds up to
  three years instead of two (test 06);
- if the gold is already at most L, the answer is 0 (tests 03, 04).

## Optimized solutions

alternative Python implementation. Find the first year Y with G(100−p)^Y≤L100^Y by exponential bracketing and binary search on exact integer powers. No logarithm, gcd/math import or per-year big-integer multiplication loop is needed. Handle G≤L immediately, including zero; preserve exact equality boundaries. If D bounds operand bits and M(D) multiplication cost, conservative O(log²(Y+2)·M(D)) time and O(D) space. This search algorithm has a separate filename and the simple year-by-year version remains.

The optimized Java solution keeps each side as an array of base-10⁹
digits that it multiplies in place, growing the array only when a new
digit appears, instead of creating two new `BigInteger` objects every
year; a digit times at most 100 plus the carry stays below 10¹¹ and fits
in `long`. It reads G, L and p digit by digit straight from `System.in`
into `int`, which holds them since they are at most 2³¹ − 1, instead of
creating a `Scanner`: optimized Java implementation.

### Measured gains

Java retains exact annual comparison using mutable base-10⁹ limbs. For bounded initial inputs, live storage is O(Y+1) limbs plus I/O buffers, including temporary arrays while capacity grows. The tables record the current complete implementations; those observations do not isolate the resource effect of a particular change.

alternative Rust implementation. Preserve exact comparison of G*(100-p)^Y and L*100^Y, but reduce G/L and (100-p)/100 by their gcds first. Keep both products in u128 while checked multiplication succeeds; on overflow promote both unchanged pre-multiplication values to base-10^9 u32 limbs and continue exactly. The guard G<=L returns zero before reduction. No logarithms, floating point or epsilon decide the stopping boundary. With Y years and at most D limbs, time O((Y+1)·D), storage O(D); narrow limbs and the native-integer fast path reduce overhead. The Rust variant reads and writes through the C runtime, without retaining a decoded input String or building a formatted output String. The simple Accepted source is preserved.

The entries below use the shared [rating criteria](../../RATING_CRITERIA.md) and exact-source Accepted evidence. Earlier performance discussions describe historical runs and snapshots, not a separate current admission rule. Meaningful simple versions and earlier distinct implementations remain available.

optimized Go implementation. Unlike basic Go implementation, which uses `math/big`
and the unreduced factors `100-p` and `100`, this version introduces
mutable little-endian `[]uint32` limbs in base 10⁹. It divides both annual
factors by their gcd before growing the two exact products; it does not
reduce the initial `G/L` ratio. Limb multiplication and length/high-limb
comparison replace generic big-integer operations. A 256-byte refill
buffer parses the three integers with a local cursor and negative decimal
accumulation; fixed scratch buffers format the year count. The stopping
inequality is unchanged, including equality. With at most `D` limbs,
time is `O((Y+1)·D)` and live auxiliary storage is `O(D+B)` for fixed
I/O storage `B`; bounded initial values give `D = O(Y+1)`.

## Language notes

The shared [rating criteria](../../RATING_CRITERIA.md) apply to all
families: ordinary top ten or top 15% for the required metrics, with the
1–10 exact-compiler rival reference override. Below 1024 KB, only time
is compared. Rival rows faster than `0.015 s` are excluded; only our own
time is floored to that value. There is no first-place or separate
30%-improvement admission requirement, nor an ID or date cutoff.

The saved audit admits both Rust sources by ordinary time ranking,
including alternative Rust (); the earlier no-reference
explanation is superseded. C++, simple CPython and alternative Java also
pass ordinary time ranking. Alternative Go passes the sparse exact-compiler
reference on time only. Simple Go and Java miss their required comparisons
but remain teaching versions. The additional PyPy binary-search source
misses its time target but remains an unmarked basic algorithm alternative; CPython
already closes the Python position. Earlier snapshot discussion from
18 November 2026 is historical, while all paired Accepted measurements
below remain unchanged.

The source revisions discussed above have now received their own Accepted results. The solution tables list the final source-matched submission IDs and paired time/memory measurements; earlier observations describe previous revisions. All meaningful simple implementations remain available.

Current table roles follow the [implementation policy](../../IMPLEMENTATION_POLICY.md). The basic table preserves readable solutions and useful different algorithms; a qualifying basic already closes its language. Separate optimized rows are selected by recorded time first and lower memory at equal time. Historical tuning names do not override the table roles.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1283_math.cpp](1283_math.cpp) | G++ 13.2 x64 | math | O((Y+1)²) | AC | 0.015 s | 204 KB | 11284476 |
| [1283_math.go](1283_math.go) | Go 1.14 x64 | math | O((Y+1)²) | AC | 0.031 s | 1276 KB | 11284478 |
| [1283_math.java](1283_math.java) | Java 1.8 | math | O((Y+1)²) | AC | 0.109 s | 5600 KB | 11284490 |
| [1283_math.py](1283_math.py) | Python 3.12 x64 | math | O((Y+1)²) | AC | 0.078 s | 480 KB | 11284484 |
| [1283_math.rs](1283_math.rs) | Rust 1.75 x64 | math | O((Y+1)²) | AC | 0.015 s | 232 KB | 11284494 |
| [1283_math_optimized.rs](1283_math_optimized.rs) | Rust 1.75 x64 | math | O((Y+1)·D) | AC | 0.031 s | 68 KB | 11325092 |
| [1283_binary_search_math.py](1283_binary_search_math.py) | PyPy 3.10 x64 | binary_search, math | O(log²(Y+2)·M(D)) time; O(D) space | AC | 0.125 s | 252 KB | 11338287 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1283_math_optimized.java](1283_math_optimized.java) | Java 1.8 | math | O((Y+1)²) | AC | 0.093 s | 396 KB | 11338281 |
| [1283_parsing_optimized.go](1283_parsing_optimized.go) | Go 1.14 x64 | parsing | O((Y+1)²) | AC | 0.031 s | 808 KB | 11331000 |
