# 1192. How far a bouncing ball travels in a dream

[Timus 1192](https://acm.timus.ru/problem.aspx?space=1&num=1192) · difficulty 110 · math

Original problem by Igor Goldberg, from the Fifth Team Programming Championship for Schoolchildren, March 2, 2002.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

A ball is thrown from an endless flat floor at `a` degrees to the
horizon with speed `V` m/s, under gravity `10` m/s² and without air. It
bounces off the floor at the same angle, losing kinetic energy by a
factor `K > 1` at every bounce, and pi is taken as `3.1415926535`. Find
how far from the start the ball can get, to two decimals.

Time limit: 1 second. Memory limit: 64 MB.

## Input

Three space-separated numbers: integers `V` (`0 ≤ V ≤ 500000`) and
`a` (`0 ≤ a ≤ 90`), and a real number `K > 1`.

## Output

The distance in metres, rounded to two decimals.

## Checking

Tests compare output tokens exactly, ignoring whitespace between tokens. There is no numeric tolerance: the result must be the correctly rounded decimal with two fractional digits. Stored answers, including corrected fixture 03, are independently certified by rational Taylor bounds. `python tests/gen.py oracle` reads one throw from stdin and reproduces this independent calculation; ordinary generator modes remain available.

## Examples

### Example 1

Input:

```
5 15 2.50
```

Output:

```
2.08
```

## Solution

One flight covers `V² sin(a*pi/90)/10`. A bounce divides the kinetic energy, and therefore the squared speed, by K, preserving the angle. Summing the geometric series with ratio 1/K gives

`L = V² sin(a*pi/90) * K / (10*(K-1))`.

The formula is simple, but binary64 cannot guarantee hundredths over the stated domain: K has no precision bound and may be arbitrarily close to one. Parse its decimal/scientific token exactly, retain the supplied `pi=3.1415926535`, and use arbitrary nonnegative integers. Zero speed or angle returns `0.00` immediately. Do not special-case 90 degrees: with the supplied pi its sine is small and positive.

Start with scale S=10^32. Compute integer lower/upper bounds on S*sin(theta), where theta=a*31415926535/900000000000. Taylor terms use the exact recurrence `t[j+1]=t[j]*theta²/((2j+2)(2j+3))` with alternating signs. Round every integer division outward. After the second term, magnitudes decrease; once the next upper term is at most one scaled unit, an extra unit encloses the remaining alternating tail. Positive and negative sums are bounded separately.

Likewise enclose `S*K/(K-1)` by floor and ceiling of an exact rational division. Subtract one before any rounding. For a huge positive exponent, K>=100S implies the scaled factor lies between S and S+1; no enormous power of ten must be expanded. Exponent parsing saturates only beyond the range needed to prove this bound, preserving ordinary and near-one scientific inputs.

Multiply the nonnegative bounds to enclose the distance in cents. If both endpoints round to the same integer using exact half-up rounding, that integer is the answer. Otherwise double the decimal precision and recompute. Every returned answer is certified by containment, rather than an epsilon or a guessed fixed precision.

The bounds converge as precision grows. For nonzero inputs the answer is a nonzero rational multiple of sin(nonzero rational), hence transcendental and never an exact rational half-cent. This standard consequence of Hermite–Lindemann explains termination without an arbitrary precision cap; zero cases are handled separately.

Let k be input characters, h output digits, P the final decimal precision, R the number of precision attempts, T the largest Taylor-term count, and n=k+h+P+1. A conservative schoolbook upper bound is `O(k+h+R*(T+log(n+1))*n²)` time. Explicit digit state is O(n), plus integer-library workspace W(n); the custom C++/Rust/optimized-Go arithmetic also uses O(n) workspace. The tables abbreviate these bounds. This is not a constant-time/constant-space binary64 programme.

Regression cases include `500000 45 1.0001` -> `250025000000000.00`, `1 45 1.00000000000000001` -> `10000000000000000.10`, zero inputs, huge exponents and a 400-digit loss. Two K values straddling one rounding boundary differ in their 80th decimal digit. With the specified pi, `1 45 5` is strictly below the apparent 0.125 tie and rounds to `0.12`.

## Optimized solutions

All eight sources use the same certified mathematics; no binary64 fast path bypasses it. Meaningful simple versions remain: C++ uses ordinary streams, Go fmt scanning with math/big, Java Scanner, and Rust standard text input. Optimized Java builds tokens directly from System.in, and optimized Rust uses C-runtime getchar/puts. They preserve K as digits and use the same exact rounding.

Python uses arbitrary-size integers, simple Go uses math/big, and Java uses BigInteger. C++, Rust and optimized Go use a self-contained base-10^9 natural-number helper with schoolbook multiplication and exact long division. Single-limb division has a direct path. Each quotient limb is found by binary search, and the remainder invariant bounds it by the base. Products and carries fit unsigned 64 bits because each intermediate is below 10^18. No external arithmetic library is required for these custom implementations.

Optimized Go reads the input once with ioutil.ReadAll and bytes.Fields and writes a byte buffer through os.Stdout; it has no handwritten syscall-based I/O. The adaptive sine and retention bounds are unchanged. Its explicit input, output and arithmetic storage is O(n), already included in the bound above. Accepted #11331459 records 0.031 s and 984 KB, versus simple Go #11330998 at 0.031 s and 1212 KB: the selected runs tie in time and use 228 KB less memory (18.8%). The simple fmt/math/big implementation is preserved.

## Language notes

Python disables the decimal integer-conversion digit limit when that setting exists, so a long valid answer can be printed. Decimal/scientific K tokens support signs on the exponent, leading zeroes and uppercase E. Integer parsing avoids losing K-1; the fixed pi is represented as a rational, never replaced by a library pi constant.

Tests contain 30 cases. All eight programmes have their own source-matched Accepted evidence. Optimized Go also passed the 30 repository tests and 175 additional differential checks under Go 1.14.15 targeting Windows x64; independent rational reference checks and natural-arithmetic probes provide further evidence. Under the shared [rating criteria](../../RATING_CRITERIA.md), 984 KB is below 1024 KB, so the optimized Go result is assessed by time alone. Its cached exact-compiler reference comparison passes. Meaningful separate teaching versions need correctness, while each required language has a qualifying implementation.

## Solutions

The following measurements belong to the exact current source files after the precision repair. Each time/memory pair and submission ID comes from one Accepted run; the historical binary64 measurements are not used as evidence for these integer implementations.

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1192_math.cpp](1192_math.cpp) | G++ 13.2 x64 | math | O(R(T+log n)n²); O(n)+W(n) | AC | 0.015 s | 408 KB | 11331134 |
| [1192_math.go](1192_math.go) | Go 1.14 x64 | math | O(R(T+log n)n²); O(n)+W(n) | AC | 0.031 s | 1212 KB | 11330998 |
| [1192_math.java](1192_math.java) | Java 1.8 | math | O(R(T+log n)n²); O(n)+W(n) | AC | 0.109 s | 1744 KB | 11331038 |
| [1192_math.py](1192_math.py) | Python 3.12 x64 | math | O(R(T+log n)n²); O(n)+W(n) | AC | 0.078 s | 708 KB | 11331060 |
| [1192_math.rs](1192_math.rs) | Rust 1.75 x64 | math | O(R(T+log n)n²); O(n)+W(n) | AC | 0.062 s | 248 KB | 11331097 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1192_math_optimized.go](1192_math_optimized.go) | Go 1.14 x64 | math | O(R(T+log n)n²); O(n) | AC | 0.031 s | 984 KB | 11331459 |
| [1192_math_optimized.java](1192_math_optimized.java) | Java 1.8 | math | O(R(T+log n)n²); O(n)+W(n) | AC | 0.093 s | 844 KB | 11331040 |
| [1192_math_optimized.rs](1192_math_optimized.rs) | Rust 1.75 x64 | math | O(R(T+log n)n²); O(n)+W(n) | AC | 0.015 s | 128 KB | 11331098 |
