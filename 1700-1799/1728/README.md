# 1728. Curse on Team.GOV

[Timus 1728](https://acm.timus.ru/problem.aspx?space=1&num=1728) · difficulty 524 · implementation

Original problem by Eugene Kurpilyansky (idea by Mikhail Rubinchik), from the Ural Regional Team Programming Contest 2009.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

Time limit: 0.5 seconds. Memory limit: 64 MB.

Efremov and Kantorov pick a third member from a list of candidates. A
team's strength is the sum of its members' ratings. If the chosen team
has already played in some earlier tournament, Efremov stays away; if
the team without him has played too, it is disqualified. Choose the
candidate that gives the strongest team that plays, or report that
every choice is disqualified.

## Input

First integer n,1≤n≤100. Each of n historical lines gives integer size1..3 and that many distinct surnames, alphabetically ordered. Every surname is a nonempty case-sensitive string of1..50 uppercase/lowercase Latin letters. All historical lineups are distinct. Every lineup includes Kantorov; every triple also includes Efremov. Next come integer ratings re,rk in1..666, then integer m,1≤m≤100, followed by m surname/rating pairs (rating1..666). Candidate surnames are distinct and exclude Efremov and Kantorov; candidates may occur in historical lineups.

## Output

`Win` and a candidate giving the strongest team, or `Fail`. Any best
candidate is accepted.

## Checking

The semantic checker independently computes the strongest eligible candidate from the input; it does not read the expected output. Accept exactly the single token Fail if none survives; otherwise exactly Win and a candidate surname of maximum final strength. Case is significant. Arbitrary optimal ties and whitespace/newline layouts are accepted, extra/missing tokens fail, and no numerical tolerance applies. Our first example disqualifies Alba, gives Brin150+10=160 after withdrawal, and gives Cato/Dara100+10+60=170; either latter surname is valid. The second example disqualifies the sole candidate.

## Examples

### Example 1

Input:

```
4
3 Alba Efremov Kantorov
2 Alba Kantorov
3 Brin Efremov Kantorov
1 Kantorov
100 10
4
Alba 666
Brin 150
Cato 60
Dara 60
```

Output:

```
Win
Cato
```

### Example 2

Input:

```
2
3 Efremov Kantorov Zed
2 Kantorov Zed
99 2
1
Zed 1
```

Output:

```
Fail
```

## Solution

For each candidate, first form the full set {Efremov,Kantorov,c}. If it has never appeared, nobody withdraws and strength is re+rk+r, even if the pair appeared. Only after a repeated triple does Efremov withdraw; then a repeated pair {Kantorov,c} disqualifies, otherwise strength is rk+r. Scan all candidates, retaining any maximum, with strengths at most1998. Single Kantorov and pair Efremov/Kantorov are irrelevant because candidates exclude both permanent names.

Two-surname-set C++/Go/Rust sources exploit the guarantees that every historical team includes Kantorov and every triple includes Efremov. Each relevant lineup contributes just its one other surname to either full or pairs. The older complete-lineup implementations differ: C++ uses an ordered set of sorted surname vectors; Go/Java use sorted, space-joined strings as hash keys; Rust uses a HashSet of sorted owned-string vectors. Python uses a set of frozensets, without sorting names. Its exit variant preserves that same frozenset algorithm. Java optimized changes the representation to a surname→pair/triple bit-mask map, rather than merely speeding up the original complete-key parser.

Let L≤50 bound surname length, I denote physical input bytes and U≤n the retained nonpermanent names. Hash-based table bounds are expected O((n+m)L), including name hashing/comparison; O(n+m) would treat L and the at-most-three-name key as constants. They are not collision-independent guarantees: a conservative bound is O(n(n+m)L). Canonical ordered-set C++ instead has O((n+m)L log(n+1)) worst-case comparison work. Retained history is O(nL); whole-input Python/Rust also retain input and candidate tokens, O(I+nL) total. Other readers process candidates one by one with O(L) scratch, plus containers/runtime buffers. Current best output is at most L letters.

## Optimized solutions

Fast Go keeps the same two surname maps, a512-byte refillable input buffer, a50-byte token array and a55-byte output buffer (Win
+name+
). Each legal50-character name fits exactly; strings copied from scratch stay immutable. It streams candidates and completes partial output writes, retrying EINTR. Fast Rust combines the flags in256 fixed open-addressed slots; at most100 historical third surnames occupy them, so a free slot always exists. It compares full length/bytes on a matching FNV hash, preventing hash collisions from changing identity. With C=256 slots, deterministic lookup work is bounded by O(CL), not an unconditional collision-free constant; table storage O(CL) is fixed even on tiny input. Candidate-only names are looked up, not inserted.

Java optimized uses surname flags and256 input bytes, reusable ASCII byte/char scratch and immutable copied String keys. The pair Efremov/Kantorov may create an irrelevant Efremov pair flag, harmless because that name cannot be a candidate. Non-ASCII decoding support is outside the legal Latin-only input requirement. Python optimized keeps the base frozenset core, flushes stdout/stderr and calls os._exit in its standalone process. It changes shutdown, not mathematics or asymptotic work; a judge timing result is not a portable speed guarantee.

Paired Accepted measurements stay unchanged: original C++0.015 s/460 KB versus surname sets0.015 s/204 KB,256 KB less with tied time. Go canonical0.031 s/1156 KB→surname sets0.031 s/952 KB→fast0.031 s/320 KB, all times tied. Java teaching0.140 s/2172 KB→optimized#11327746 at0.093 s/508 KB,1664 KB less; earlier#11324823 at0.125 s/928 KB is a separate historical pair. Java's saved ranks2/19 time,3/19 memory refer to the current0.093/508 pair; below1024 KB only time is required and there is no first-place star. Python0.109 s/548 KB→0.078 s/824 KB uses276 KB more, with a lower measured time. Rust surname sets0.031 s/420 KB→fast0.031 s/60 KB,360 KB less and tied time. All meaningful teaching and other Accepted approaches remain.

## Language notes

Apply shared [criteria](../../RATING_CRITERIA.md), without a first-place or30%-gain admission rule; foreign times below0.015 s are excluded, not clamped. C++ both<1024KB compare time1/37 and pass. Java base2172KB compares both ranks15/19, missing top10/top15%; optimized508KB compares only time2/19 and passes. CPython has4 exact rivals (10current-family rivals total), third#11152258(.078s/944KB) gives time limit.093s; both versions below1024KB compare time only: base.109fails, optimized.078passes. Their simple files remain for clarity and distinct optimized files cover Java/Python, not the bases. Rust0modernrivals falls back to oneRust1.45; all ordinary top10 ranks pass, all<1024KB compare time only. Go has no eligible rival even after fallback: numerical status is unknown. Its unchanged exact Accepted fast source has an individually revalidated qualitative approval against the unchanged C++ reference in the private ledger. Retain the existing Go star for unknown numerical ranking; it is not a measured failure. All source bytes and paired measurements remain unchanged.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1728_hashing.cpp](1728_hashing.cpp) | G++ 13.2 x64 | hashing | Expected O((n + m)L) | AC | 0.015 s | 204 KB | 11315520 |
| [1728_hashing.go](1728_hashing.go) | Go 1.14 x64 | hashing | Expected O((n + m)L) | AC | 0.031 s | 952 KB | 11315664 |
| [1728_implementation.java](1728_implementation.java) | Java 1.8 | implementation | Expected O((n + m)L) | AC | 0.140 s | 2172 KB | 11289394 |
| [1728_implementation.py](1728_implementation.py) | Python 3.12 x64 | implementation | Expected O((n + m)L) | AC | 0.109 s | 548 KB | 11289392 |
| [1728_hashing.rs](1728_hashing.rs) | Rust 1.75 x64 | hashing | Expected O((n + m)L) | AC | 0.031 s | 420 KB | 11315666 |

### Other Accepted approaches

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1728_implementation.cpp](1728_implementation.cpp) | G++ 13.2 x64 | implementation | O((n + m)L log(n+1)) | AC | 0.015 s | 460 KB | 11325579 |
| [1728_implementation.go](1728_implementation.go) | Go 1.14 x64 | implementation | Expected O((n + m)L) | AC | 0.031 s | 1156 KB | 11289390 |
| [1728_implementation.rs](1728_implementation.rs) | Rust 1.75 x64 | implementation | Expected O((n + m)L) | AC | 0.046 s | 464 KB | 11289397 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1728_hashing_optimized.go](1728_hashing_optimized.go) \* | Go 1.14 x64 | hashing | Expected O((n + m)L) | AC | 0.031 s | 320 KB | 11315884 |
| [1728_hashing_optimized.rs](1728_hashing_optimized.rs) | Rust 1.75 x64 | hashing | O((n + m)CL), C=256 | AC | 0.031 s | 60 KB | 11315888 |
| [1728_implementation_optimized.java](1728_implementation_optimized.java) | Java 1.8 | implementation | Expected O((n + m)L) | AC | 0.093 s | 508 KB | 11327746 |
| [1728_implementation_optimized.py](1728_implementation_optimized.py) | Python 3.12 x64 | implementation | Expected O((n + m)L) | AC | 0.078 s | 824 KB | 11328591 |

\* Accepted; Go has no eligible numerical ranking reference. Its source-bound qualitative approval is separate; the existing Go marker is retained.
