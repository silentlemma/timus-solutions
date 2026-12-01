# 1586. Threeprime Numbers

[Timus 1586](https://acm.timus.ru/problem.aspx?space=1&num=1586) · difficulty 144 · dp

Original problem by Denis Musin, from the ACM ICPC 2007–2008 NEERC Eastern Subregional Contest, Yekaterinburg, October 27, 2007.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

A number is threeprime when every three neighbouring digits form a
three-digit prime. Count the n-digit threeprime numbers
(3 ≤ n ≤ 10000) modulo 10⁹ + 9.

Time limit: 2 seconds. Memory limit: 64 MB.

## Input

n.

## Output

The count modulo 10⁹ + 9.

## Checking

Repository tests compare the complete output text, ignoring only trailing whitespace. Preserve meaningful spaces, line breaks, case and punctuation.

## Examples

### Example 1

Input:

```
4
```

Output:

```
204
```

## Solution

Whether a digit can follow depends only on the last two digits, so
count the numbers by them. For n = 3 every three-digit prime counts
once, under its last two digits. Each further digit c appends to a
number ending in ab exactly when abc is a three-digit prime, and the
new number ends in bc. The 143 three-digit primes give 143 transitions
per digit: `O(143·n)`. The results were checked against testing every
number of up to six digits.

Pitfalls:

- a three-digit prime cannot start with 0, so no window may start with a
  zero digit either; counting by the primes themselves takes care of it;
- the count overflows quickly and is taken modulo 10⁹ + 9, not
  10⁹ + 7.

## Optimized solutions

`1586_dp_optimized.rs`. Keep DP on the last two digits for prime three-digit windows. Sieve primes below 1000 once and precompute their u8 (prefix,suffix) transitions, so each DP step avoids repeated division/modulo of the prime. Two fixed 100-cell u32 rows replace allocated u64 vectors. Each addition is below twice 1,000,000,009, fitting u32 and needing only one subtraction; sum the final row in u64. With P valid prime transitions, time O(1000 log log 1000+nP), fixed O(1000) storage. Input/output are direct.

Compared with `1586_dp.rs`: time 0.015 s → 0.015 s; memory 240 KB → 52 KB.

The optimized C++ solution stores the two-digit start and end of every
prime transition once, in fixed arrays, instead of taking `p / 10` and
`p % 100` again at every digit, and reuses two fixed arrays of counts
instead of a new `vector` for every digit. The counts are `int` instead
of `long long`, and each addition is reduced by one conditional
subtraction instead of `%`: two residues below 10⁹ + 9 add up to less
than 2³¹: {1586_dp_optimized.cpp}.

The optimized Go solution stores the two-digit start and end of every
prime transition once, in fixed arrays, and reuses two fixed arrays of
counts instead of a new slice for every digit; each addition is reduced
by one conditional subtraction instead of `%`: {1586_dp_optimized.go}.

The optimized Java solution reads `n` byte by byte with `System.in.read`
instead of a `Scanner`, stores the two-digit start and end of every
prime transition in `int` arrays instead of iterating over a list of
boxed `Integer` primes, and swaps two count arrays instead of allocating
a new one for every digit. The counts are `int` instead of `long`, and
each addition is reduced by one conditional subtraction instead of `%`:
two residues below 10⁹ + 9 add up to less than 2³¹:
{1586_dp_optimized.java}.

For `n = 3` the optimized Python solution prints the number of
three-digit primes, 143. For `n ≥ 4` it raises a transition matrix to a
power instead of stepping through all `n` digits. From the fourth digit
on, both of the last two digits end a three-digit prime, so each is 1,
3, 7 or 9 and only 16 pairs remain; a 16 × 16 matrix counts the primes
leading from one pair to another. The counts for four digits times this
matrix to the power `n − 4`, computed by repeated squaring with at most
14 squarings for `n ≤ 10000`, give the answer, `O(16³ log n)` in all:
{1586_dp_matrix.py}.

### Measured gains

The following percentages describe observed Accepted runs of the named source/compiler pairs. They are not a separate 30% admission rule. Negative reduction means increased cost. Meaningful simple and distinct optimized sources remain available under the shared rating policy.

- `1586_dp_optimized.cpp`: time reduction +0.00%; memory reduction
  +47.06%; base: `1586_dp.cpp`.

- `1586_dp_optimized.go`: time reduction +0.00%; memory reduction
  +83.27%; base: `1586_dp.go`.

- `1586_dp_optimized.java`: time reduction +36.26%; memory reduction
  +93.08%; base: `1586_dp.java`.

- `1586_dp_matrix.py`: time reduction +76.15%; memory reduction -44.26%;
  base: `1586_dp.py`.

## Language notes

Use the shared [rating criteria](../../RATING_CRITERIA.md): top ten or top 15% for all five families; below 1024 KB compare time only. With 1–10 eligible rivals on the exact compiler, replace ranks by the robust first/second/third reference and the 15% allowance, with at least one displayed timer tick for time. Rival runs below 0.015 s are excluded before cohort selection; a candidate time below 0.015 s is instead floored to 0.015 s. Ties share a rank. A 30% improvement or a separate first-place language target is not a current admission route.

Compare each candidate with eligible other-author submissions: all submissions of our author are excluded from the rival cohort, regardless of source, date or ID. Apply exact-compiler selection and the documented same-language fallback before choosing a sparse reference. Candidate times below 0.015 s are floored, while rival times below 0.015 s are excluded; these are different operations. The former 18 November 2026 note about absent Rust comparisons and improvement-based admission is historical. Current cached numeric comparison admits both exact Rust sources by time alone (240 KB and 52 KB); no first-place-plus-memory or 30% alternative is needed. C++ and Go retain qualifying bases as well as distinct optimized implementations; Java uses its optimized DP and Python its matrix version. The table pairs and descriptive reductions above keep their own source/runtime identities.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1586_dp.cpp](1586_dp.cpp) | G++ 13.2 x64 | dp | O(n) | AC | 0.015 s | 204 KB | 11287946 |
| [1586_dp.go](1586_dp.go) | Go 1.14 x64 | dp | O(n) | AC | 0.031 s | 6456 KB | 11287947 |
| [1586_dp.java](1586_dp.java) | Java 1.8 | dp | O(n) | AC | 0.171 s | 6072 KB | 11287950 |
| [1586_dp.py](1586_dp.py) | Python 3.12 x64 | dp | O(n) | AC | 0.390 s | 488 KB | 11287948 |
| [1586_dp.rs](1586_dp.rs) | Rust 1.75 x64 | dp | O(n) | AC | 0.015 s | 240 KB | 11287953 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1586_dp_optimized.cpp](1586_dp_optimized.cpp) | G++ 13.2 x64 | dp | O(n) | AC | 0.015 s | 108 KB | 11304491 |
| [1586_dp_optimized.go](1586_dp_optimized.go) | Go 1.14 x64 | dp | O(n) | AC | 0.031 s | 1080 KB | 11304492 |
| [1586_dp_optimized.java](1586_dp_optimized.java) | Java 1.8 | dp | O(n) | AC | 0.109 s | 420 KB | 11304525 |
| [1586_dp_matrix.py](1586_dp_matrix.py) | Python 3.12 x64 | dp, matrix | O(16³ log n) | AC | 0.093 s | 704 KB | 11304526 |
| [1586_dp_optimized.rs](1586_dp_optimized.rs) | Rust 1.75 x64 | dp | O(1000 log log 1000+nP) time; O(1000) space | AC | 0.015 s | 52 KB | 11325529 |
