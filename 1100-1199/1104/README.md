# 1104. The smallest base in which a number is divisible by the base minus one

[Timus 1104](https://acm.timus.ru/problem.aspx?space=1&num=1104) · difficulty 95 · number_theory

Original problem by Igor Goldberg, from the Tetrahedron Team Contest, May 2001.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

A number is written with the digits `0`–`9` and the letters `A`–`Z`
(`A` = 10, …, `Z` = 35), at most `10^6` of them. Find the smallest base
`k`, `2 ≤ k ≤ 36`, in which this string is a valid number divisible by
`k − 1`. Print `No solution.` if there is none.

Time limit: 1 second. Memory limit: 64 MB.

## Input

One line with the digits.

## Output

`k` in decimal, or `No solution.`

## Checking

The output is compared token by token; extra whitespace does not matter.

## Examples

### Example 1

Input:

```
B2B
```

Output:

```
13
```

## Solution

Since `k ≡ 1 (mod k − 1)`, every power of `k` is 1 modulo `k − 1`, and a
number in base `k` has the same remainder as the sum of its digits, the
same rule as divisibility by 9 in decimal. So compute the digit sum `S`
and the largest digit `m` once, then try `k` from `max(m + 1, 2)` up to
36 and print the first one for which `k − 1` divides `S`. `O(L)` for `L`
digits.

The simple sources retain O(L) input; Python/Rust also materialize digit values. The sum and base search need O(1) arithmetic words. Retained C++/Go/Java streaming alternatives use fixed 4-KB buffers, Python uses 64-KB chunks and may create a chunk-sized translate/sum temporary. They do not retain the complete number. Their state and buffers are O(1) in L; output is bounded.

The optimized Go scanner sums nonnegative digit values. Signed-magnitude conversion is confined to the generic output helper; the buffered writer handles partial writes. The current exact-source Accepted is listed in the table. The algorithm and readable base are preserved.

Pitfalls:

- the base must exceed every digit, so the search starts at `max(m + 1, 2)`;
- base 2 divides everything by 1, so a number of zeros and ones always
  has the answer 2, including a single `0`;
- the digit sum is at most `35 · 10^6` and fits in 32 bits.

The answers were checked by converting the whole string in every base
with Python's big integers and taking the remainder directly.

## Optimized solutions

The Go variant scans the token once for digit sum and maximum, then tests bases from `max(2, m + 1)` through 36, where `m` is the maximum digit; each candidate base is checked by divisibility of the digit sum by base-1. It uses portable reads/writes and fixed 4096-byte input/output buffers, completing partial writes. For L<=10^6, digit sum is at most 35*10^6. Work is O(L+36), auxiliary state O(1). The readable Rust source remains; it retains the full input and digit vector.

The optimized solutions (C++, Java, Python) never store the line of up to
`10^6` digits: they read the input in chunks of 4 KB (64 KB in Python) and
add the digits up on the way, so the memory stays small whatever the
length. Python turns a whole chunk into digit values at once with
`bytes.translate` and sums it with `sum`, without a loop over the
characters in Python code..

## Language notes

The 18 November 2026 notes describe a historical snapshot. Current
comparisons discard rival times below 0.015 s before cohort selection,
while our own smaller times are floored only for comparison. Paired
Accepted measurements remain raw. Use the shared current policy.

Current admission uses the shared [rating criteria](../../RATING_CRITERIA.md): ordinary top-ten/top-15% comparisons or the exact-compiler small-cohort reference when applicable, with time only below 1 MiB. Keep meaningful teaching versions without optimization-target stars.

Current table roles follow the [implementation policy](../../IMPLEMENTATION_POLICY.md). The basic table preserves readable solutions and useful different algorithms; a qualifying basic already closes its language. Separate optimized rows are selected by recorded time first and lower memory at equal time. Historical tuning names do not override the table roles.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1104_number_theory.cpp](1104_number_theory.cpp) | G++ 13.2 x64 | number_theory | O(L) | AC | 0.093 s | 2640 KB | 11279172 |
| [1104_number_theory.go](1104_number_theory.go) | Go 1.14 x64 | number_theory | O(L) | AC | 0.031 s | 6608 KB | 11279173 |
| [1104_number_theory.java](1104_number_theory.java) | Java 1.8 | number_theory | O(L) | AC | 0.109 s | 5448 KB | 11279175 |
| [1104_number_theory.py](1104_number_theory.py) | Python 3.12 x64 | number_theory | O(L) | AC | 0.265 s | 17808 KB | 11279174 |
| [1104_number_theory.rs](1104_number_theory.rs) | Rust 1.75 x64 | number_theory | O(L) | AC | 0.015 s | 7048 KB | 11279176 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1104_number_theory_optimized.cpp](1104_number_theory_optimized.cpp) | G++ 13.2 x64 | number_theory | O(L) | AC | 0.015 s | 96 KB | 11303551 |
| [1104_number_theory_optimized.java](1104_number_theory_optimized.java) | Java 1.8 | number_theory | O(L) | AC | 0.109 s | 372 KB | 11303552 |
| [1104_number_theory_optimized.py](1104_number_theory_optimized.py) | Python 3.12 x64 | number_theory | O(L) | AC | 0.109 s | 588 KB | 11303553 |
| [1104_number_theory_optimized.go](1104_number_theory_optimized.go) | Go 1.14 x64 | number_theory | O(L+36) | AC | 0.031 s | 808 KB | 11340107 |
