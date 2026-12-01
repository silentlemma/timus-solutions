# 1760. Infernal Work

[Timus 1760](https://acm.timus.ru/problem.aspx?space=1&num=1760) · difficulty 681 · math

Original problem by Alexander Ipatov, from the XI USU Open Personal Contest, March 13, 2010.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

n items are written down in the same order in two notebooks, a per
page in the first and b per page in the second. Count the pairs of
items that are on one page of the first notebook but on different pages
of the second.

Time limit: 2.0 seconds. Memory limit: 64 MB.

## Input

a, b and n (1 ≤ a, b ≤ n ≤ 25 000 000).

## Output

The number of such pairs.

## Checking

Exact token comparison: print the single integer number of unordered pairs. Surrounding whitespace is ignored; signs, leading zeroes, fractions, wrong values or extra/missing tokens fail when they differ from the canonical expected token. No numerical tolerance applies.

## Examples

### Example 1

Input:

```
5 3 12
```

Output:

```
13
```

### Example 2

Input:

```
3 6 13
```

Output:

```
0
```

## Solution

The answer is the pairs on one page of the first notebook, n div a
full pages of C(a, 2) pairs plus C(n mod a, 2), minus the pairs on one
page of both. The page breaks of both notebooks cut the row into
pieces, and the pairs on one page of both are the sum of C(len, 2) over
the pieces.

That sum is taken page by page over the notebook with the larger pages:
each such page is cut by the smaller pages into a head, some whole
small pages and a tail, which costs O(1) per large page. Both page
breaks repeat every L = lcm(a, b) items, so when L ≤ n the sum over one
period is multiplied by n div L and the rest added. Either way at most
about √n large pages are walked: if L ≤ n there are L / max(a, b) =
min(a, b) / gcd(a, b) of them per period, at most √L, and if L > n then
max(a, b) > √n. So the work is `O(√n)`.

Our first example has 21 pairs within first-notebook pages. The joint pieces have lengths 3,2,1,3,1,2, contributing 8 shared pairs: answer 13. In the second, every first-notebook page fits inside a second-notebook page, so the answer is zero.

Pitfalls:

- the answer reaches about 3·10¹⁴, beyond 32 bits;
- walking all n items is too slow in some languages, and walking every
  page of the smaller size is too slow when it is tiny;
- lcm(a, b) can reach 6·10¹⁴, so it is computed as a / gcd · b in 64
  bits.

Independent pair enumeration checks all a,b≤n≤32. A separate per-position count verifies current fixtures and additional large inputs; extracted Rust arithmetic is also tested with overflow checks enabled. All stored sources pass the complete fixture suite. These local checks are separate from judge timings.

## Optimized solutions

Let P(p)=floor(n/p)·C(p,2)+C(n mod p,2), s=min(a,b), L=max(a,b), g=gcd(L,s), c=s/g and T=L·c. Cutting a small page at offset r removes r(s−r) pairs; thus answer=P(a)−P(s)+loss. Because L≥s, each small page contains at most one interior large-page cut. Over a full period the nonzero offsets are g,2g,…,(c−1)g in some order, giving loss g²·c(c−1)(c+1)/6. Java/Go multiply by floor(n/T), then scan cuts in n mod T. The last cut contributes r·min(s−r, remaining items), correctly truncating a partial last page. If L is divisible by s, there is no loss. Full-period arithmetic is evaluated only when T≤n: this guard also keeps the 64-bit product bounded. The remaining loop has O(√n) cuts by the same period/large-page argument as the base, plus logarithmic gcd work.

Rust avoids the residual scan. Let K=floor((n−1)/L), t=L mod s and qᵢ=floor(t·i/s) for 0≤i<K. The residues rᵢ=t·i−s·qᵢ cover all cuts except the last, with i=0 contributing zero. Obtain three moments M(N,m,A,B)=(S,W,Q)=Σ(qᵢ, i·qᵢ, qᵢ²), qᵢ=floor((A·i+B)/m), i=0..N−1. Write I=N(N−1)/2 and J=N(N−1)(2N−1)/6. Then use:

I=K(K−1)/2; J=K(K−1)(2K−1)/6; M(K,s,t,0)=(S,W,Q).

R=t·I−s·S; R₂=t²·J−2·t·s·W+s²·Q.

δ=0 (K=0); δ=r·min(s−r,n−K·L), r=(K·L) mod s (K>0).

loss=s·R−R₂+δ.

answer = P(a) − P(s) + loss.

To compute M, first remove u=floor(A/m), v=floor(B/m), leaving α=A mod m, β=B mod m. For the reduced quotients, H=floor((α(N−1)+β)/m). If N=0 all moments are zero; if H=0 the reduced moments are zero, avoiding division by α=0. Otherwise the first index whose quotient is at least j+1 is ceil((m(j+1)−β)/α). Their three moments are (X,Y,Z)=M(H,α,m,m+α−1−β). Counting these horizontal layers gives reduced S=H·N−X, W=H·I−(Z−X)/2 and Q=N·H²−2Y−X. Restore the removed linear part: S′=S+uI+vN, W′=W+uJ+vI, Q′=Q+2(uW+vS+uvI)+u²J+v²N. Here W,S on the right are the reduced values. Each recursive denominator becomes a nonzero remainder, so Euclidean descent gives O(log min(a,b)) time and stack space; no page/cut loop remains. Rust uses signed128-bit intermediates before converting the nonnegative answer to u64.

## Language notes

All base versions implement the same O(√n) large-page intersection scan plus gcd. C++/Java/base Rust have a logarithmic recursive gcd stack; Go uses iterative gcd. Python reads one full line and base Rust the whole input: add O(I) physical-input storage. Other than gcd/input, base state is O(1). Java compact replaces Scanner with BufferedInputStream; Go compact has fixed64-byte input/24-byte output and handles interrupted calls/short writes. Rust compact has128-byte input/24-byte output, C entry and direct CRT/POSIX I/O plus logarithmic moment recursion. The output is at most15digits+newline because C(25000000,2)=312499987500000. Base/periodic arithmetic uses64bits; lcm≤625000000000000. The periodic numerator is evaluated only for T≤n, where g²c³≤s·n≤n², so its products fit64bits. Do not compute the full-period cubic unconditionally.

Current paired Accepted: Java compact #11318053 0.109s/404KB versus base #11321939 0.156s/1572KB; Go #11321947 0.015s/288KB versus #11322287 0.031s/1132KB; Rust #11323414 0.046s/60KB versus #11321938 0.046s/212KB. These are observations, not universal speedups.

Use shared [criteria](../../RATING_CRITERIA.md), top10 OR top15%, time alone below1024KB, sparse exact-compiler reference for1–10rivals and the larger relative/one-tick allowance; exclude foreign times below0.015s. Cache: C++28rivals,base112KB time1/29 passes. Java6exact rivals,third#6874479(0.265s/832KB) yields0.30475s/956.80KB:base passes time but fails memory,compact404KB passes time alone. CPython has0exact rivals but4currentPyPy entries, so normal family ranking applies:base552KB time1/5 passes. Rust0current falls back to1Rust1.45:both base/compact pass time1/2. Go has0foreign even after fallback; individual qualitative approval of exact compact source versus Accepted C++ verifies the periodic identity, guarded products and bounded scan/storage. No numeric Go rank is invented; its obsolete failure star is removed. Bases remain; qualifying bases need no duplicated fast file.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|---|
| [1760_math.cpp](1760_math.cpp) | G++ 13.2 x64 | math | O(sqrt(n)) | AC | 0.015 s | 112 KB | 11321937 |
| [1760_math.go](1760_math.go) | Go 1.14 x64 | math | O(sqrt(n)) | AC | 0.031 s | 1132 KB | 11322287 |
| [1760_math.java](1760_math.java) | Java 1.8 | math | O(sqrt(n)) | AC | 0.156 s | 1572 KB | 11321939 |
| [1760_math.py](1760_math.py) | Python 3.12 x64 | math | O(sqrt(n)) | AC | 0.093 s | 552 KB | 11321885 |
| [1760_math.rs](1760_math.rs) | Rust 1.75 x64 | math | O(sqrt(n)) | AC | 0.046 s | 212 KB | 11321938 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|---|
| [1760_math_optimized.java](1760_math_optimized.java) | Java 1.8 | math | O(sqrt(n)) | AC | 0.109 s | 404 KB | 11318053 |
| [1760_math_optimized.go](1760_math_optimized.go) | Go 1.14 x64 | math | O(sqrt(n)) | AC | 0.015 s | 288 KB | 11321947 |
| [1760_number_theory_math.rs](1760_number_theory_math.rs) | Rust 1.75 x64 | number_theory, math | O(log n) | AC | 0.046 s | 60 KB | 11323414 |
