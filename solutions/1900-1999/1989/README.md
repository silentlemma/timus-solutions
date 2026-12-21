# 1989. Palindromes under letter replacement

[Timus 1989](https://acm.timus.ru/problem.aspx?space=1&num=1989) · difficulty 338 · strings, fenwick, hashing

Original problem by Mikhail Rubinchik, from the Open Ural FU Championship 2013.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

Maintain a word of `n` lowercase English letters. Each operation either
replaces one letter or asks whether an inclusive substring reads
identically from left to right and from right to left. There are `m`
operations, with `5≤n,m≤100000`. Positions are 1-based. Time limit: 0.5
seconds; memory limit: 64 MB.

## Input

The first line contains the word, the second contains m, and each of the next m lines contains one operation. `change i a` assigns a lowercase Latin letter `a`
to position `i`, where `1≤i≤n`. `palindrome? l r` asks about positions
`l` through `r`, where `1≤l≤r≤n`. An assignment may leave the letter
unchanged.

## Output

For every query, in input order, print `Yes` for a palindrome and `No`
otherwise. Replacements produce no output.

## Checking

Outputs are compared token by token.

## Examples

Input:

```
abccax
14
palindrome? 1 6
palindrome? 2 5
change 6 a
change 5 b
palindrome? 1 6
palindrome? 2 5
change 3 z
palindrome? 2 5
change 4 z
palindrome? 1 6
palindrome? 3 4
palindrome? 6 6
change 6 a
palindrome? 1 6
```

Output:

```
No
No
Yes
Yes
No
Yes
Yes
Yes
Yes
```

In the own example, abccax and its interior bcca are not palindromes. Changing positions 6 and 5 to a and b gives abccba; the whole word and bccb are palindromes. Replacing position 3 by z breaks the interior, then changing position 4 to z restores abzzba. Its middle zz and last singleton are palindromes. Assigning a to position 6 again changes nothing, so the final whole-word query remains Yes.

## Solution

### Exact mirrored buffers: C++, Go, Python, Rust

Store the word `s` and its reverse `t`, maintaining `t[n−1−i]=s[i]`. A
replacement writes to both positions. Convert a query to the zero-based
half-open interval `[l,r)`. Its reverse is exactly `t[n−r:n−l]`, so
compare that range with `s[l:r]`.

Initially the invariant holds by construction. Both assignments preserve
it, including assigning the existing value. For each offset `j` in the
interval, `t[n−r+j]=s[r−1−j]`. Therefore the ranges are equal exactly
when every pair of mirrored letters in the requested substring is equal.
This proves every answer, without hash collisions. Singletons and both
ends of the word require no special case.

Let `L` be the sum of all queried substring lengths. Initialization
costs `O(n)`, a replacement `O(1)`, and a query at most its length.
Total processing time is `O(n+m+L)`, with worst case `O(nm)`, not
logarithmic. Contiguous comparisons run in native library code: C++
`memcmp`, Go `bytes.Equal`, Rust slice equality, and CPython
`bytearray.startswith` with a `memoryview` of the mirrored buffer. The
Python view observes point assignments; no buffer is resized or copied
for a query.

For the actual comparison it is enough to use only `h=floor((r−l)/2)`
characters: compare `s[l:l+h]` with `t[n−r:n−r+h]`. These cover every
mirrored pair once; an odd middle character matches itself. For a
singleton both ranges are empty and the result is true.

### Fenwick filters with exact verification in Java

Let B = 131 and p = 1000000007. Two Fenwick trees store the ASCII code at index i weighted by Bⁱ and Bⁿ⁻¹⁻ⁱ modulo p. Build them in linear time by adding each node to its Fenwick parent. A replacement changes both weights at one index. For a half-open interval [l,r), multiply the forward range sum by Bⁿ⁻ʳ and the reverse sum by Bˡ. A palindrome gives equal residues because mirrored letters receive matching exponents. A difference proves a mismatch. After a match Java checks the actual mirrored pairs, so even coincident residues cannot cause a wrong answer.

Java and optimized Python track letter counts and cache a verified palindrome. An edit changes at most one mirrored pair in that interval, so its mismatch count can be maintained exactly. This answers a repeated query, and when the count is zero every contained interval with the same center is also a palindrome. A uniform word needs no scan. Let V be the sum of ⌊(r−l)/2⌋ over all intervals sent for exact verification after matching sums. Charging the full half-length even on an early mismatch covers both Python slice copies and the comparison. Both versions take O(n + m log n + V) time, up to O(n + mn) in the worst case. Java stores O(n+m) data including answers.

## Optimized solutions

C++ and Rust maintain forward and reverse polynomial summaries of 64-character blocks in a segment tree. Unequal values rule out a palindrome. Equality still requires an exact mirrored comparison or a previously proved result for unchanged data. After enough scans without changes, Manacher radii answer further queries. A change of letter invalidates static radii and proofs tied to the old version. Rust reuses a proof only at the same center and version. A palindrome certifies all shorter centered intervals, and a mismatch persists in every longer one. In C++, a bit marks each pair of unequal neighbors. Two summary levels mark nonempty words below them, so the search for the next boundary can skip empty groups. C++ also maintains a mismatch count for a tracked interval and rechecks saved mismatching positions against current letters. Worst-case time remains O(n + mn).

The PyPy implementation applies the same Fenwick filter. It updates a reversed byte array alongside the original to compare half-slices exactly, parses commands directly from I input bytes and batches the answers. Total storage is O(n+I) including temporary slices.

Compared with the basic versions in the tables, the recorded runs show these differences. A single timing tick does not establish a repeatable speedup.

- **C++** — less time, less memory.
- **Python 3.12 x64 → PyPy 3.10 x64** — less time, more memory.
- **Rust** — less time, less memory.

## Language notes

Letter codes are ASCII values. For queries Java normalizes each prefix difference modulo p before multiplying by the alignment power. For updates it first multiplies the signed letter difference by the power in long, then normalizes the remainder. Both products have magnitude below p² < 1.01·10¹⁸. Each Fenwick node is below p, so two node values sum safely in int. A prefix accumulates at most 17 nodes in long. No modular inverses are needed. Java uses buffered byte input. Go is compatible with 1.14.

The direct implementations store O(n) word data and up to O(m) answers. Go and basic Rust also retain I input bytes, for O(n+m+I) storage. Optimized Rust streams commands in 4096-byte blocks and uses O(n+m) space. The direct Python version uses CPython 3.12. Repeated long exact comparisons can take quadratic time. Static Manacher radii become stale after an edit, so rebuilding them on every change can also take quadratic time.

Test-generation pitfall: the numbered generator cases 26–29
(`generated_exhaustive5` through `generated_exhaustive8`) use only sizes
`5..8`. Binary mode `exhaustiveN` emits
`m=N·2^N·(1+N(N+1)/2)` operations. Thus `exhaustive4` violates `n≥5`,
and `exhaustive9` emits 211968 operations, exceeding `m≤100000`.
The generator rejects sizes outside `5..8` before constructing a trace.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1989_strings.cpp](1989_strings.cpp) | G++ 13.2 x64 | strings | O(n+m+L) | AC | 0.375 s | 1560 KB | 11292373 |
| [1989_strings.go](1989_strings.go) | Go 1.14 x64 | strings | O(n+m+L) | AC | 0.265 s | 10216 KB | 11292374 |
| [1989_strings.java](1989_strings.java) | Java 1.8 | strings | O(n + m log n + V) | AC | 0.125 s | 6324 KB | 11344297 |
| [1989_strings.py](1989_strings.py) | Python 3.12 x64 | strings | O(n+m+L) | AC | 0.500 s | 9896 KB | 11292375 |
| [1989_strings.rs](1989_strings.rs) | Rust 1.75 x64 | strings | O(n+m+L) | AC | 0.281 s | 5200 KB | 11292377 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1989_hashing_strings_optimized.cpp](1989_hashing_strings_optimized.cpp) | G++ 13.2 x64 | hashing, strings | O(N+MN) conservative worst case; O(N) storage | AC | 0.031 s | 512 KB | 11344252 |
| [1989_fenwick_optimized.py](1989_fenwick_optimized.py) | PyPy 3.10 x64 | fenwick | O(n + m log n + V) | AC | 0.250 s | 10368 KB | 11344300 |
| [1989_hashing_strings_optimized.rs](1989_hashing_strings_optimized.rs) | Rust 1.75 x64 | hashing, strings | O(nm) worst-case time; O(n+m) space | AC | 0.062 s | 1312 KB | 11344254 |
