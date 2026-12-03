# 1349. Positive Power Witnesses

[Timus 1349](https://acm.timus.ru/problem.aspx?space=1&num=1349) · difficulty 51 · math

Original problem credited to Pierre Fermat, from the School Championship, March 2005.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

**Current comment-revision Accepted.** `1349_math_optimized.py` — #11335531, 0.062 s / 620 KB. Executable algorithms are unchanged. Each time/memory pair belongs to that exact source-matched submission; earlier comparisons below are historical.

## Task

Given n, 0 ≤ n ≤ 100, find three different integers a, b, c from 1 to
100 with aⁿ + bⁿ = cⁿ, the one with the smallest a, then the smallest
b, then the smallest c, or print −1 if there is none.

Time limit: 1 second. Memory limit: 64 MB.

## Input

The number n.

## Output

a, b and c, or −1.

## Checking

Repository tests compare the output tokens exactly; whitespace between tokens is insignificant.

## Examples

### Example 1

Input:

```
2
```

Output:

```
3 4 5
```

### Example 2

Input:

```
3
```

Output:

```
-1
```

## Solution

- n = 0: every power is 1, and 1 + 1 is never 1, so there is no answer.
- n = 1: a + b = c, and the smallest choice with three different numbers
  is 1 2 3.
- n = 2: the smallest Pythagorean triple, 3 4 5, is the first in the
  required order.
- n ≥ 3: by Fermat's last theorem aⁿ + bⁿ = cⁿ has no solution in positive
  integers.

`O(1)`.

Pitfalls:

- n = 0 has no answer even though every power is equal (test 01);
- the numbers must be different, which rules out answers like 1 1 2 for
  n = 1.

A search over all triples up to 100 for n from 0 to 5 gave the same
answers.

## Optimized solutions

**Historical measurements before the comment-only resubmission.** `1349_math_optimized.py`. Keep the complete mathematical cases: positive witnesses exist only for powers one and two, with smallest triples 1,2,3 and 3,4,5; power zero and powers above two have no solution. Normalize the sole decimal token by stripping surrounding whitespace, an optional plus and leading zeros, then compare bytes with 1 and 2 instead of constructing an int or answer dictionary. Write the complete fixed answer before os._exit(0). Parsing costs O(I) for I input bytes, mathematical work is constant; no precomputed table of arbitrary answers. The new CPython time is 0.062 s with 644 KB, versus old PyPy 0.109 s/172 KB; the memory increase is explicit and the teaching version remains.

**Historical measurements before the comment-only resubmission.** Python #11327873 `0.062 s / 644 KB` passes the shared time-only
criterion at rank 5/130; memory rank 98/130 is not required below
1024 KB. There is no separate first-place target or Python asterisk.
The earlier PyPy #11325067 `0.109 s / 172 KB` is a distinct historical
pair, not this CPython source's measurements. Teaching sources remain.

**Historical measurements before the comment-only resubmission.** - `1349_math_optimized.py`: 0.062 s / 644 KB; retained teaching base `1349_math.py`: 0.093 s / 336 KB.

The optimized solutions print the same three answers. Java parses the
exponent by hand with `System.in.read` instead of `Scanner`: 0.062 s
instead of 0.125 s and 316 KB instead of 1612 KB. Rust writes the answer
as a byte string with `write_all` instead of `println!`: 0.031 s instead
of 0.062 s and 212 KB instead of 232 KB.

## Language notes

Mathematical case selection and the fixed two-entry Python answer
dictionary use O(1) time/space. Including I input bytes, parsing costs
O(I), independently of the constant number of arithmetic operations.
Both Rust files retain a String, and optimized Python retains input
bytes plus strip copies: O(I) storage. Simple Python temporarily
retains its input line, O(line length). C++/Go/Java do not explicitly
keep the whole input: their explicit mathematical state is O(1), plus
the parser's buffers/token storage. A conservative full-program space
bound for arbitrary-length spellings is O(I+1); canonical bounded
input and fixed output reduce these costs to constants.

The shared [criteria](../../RATING_CRITERIA.md) apply: exclude rivals
below 0.015 s, no separate first-place or 30%-improvement admission.
Optimized Java passes time rank 1/267. Go's two exact-version rivals
select the second reference, limits 0.031 s / 1154.60 KB; its 1064 KB
requires both. Rust has three exact rivals, third-reference time
limit 0.062 s; both Rust files pass time only. Paired historical
measurements and meaningful simple versions remain unchanged.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|------------|
| [1349_math.cpp](1349_math.cpp) | G++ 13.2 x64 | math | O(I) input; O(1) mathematical cases | AC | 0.015 s | 124 KB | 11285147 |
| [1349_math.go](1349_math.go) | Go 1.14 x64 | math | O(I) input; O(1) mathematical cases | AC | 0.015 s | 1064 KB | 11285150 |
| [1349_math.java](1349_math.java) | Java 1.8 | math | O(I) input; O(1) mathematical cases | AC | 0.125 s | 1612 KB | 11285153 |
| [1349_math.py](1349_math.py) | Python 3.12 x64 | math | O(I) input; O(1) mathematical cases | AC | 0.093 s | 336 KB | 11285152 |
| [1349_math.rs](1349_math.rs) | Rust 1.75 x64 | math | O(I) input; O(1) mathematical cases | AC | 0.062 s | 232 KB | 11285154 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|------------|
| [1349_math_optimized.java](1349_math_optimized.java) | Java 1.8 | math | O(I) input; O(1) mathematical cases | AC | 0.062 s | 316 KB | 11303601 |
| [1349_math_optimized.rs](1349_math_optimized.rs) | Rust 1.75 x64 | math | O(I) input; O(1) mathematical cases | AC | 0.031 s | 212 KB | 11303602 |
| [1349_math_optimized.py](1349_math_optimized.py) | Python 3.12 x64 | math | O(I) input; O(1) mathematical cases | AC | 0.062 s | 620 KB | 11335531 |
