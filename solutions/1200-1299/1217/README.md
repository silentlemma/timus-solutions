# 1217. Tickets that are lucky both in Moscow and in St. Petersburg

[Timus 1217](https://acm.timus.ru/problem.aspx?space=1&num=1217) · difficulty 409 · combinatorics

Original problem by Leonid Volkov, from the Seventh Ural State University Collegiate Programming Contest.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

A ticket number has `N` digits, `N` even and at most 20, leading zeros
allowed. It is lucky in Moscow when its two halves have equal digit sums,
and lucky in St. Petersburg when the digits in odd positions sum like the
digits in even positions. Count the tickets lucky in both senses.

Time limit: 1 second. Memory limit: 64 MB.

## Input

One even positive integer `2 ≤ N ≤ 20`; leading zeros count as digits.

## Output

The number of such tickets.

## Checking

`tests/tests.json` uses `exact`: compare the complete integer output text after stripping trailing whitespace from the whole output. Internal spaces, line breaks, leading zeros and extra text remain significant. The own six-digit example is certified by a two-difference DP tracking the original half-sum and odd/even-sum conditions directly. Fixtures cover every legal even N from 2 to 20.

## Examples

### Example 1

Input:

```
6
```

Output:

```
6700
```

## Solution

Split the positions into four groups by half and by parity: `A` and `B`
are the odd and even positions of the first half, `C` and `D` those of
the second half, and let each letter also stand for the digit sum of its
group. The two conditions read `A + B = C + D` and `A + C = B + D`.
Adding them gives `A = D`, and subtracting gives `B = C`; conversely
those two equalities give back both conditions. The groups are
independent, so the answer is

(pairs of fillings of `A` and `D` with equal sums) × (pairs of fillings
of `B` and `C` with equal sums).

The number of ways to write a sum `s` with `k` digits comes from a small
table built one digit at a time, and each factor is the sum over `s` of
the products of two such counts. `O(N²)` with tiny constants.

Pitfalls:

- the group sizes depend on whether `N/2` is odd; counting them position
  by position avoids getting that wrong;
- the answer for `N = 20` is about `1.9·10¹⁷`, beyond 32 bits but within
  64.

The formula was checked by brute force over all six-digit tickets, and
every even `N` from 2 to 20 was compared with a separately written
solution.

The simple implementations keep only current/next digit-sum vectors and a constant number of matching distributions: `O(N)` live auxiliary entries, not an N×N table. They do `O(N²)` bounded-integer arithmetic. Python uses arbitrary-precision integers, but all legal counts fit signed 64 bits. The inclusion–exclusion versions use scalar binomial accumulators: `O(N²)` arithmetic time and `O(1)` arithmetic state, without a DP table. Input/output/library buffers are additional; optimized Rust retains its input line of length H, `O(H)` input storage, whereas optimized Go uses one fixed 32-byte input/output buffer. The stated constant arithmetic space does not imply that every language reader stores no input.

## Optimized solutions

Go, Java and Rust count a pair of k-digit groups of equal sum without building a table. Complement every digit in the second group to nine. The new 2k digits must then sum to 9k. Count unrestricted nonnegative solutions by stars and bars, and use inclusion–exclusion to remove digits of at least ten. For j chosen invalid digits, subtract ten from each and use target 9k − 10j. Multiply the counts for the two independent groups. Go reuses its input buffer to write the decimal answer from right to left. Standard-handle syscall.Read and syscall.Write retry interrupted calls and complete partial writes.

The cached exact-source audit qualifies all eight sources under the shared [rating criteria](../../../docs/RATING_CRITERIA.md). Simple C++ at 0.001 s / 192 KB and Python at 0.078 s / 436 KB already provide fast coverage and are reused without copies. Below 1024 KB compare only time; the obsolete simple-Python star is removed. Simple Go at 1072 KB and Java at 1592 KB require both metrics and pass. Go and Rust use the same-language fallback in this cache. Raw C++ 0.001 s remains recorded even though the policy floors comparison time to 0.015 s. There is no separate first-place or gain-based admission.

## Language notes

These notes describe the simple implementations.

- All languages build the digit-sum tables the same way; Python uses
  arbitrary-precision integers, the others use 64-bit integers.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1217_combinatorics.cpp](1217_combinatorics.cpp) | G++ 13.2 x64 | combinatorics | O(N²) | AC | 0.001 s | 192 KB | 11283672 |
| [1217_combinatorics.go](1217_combinatorics.go) | Go 1.14 x64 | combinatorics | O(N²) | AC | 0.031 s | 1072 KB | 11283673 |
| [1217_combinatorics.java](1217_combinatorics.java) | Java 1.8 | combinatorics | O(N²) | AC | 0.109 s | 1592 KB | 11283675 |
| [1217_combinatorics.py](1217_combinatorics.py) | Python 3.12 x64 | combinatorics | O(N²) | AC | 0.078 s | 436 KB | 11283674 |
| [1217_combinatorics.rs](1217_combinatorics.rs) | Rust 1.75 x64 | combinatorics | O(N²) | AC | 0.031 s | 224 KB | 11283677 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1217_math_optimized.go](1217_math_optimized.go) | Go 1.14 x64 | math | O(N²) | AC | 0.015 s | 292 KB | 11345890 |
| [1217_math_optimized.java](1217_math_optimized.java) | Java 1.8 | math | O(N²) | AC | 0.093 s | 292 KB | 11310353 |
| [1217_math_optimized.rs](1217_math_optimized.rs) | Rust 1.75 x64 | math | O(N²) | AC | 0.015 s | 196 KB | 11310720 |
