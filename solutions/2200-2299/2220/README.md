# 2220. Average of 1 / gcd over all pairs up to N

[Timus 2220](https://acm.timus.ru/problem.aspx?space=1&num=2220) · difficulty 685 · number_theory

Original problem by Vadim Barinov, from the ICPC Ural Regional Contest qualifier 2025.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

Find the average of 1 / gcd(i, j) over all pairs 1 ≤ i ≤ j ≤ N, modulo
10⁹ + 7. The limits are 1.5 seconds and 512 MB.

## Input

One line contains integer N,1≤N≤10000000. P=1000000007 is prime. Include each UNORDERED pair with repetition1≤i≤j≤N exactly once, including every diagonal pair; there are Q=N(N+1)/2 pairs.

## Output

Let the exact rational average in lowest terms be a/b. Print the unique integer x with0≤x<P and b·x≡a (mod P), not a decimal approximation or the numerator/denominator text. All gcd values are below P, and Q=N(N+1)/2 is nonzero modulo P because N,N+1<P and2 is invertible. Thus every required denominator is invertible.

## Checking

The manifest uses exact: run_tests.py compares complete output strings after rstrip() on both sides. Only trailing whitespace is ignored; leading spaces, leading zeroes, plus signs, fractions, decimals and extra tokens are not normalized. Print the canonical residue as one integer.

## Examples

### Example 1

Input:

```
6
```

Output:

```
927777785
```

### Example 2

Input:

```
11
```

Output:

```
86320457
```

### Example 3

Input:

```
13
```

Output:

```
629314982
```

## Solution

Group the pairs by their gcd d. Writing i = da and j = db, the pairs
with gcd d are the coprime pairs a ≤ b ≤ ⌊N / d⌋, and there are
Φ(⌊N / d⌋) of them, where Φ(m) = φ(1) + … + φ(m). So the sum is

Σ over d of Φ(⌊N / d⌋) / d,

which is divided by the N(N + 1) / 2 pairs at the end.

⌊N / d⌋ takes O(√N) distinct values, and on each block of d with the
same quotient the sum needs Φ of that quotient times the difference of
harmonic numbers H(right) − H(left − 1) modulo the prime.

- Φ at all quotients comes from a sieve of φ up to a bound and, above
  it, the identity Φ(x) = x(x + 1) / 2 − Σ over d ≥ 2 of Φ(⌊x / d⌋),
  again grouped by quotients, smaller arguments first.
- The harmonic numbers would need an inverse for every d up to 10⁷. The
  solution instead keeps F = d! and W = d! · H(d), updated by
  W ← W · d + F and F ← F · d, and takes one inverse of F per block.
  The Python version folds eight consecutive steps into one using the
  product of the eight factors and its derivative.

The ACTUAL cutoff in every source is L=min(N,100000), and C=floor(N/(L+1)). The small array has L+1 entries; the large array has C+1, indexed by d for x=floor(N/d)>L. Its descending d order computes increasing x. Any nested quotient floor(floor(N/d)/k)=floor(N/(d·k)) is another quotient of N; when it exceeds L it is smaller than x, so its large entry is already available. There are at most99 large entries for the stated N, not a recursive cache of all integers up to N.

The sieve costs O(L log log(L+2)) and its prefix pass O(L). Each large argument x=floor(N/d) has O(√x) quotient blocks; summing for1≤d≤C gives O(√N·√C)=O(N/√(L+1)) when C>0, and zero large-argument work when C=0. Harmonic updates cover all N factors once. There are O(√N) harmonic blocks, each doing modular exponentiation in O(log P), plus the final inverse. Thus complete unit-cost time is O(I+N+L log log(L+2)+N/√(L+1)+√N log P), where I counts input bytes. A fixed cutoff does not justify the old standalone O(N^(3/4)) claim. Array storage is O(L+C+1) words; Python and Rust additionally retain full input bytes/String, O(I+L+C+1), while C++/Go/Java use bounded input readers. All five basic implementations remain.

Basic sources store exact totient prefix sums in signed64-bit native values or Python integers; Φ(x)≤x(x+1)/2≤50000005000000. Optimized Go/Rust keep small prefixes as uint32/u32 RESIDUES modulo P and large prefixes as normalized signed64-bit residues. The large recurrence is evaluated in signed64 bits and then reduced to a canonical residue. Its total subtraction is at most(x-1)(P-1)<10^16, safely within that type. In this particular recurrence every stored residue is no larger than its exact nonnegative Φ value, so partial subtractions cannot make the exact triangular starting total negative; the extra positive-remainder normalization is defensive. Products of two residues and sums of two such products are below2(P-1)^2<2^63. They never store an exact totient prefix in signed32 bits.

Our three examples use N=6,11,13, derived by literally summing Fraction(1,gcd(i,j)) over all i≤j and dividing by Q. They use different input data from the original examples.

## Optimized solutions

Go and Rust optimized sources group FOUR harmonic updates, whereas their basic sources update one factor at a time. For block product R(t)=∏(t+j), R′/R=Σ1/(t+j), so (F,W) becomes (F·R,W·R+F·R′) modulo P, using the OLD F for W. Remainders shorter than the group size are processed singly and no group crosses the current equal-quotient block. Both also replace exact signed64-bit small prefixes with32-bit residues. The total number of factors is still N.

BOTH Python sources already group EIGHT factors and use the IDENTICAL totient_sums arrays and increasing large-argument order. With x=i(i+7), paired products are x,x+6,x+10,x+12; their derivative uses dx/di=2i+7. This shared algebra is not the optimization difference. The basic file forms these degree-eight integer products without intermediate reductions, so Python allocates larger arbitrary-precision intermediates. The optimized file reduces x, outer, inner, product and the derivative stages modulo P before multiplying again. Differentiation is algebraic before modular evaluation; it is not differentiating the discontinuous integer remainder operation. The added modulus operations trade against smaller integers under PyPy. Raw x≤N(N+7), and even the two-term derivative before reduction is bounded by(4P+24)(P-1)<2^63; subsequent two-residue sums are below2(P-1)^2. Basic eight-factor expressions can instead grow to a few hundred bits under this bounded domain. The time formula treats bounded integer arithmetic as unit cost; it is not an arbitrary-precision bit-complexity theorem for larger N.

All eight source bytes, comments and paired observations remain unchanged: Go basic#11322081 0.078s/1908KB versus optimized#11317204 0.046s/1504KB; PyPy basic#11322169 1.328s/5096KB versus optimized#11317253 0.343s/4016KB; Rust basic#11321807 0.062s/1000KB versus optimized#11322387 0.046s/612KB. Saved measurements are not a portable speed ratio, and both Python files keep their actual accepted PyPy3.10 interpreter.

## Language notes

All versions follow the shared [rating criteria](../../RATING_CRITERIA.md): ordinary top10 OR top15%, shared ties/rounded-up percentages; EXACT-compiler1–10 rivals replace ranks with first/second/third reference,15% with at least one displayed timer tick. Our memory<1024KB is excluded; otherwise BOTH metrics apply. Exclude our author and foreign times<0.015s before selecting cohorts; floor only our faster times. No first-place,30%-gain or absent-rival admission shortcut.

C++1196KB passes BOTH time1/41/memory1/41. Java has TWO exact1.8 rivals, SECOND#11171998:limits1.70660s/184924.60KB; basic0.421s/1252KB passes BOTH. PyPy has ONE exact3.10 reference#11206387:limits0.96945s/139881.40KB; basic1.328s/5096KB fails time, optimized0.343s/4016KB passes BOTH. Rust has ONE exact1.75 reference#11247180:time limit0.53820s; basic1000KB and optimized612KB pass TIME only. A qualifying basic file needs no duplicate.

Go has ZERO eligible foreign submissions across ALL versions in the complete family cache; numerical rank remains UNKNOWN. Selected unchanged optimized Go#11317204 has an independent individual qualitative revalidation against unchanged C++#11321803 under the complete current contract. The earlier model-assisted batch record is preserved verbatim as historical evidence. The existing Go star remains as UNKNOWN, not a known failure or invented place. C++/Java use ordinary bounded readers (Java BufferedInputStream default8192 bytes), Go bufio.Reader/fmt.Fscan; Rust/Python retain their short full input. Native powers use iterative binary exponentiation, Python pow(...,P-2,P).

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|---|
| [2220_number_theory.cpp](2220_number_theory.cpp) | G++ 13.2 x64 | number_theory | O(I+N+L log log(L+2)+N/√(L+1)+√N log P) | AC | 0.046 s | 1196 KB | 11321803 |
| [2220_number_theory.go](2220_number_theory.go) | Go 1.14 x64 | number_theory | O(I+N+L log log(L+2)+N/√(L+1)+√N log P) | AC | 0.078 s | 1908 KB | 11322081 |
| [2220_number_theory.java](2220_number_theory.java) | Java 1.8 | number_theory | O(I+N+L log log(L+2)+N/√(L+1)+√N log P) | AC | 0.421 s | 1252 KB | 11318205 |
| [2220_number_theory.py](2220_number_theory.py) | PyPy 3.10 x64 | number_theory | O(I+N+L log log(L+2)+N/√(L+1)+√N log P) | AC | 1.328 s | 5096 KB | 11322169 |
| [2220_number_theory.rs](2220_number_theory.rs) | Rust 1.75 x64 | number_theory | O(I+N+L log log(L+2)+N/√(L+1)+√N log P) | AC | 0.062 s | 1000 KB | 11321807 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|---|
| [2220_number_theory_optimized.go](2220_number_theory_optimized.go) \* | Go 1.14 x64 | number_theory | O(I+N+L log log(L+2)+N/√(L+1)+√N log P) | AC | 0.046 s | 1504 KB | 11317204 |
| [2220_number_theory_optimized.py](2220_number_theory_optimized.py) | PyPy 3.10 x64 | number_theory | O(I+N+L log log(L+2)+N/√(L+1)+√N log P) | AC | 0.343 s | 4016 KB | 11317253 |
| [2220_number_theory_optimized.rs](2220_number_theory_optimized.rs) | Rust 1.75 x64 | number_theory | O(I+N+L log log(L+2)+N/√(L+1)+√N log P) | AC | 0.046 s | 612 KB | 11322387 |

\* The saved rating has no comparable Go submissions from other authors.
