# 1214. Undoing a strange procedure

[Timus 1214](https://acm.timus.ru/problem.aspx?space=1&num=1214) · difficulty 103 · math

Original problem by Anatoly Uglov, from the USU Open Collegiate Programming Contest, October 2002, Junior Session.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

A procedure takes two integers `x` and `y`. If both are positive, it runs
`x + y` times a loop body that sets `y ← x² + y`, then `x ← x² + y`, then
`y ← ⌊√(x − y)⌋`, then subtracts `y` from `x` `2y` times; at the end it
prints `x` and `y`. Given what it printed, both from `−32000` to `32000`,
recover the input. No variable ever overflows.

Time limit: 1 second. Memory limit: 64 MB.

## Input

One line containing the two printed integers `x` and `y`.

## Output

The input `x` and `y`.

## Checking

Repository tests compare the output tokens exactly; whitespace between tokens is insignificant.

## Examples

### Example 1

Input:

```
4 7
```

Output:

```
7 4
```

## Solution

Follow one turn of the loop from `(x, y)`. First `y` becomes `x² + y`,
then `x` becomes `2x² + y`. Their difference is `x²`, so the new `y` is
`x`. Subtracting it `2x` times takes `2x²` from `2x² + y` and leaves
`y`. So each turn just swaps the two numbers, and the sum `x + y`, which
fixes the number of turns, stays the same. After `x + y` turns the
numbers are swapped exactly when the sum is odd.

So the procedure swaps its input when both numbers are positive and
their sum is odd, and changes nothing otherwise. That is its own inverse:
apply the same rule to the printed pair. `O(1)`.

Pitfalls:

- with a zero or negative number the loop does not run at all, so such a
  pair is printed unchanged;
- the sum, not the numbers themselves, decides the parity.

Running the procedure on every pair from `−3` to `15` and undoing the
result gave back the original pair each time.

## Optimized solutions

optimized Java implementation. Keep the same involution: swap exactly when both signed inputs are positive and have opposite parity. Values stay within ±32000, so int magnitudes are safe. Read through a 64-byte buffer; serialize y then x backwards into a 32-byte answer buffer, including signs, space and newline. This removes the general long formatter and separate digit array. Write and flush the complete answer before System.exit(0). Constant arithmetic/state for this bounded input. The teaching implementation remains.

Python keeps the same involution: swap only if both values are positive and their sum is odd. It parses bytes, tests parity directly, flushes stdout and calls os._exit(0). Arithmetic work is constant for the two bounded integers. The qualifying CPython base and distinct PyPy alternative remain; measurements from different interpreters do not isolate an implementation cause.

optimized Rust implementation. Keep the same involution: swap the two values exactly when both are positive and their sum is odd. Zero or a negative value bypasses the swap. The printed values are bounded by 32000 in absolute value, so the sum is safe in i64. Time and arithmetic state O(1). Read just two signed integers, avoiding the decoded line and parsed-value vector. The mathematical transformation is unchanged. The Rust variant reads and writes through the C runtime, without retaining a decoded input String or building a formatted output String. The simple Accepted source is preserved.

The entries below use the shared [rating criteria](../../RATING_CRITERIA.md) and exact-source Accepted evidence. Earlier performance discussions describe historical runs and snapshots, not a separate current admission rule. Meaningful simple versions and earlier distinct implementations remain available.

optimized Go implementation. Keep the archived algorithm and its boundary rules. Replace fmt scanning and printing with decimal/token conversion and a reused output buffer. Input is read into a byte buffer, trading full-input storage for less general-purpose I/O overhead.

Go reads the complete input into a byte buffer and converts the two signed integer tokens with strconv.Atoi. It preserves the same involution and builds the answer with strconv.AppendInt in a reusable output buffer. The generic floating-point conversion helpers are not used by this task.

## Language notes

Use the shared [rating criteria](../../RATING_CRITERIA.md). The tables select complete source-matched measurements. Each language needs one qualifying implementation; meaningful teaching versions and distinct optional alternatives remain available. A memory reduction alone does not establish a speedup.

The source revisions discussed above have now received their own Accepted results. The solution tables list the final source-matched submission IDs and paired time/memory measurements; earlier observations describe previous revisions. All meaningful simple implementations remain available.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|------------|
| [1214_math.cpp](1214_math.cpp) | G++ 13.2 x64 | math | O(1) | AC | 0.015 s | 128 KB | 11283656 |
| [1214_math.go](1214_math.go) | Go 1.14 x64 | math | O(1) | AC | 0.015 s | 1068 KB | 11283657 |
| [1214_math.java](1214_math.java) | Java 1.8 | math | O(1) | AC | 0.125 s | 1584 KB | 11283659 |
| [1214_math.py](1214_math.py) | Python 3.12 x64 | math | O(1) | AC | 0.078 s | 444 KB | 11283658 |
| [1214_math.rs](1214_math.rs) | Rust 1.75 x64 | math | O(1) | AC | 0.046 s | 212 KB | 11283660 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|------------|
| [1214_math_optimized.java](1214_math_optimized.java) | Java 1.8 | math | O(1) bounded arithmetic and storage | AC | 0.093 s | 476 KB | 11335996 |
| [1214_math_optimized.py](1214_math_optimized.py) \* | PyPy 3.10 x64 | math | O(1) | AC | 0.125 s | 204 KB | 11324914 |
| [1214_math_optimized.rs](1214_math_optimized.rs) | Rust 1.75 x64 | math | O(1) | AC | 0.046 s | 60 KB | 11324868 |
| [1214_math_optimized.go](1214_math_optimized.go) | Go 1.14 x64 | math | O(1) | AC | 0.046 s | 936 KB | 11330996 |

\* Accepted; the rating target under [RATING_CRITERIA.md](../../RATING_CRITERIA.md) is not yet met. This version may be optimized further.
