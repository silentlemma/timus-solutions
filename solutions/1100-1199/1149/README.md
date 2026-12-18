# 1149. Writing out a nested expression of sines

[Timus 1149](https://acm.timus.ru/problem.aspx?space=1&num=1149) · difficulty 61 · strings

Original problem by Vladimir Gladkov, from the Ural Team Programming Championship, Perm, April 2001, trial round.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

Let `Aₙ = sin(1−sin(2+sin(3−…sin(n)…)))`, with the signs alternating
minus and plus, and
`S_N = (…((A₁+N)A₂+N−1)A₃+…+2)A_N+1`. For `1 ≤ N ≤ 200`, print the text of
`S_N` exactly as in the example, without spaces.

Time limit: 1 second. Memory limit: 64 MB.

## Input

`N`.

## Output

The expression `S_N`.

## Checking

Repository tests compare tokens exactly (`tests/tests.json`). The
expression must match the reference as one token; leading/trailing
whitespace is ignored, but spaces inside the expression split the
token and fail. There is no numeric evaluation of the sines.

## Examples

### Example 1

Input:

```
6
```

Output:

```
(((((sin(1)+6)sin(1-sin(2))+5)sin(1-sin(2+sin(3)))+4)sin(1-sin(2+sin(3-sin(4))))+3)sin(1-sin(2+sin(3-sin(4+sin(5)))))+2)sin(1-sin(2+sin(3-sin(4+sin(5-sin(6))))))+1
```

## Solution

Only the text is asked for, nothing is computed. `Aₙ` is `sin(1`, then for
each next `k` the sign (minus after an odd number, plus after an even one)
and `sin(k`, and finally `n` closing brackets. `S_N` opens with `N − 1`
brackets; then for `i` from 1 to `N` it has `Aᵢ`, a plus, the number
`N − i + 1`, and a closing bracket after every part but the last. The
output has about `4·N²` characters, 165 thousand for `N = 200`, built in
one string. `O(N²)`.

Let D be the number of output characters. Five of the six basic versions
retain the complete answer: O(D+N) auxiliary character/list storage,
including Python parts and the joined string; a temporary sine has
O(N) characters under N<=200. Rust also retains its I input bytes,
Python its input line. Alternative Python emits fragments but still
keeps the growing sine prefix and current fragment, O(N) characters,
not O(1). Alternative C++ streams with fixed numeric/stdio state; Java
uses a fixed 4096-byte buffer and digit recursion of at most three
levels. Output work is O(D); table O(N²) uses the at-most-three-digit
argument width. With unbounded decimal widths D=Theta(N² log(N+1)).

Pitfalls:

- the sign after `k` depends on `k`, not on the depth of the sine;
- the last part `A_N+1` has no closing bracket;
- for `N = 1` the answer is just `sin(1)+1`;
- there are no spaces anywhere.

The answers were compared with a second construction that wraps the
expression from the inside out, `(S)Aᵢ+…`, with `Aᵢ` built by recursion,
for every test.

Basic streaming Python alternative: Alternative Python emits each fragment while extending the previous sine prefix, retaining that prefix and the current fragment. Both Python implementations meet the shared performance criteria; the recorded measurements belong to separate runs and give no portable speed guarantee.

## Optimized solutions

The optimized C++ solution uses `scanf`, `printf` and `putchar` instead of `iostream` and emits the expression piece by piece instead of retaining a complete `std::string`.

Optimized Java parses input bytewise instead of Scanner and writes directly through a fixed 4096-byte buffer.

Recorded comparisons: C++: equal time with less memory; Java: lower time and memory. These are paired judge observations, not a portable speed guarantee.

## Language notes

- The full-answer Python construction joins parts; its C++, Go, Java and Rust counterparts use strings or builders. The additional basic Python alternative streams fragments.

Current table roles follow the [implementation policy](../../IMPLEMENTATION_POLICY.md). The basic table preserves readable solutions and useful different algorithms; a qualifying basic already closes its language. Separate optimized rows are selected by recorded time first and lower memory at equal time. Historical tuning names do not override the table roles.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1149_strings.cpp](1149_strings.cpp) | G++ 13.2 x64 | strings | O(N²) | AC | 0.015 s | 768 KB | 11280016 |
| [1149_strings.go](1149_strings.go) | Go 1.14 x64 | strings | O(N²) | AC | 0.015 s | 2976 KB | 11280150 |
| [1149_strings.java](1149_strings.java) | Java 1.8 | strings | O(N²) | AC | 0.125 s | 4356 KB | 11280213 |
| [1149_strings.py](1149_strings.py) | Python 3.12 x64 | strings | O(N²) | AC | 0.046 s | 780 KB | 11280177 |
| [1149_strings.rs](1149_strings.rs) | Rust 1.75 x64 | strings | O(N²) | AC | 0.015 s | 636 KB | 11280243 |
| [1149_strings_implementation.py](1149_strings_implementation.py) | Python 3.12 x64 | strings | O(N²) | AC | 0.062 s | 384 KB | 11303717 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1149_strings_optimized.cpp](1149_strings_optimized.cpp) | G++ 13.2 x64 | strings | O(N²) | AC | 0.015 s | 128 KB | 11303572 |
| [1149_strings_optimized.java](1149_strings_optimized.java) | Java 1.8 | strings | O(N²) | AC | 0.046 s | 372 KB | 11303716 |
