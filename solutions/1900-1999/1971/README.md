# 1971. Classifying a Dynamic Product Without Overflow

[Timus 1971](https://acm.timus.ru/problem.aspx?space=1&num=1971) · difficulty 674 · number_theory

Original problem by Denis Dublennykh, from the Ural Sport Programming Championship 2013.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

**Current source verification.** The current solution tables below now use source-verified Accepted receipts for the revised files. Earlier review notes mentioning pending submissions or historical table pairs describe the checkpoint before resubmission; those pending-Accepted statements are superseded by this verification. Time and memory in each current row come from its single listed submission. Separate simple versions are retained for clarity and are not optimization targets.

## Task

A frame of width W and height H costs W·H operations before optional
effects. Each enabled named option multiplies that cost by its integer
factor k. Hardware performs p operations per second, so the frame rate
is p divided by the resulting frame cost. All options start enabled.
After each option switch or resolution change, classify the frame rate.

Print Slideshow below 10 FPS, Perfect at 60 FPS or above, and So-so
otherwise. Report the initial state too. Limits: 2 seconds, 64 MB.

## Input

n, 0≤n≤100000, followed by n lines containing an option name and factor
2≤k≤100. Names consist of 1…10 lowercase Latin letters. Then W,H,p with
320≤W≤2560, 200≤H≤1600, 1≤p≤10⁹. Next is m, 1≤m≤100000, followed by m
commands: On s, Off s, or Resolution w h with the same dimension bounds.
On always names a disabled option, Off an enabled one. Hardware power p
never changes.

## Output

m+1 lines: initial classification and one after each command, using
exactly Slideshow, So-so or Perfect. Equality at 10 belongs to So-so;
equality at 60 belongs to Perfect.

## Checking

Outputs are compared token by token.

## Examples

```
2
bloom 2
shadows 7
400 250 60000000
6
Off shadows
Resolution 2560 1600
Off bloom
On shadows
Resolution 400 250
On bloom
```

```
So-so
Perfect
Slideshow
So-so
Slideshow
Perfect
So-so
```

## Solution

### Keep an exact factorization, not the entire product

There are only 25 primes at most 100. Precompute the factorization of
every allowed factor. For each prime q, maintain the total exponent E[q]
over enabled options. Turning an option on adds its factorization; turning
it off subtracts it. A resolution change leaves all exponents untouched.
The map from option names to factors is permanent.

These exponents stay exact even when the product is enormous. Capping
the stored product would lose information needed when many options are
later disabled; floating logarithms can misclassify exact FPS boundaries.

### Evaluate only as far as the lower threshold

Let A=W·H and L=floor(p/(10A)). If L=0, even the empty product gives
less than 10 FPS, so output Slideshow. Otherwise start a temporary
product Q=1 and expand the stored prime powers. Before multiplying by q,
check Q>floor(L/q). If true, the actual option product is greater than L,
so output Slideshow immediately. Otherwise multiply and continue.

This early exit changes no stored exponent. If all prime powers were
consumed, Q is the exact option product and FPS is at least 10. Output
Perfect precisely when Q≤floor(p/(60A)); otherwise output So-so.

Since A≥64000 and p≤10⁹, L≤1562. Each successful multiplication is by
at least two, so there are at most ten successful multiplications and
one failing attempt, regardless of how large E[q] is. Scanning the 25
prime counters is also constant work. Huge exponent values never cause
long inner loops.

### Correctness and bounds

Prime exponents represent exactly the product of enabled options at the
start. Adding or subtracting an option preserves this invariant, while
resolution changes do not affect it. During a query Q is a prefix of
that factorization. A failed bound test proves the complete product is
greater than L, exactly the condition p<10A·product. If no test fails,
the full product was computed exactly; comparison with floor(p/(60A))
is exactly the upper FPS test. Thus all three categories, including both
equalities, are correct after every update.

The largest exponent is at most 600000, 60A≤245760000, and the temporary
product never exceeds 1562. All arithmetic except encoded names fits
signed 32 bits. With the fixed factor bound and expected constant-time
hash lookup, total time is `O(n+m)`. Space is `O(n+m)` including buffered
input/output, or `O(n)` for the maintained state itself.

In the own example, the initial product is 2·7=14 at 400×250, giving So-so. Disabling shadows leaves product 2 and gives Perfect. Enlarging to 2560×1600 gives Slideshow; disabling bloom leaves product 1 and gives So-so. Enabling shadows again gives Slideshow. Returning to 400×250 gives Perfect, and reenabling bloom restores the initial So-so.

Print m+1 answers. Preserve the exact exponent counts even after early
classification; queries must not subtract factors from the stored state.
Never divide a previously capped product on Off. Handle n=0 as product
one, and use integer inequalities at 10 and 60. A resolution change
keeps p fixed. Read long inputs without building millions of temporary
tokens, and retain distinct names even when one is a prefix of another.

## Language notes

These notes describe the simple prime-exponent implementations; the optimized programs below maintain direct factor counts.

Python reads lines and stores byte-string keys. C++ and Go use buffered
streams; Rust keeps one input string and borrows name slices from it.
Java uses a byte buffer and encodes names as base-27 digits 1…26 in a
long: lengths at most ten fit, and nonzero digits preserve prefixes.
Java scans the 25 primes on updates; other versions store sparse factors.

## Optimized solutions

The distinct optimized programs replace prime-exponent updates and repeated bounded reconstruction during classification with 101 counters for the factors 2…100 and a maintained product. This reduces fixed per-command work, not the O(n+m) expected asymptotic bound. Eleven enabled factors already cost at least 2¹¹·320·200 operations per frame, so even p=10⁹ cannot reach 10 FPS. The exact counters are retained when the visible product is unusable; dividing a truncated product is never valid.

Python keeps an exact product only with at most ten enabled options, so it is at most 100¹⁰=10²⁰ and uses Python's exact integers. Crossing from eleven to ten triggers reconstruction from the counts; a presence bitmask visits only factors with nonzero multiplicity. At larger counts classification returns Slideshow without using the stale product. Unlike the simple Python answer list and final join, the optimized program writes short byte answers through buffered stdout and does not retain O(m) answers. Both Python versions already read by line; no new streaming-input benefit is claimed for Python.

Go and Rust cap the maintained product at floor(10⁹/(10·320·200))+1=1563. Multiplication before capping is at most 1563·100=156300. On removing a factor, divide only an exact product; a capped product is rebuilt only when at most ten options remain, scanning the fixed 101 counts and at most ten multipliers. Their maps store injective base-27 encoded names as 64-bit keys and factors as bytes, rather than retaining string keys. Nonzero digits preserve different name lengths. Go already buffers input/output in the base; its optimized version specializes token decoding and compact map entries. Rust additionally replaces the base's retained input String and complete answer String with a reusable input line and BufWriter.

The maintained state is O(n) plus fixed counters and I/O buffers, under the bounded token widths. More generally, reading L bytes adds O(L) time and line-based programs retain the longest line buffer. These changes can reduce constants and retained storage. The paired runs below are individual measurements, not a guarantee that any single change causes the entire timing difference.

Keep counts of active options by their multiplier. With more than ten active options, even the minimum possible cost yields Slideshow. On crossing back into the small range, restore the product from the counts; subsequent changes can multiply or divide it directly while it is exact.

Python submission 11318058 took 0.296 s and used 12456 KB. The simple version took 0.343 s and used 15812 KB.

Go submission 11318061 took 0.078 s and used 2824 KB. The simple version took 0.312 s and used 12816 KB.

With a fixed cap on the product, reaching the cap means Slideshow even on the strongest hardware at the smallest resolution. On removal, divide by the multiplier while the product is exact. If it reached the cap, rebuild it from the counts when at most ten options remain.

Rust submission 11318063 took 0.046 s and used 2436 KB. The simple version took 0.078 s and used 10176 KB.

**Timus submissions for the simple versions**

G++ 13.2 x64 №11321877 · Java 1.8 №11321942 · Python 3.12 x64 №11321941 · Go 1.14 x64 №11322079 · Rust 1.75 x64 №11322080.

The following measurement pairs are historical for the source bytes before the numeric-parser corrections: simple Go #11322079 (0.312 s / 12816 KB), optimized Go #11318061 (0.078 s / 2824 KB), Java #11321942 (0.171 s / 14264 KB), and optimized Rust #11318063 (0.046 s / 2436 KB). Their current files need fresh exact-source Accepted evidence. Simple Go keeps ordinary text input but converts numbers with strconv.Atoi; the other three parsers now consume optional +. Regressions case_066 and case_067 cover explicit positive signs and a leading-zero decimal command count. Product algorithms, simple versions and substantive comments remain.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|---|
| [1971_number_theory.cpp](1971_number_theory.cpp) | G++ 13.2 x64 | number_theory | O(n+m) | AC | 0.093 s | 7196 KB | 11321877 |
| [1971_number_theory.go](1971_number_theory.go) | Go 1.14 x64 | number_theory | O(n+m) | AC | 0.359 s | 12740 KB | 11333439 |
| [1971_number_theory.java](1971_number_theory.java) | Java 1.8 | number_theory | O(n+m) | AC | 0.171 s | 14272 KB | 11333942 |
| [1971_number_theory.py](1971_number_theory.py) | Python 3.12 x64 | number_theory | O(n+m) | AC | 0.343 s | 15812 KB | 11321941 |
| [1971_number_theory.rs](1971_number_theory.rs) | Rust 1.75 x64 | number_theory | O(n+m) | AC | 0.078 s | 10176 KB | 11322080 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|---|
| [1971_number_theory_optimized.py](1971_number_theory_optimized.py) | Python 3.12 x64 | number_theory | O(n+m) | AC | 0.296 s | 12456 KB | 11318058 |
| [1971_number_theory_optimized.go](1971_number_theory_optimized.go) | Go 1.14 x64 | number_theory | O(n+m) | AC | 0.046 s | 2832 KB | 11333448 |
| [1971_number_theory_optimized.rs](1971_number_theory_optimized.rs) \* | Rust 1.75 x64 | number_theory | O(n+m) | AC | 0.015 s | 2416 KB | 11333964 |

\* Rust has no rival submissions even after the compiler fallback, so its numeric rating is unknown, not a measured failure. Its existing source-bound qualitative approval covers the old optimized source. Because the current parser bytes changed, that approval is held until fresh exact-source Accepted evidence and binding review. The existing star is retained.
