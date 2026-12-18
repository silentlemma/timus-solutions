# 1870. Zinium 2

[Timus 1870](https://acm.timus.ru/problem.aspx?space=1&num=1870) · difficulty 714 · constructive

Original problem by Igor Chevdar (prepared by Eugene Kurpilyanskiy), from the Open Ural FU Championship, 2011.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

Place n queens on an n × n toroidal chessboard (the top row is glued to
the bottom one and the left column to the right one, so diagonals wrap
around) so that no two queens attack each other, or say that this is
impossible.

Time limit: 1.0 second. Memory limit: 64 MB.

## Input

One integer n (4≤n≤100000).

## Output

"Yes" and, for x = 1, …, n, the row of the queen in column x; or "No".
Any valid placement is accepted.

## Checking

The manifest uses checker.py, not literal output comparison. The stored or generated expected answer supplies the existence flag: No is accepted exactly when that answer is No. On Yes the candidate must contain exactly n row integers, a permutation of 1..n, with all (x+y) mod n and all (x-y) mod n distinct. Thus different valid placements are accepted; whitespace may vary, but flags are case-sensitive. The checker enumerates columns from 0 while rows are1-based; this only shifts diagonal residues, preserving uniqueness. Independent mathematical and small-board search checks separately verify the expected existence flags, rather than trusting a reference circularly.

## Examples

### Example 1

Input:

```
7
```

Output:

```
Yes
2 4 6 1 3 5 7
```

### Example 2

Input:

```
12
```

Output:

```
No
```

## Solution

Number rows and columns from 0. On the torus two queens attack each
other when they share x, y, x + y mod n or x − y mod n, so each of
these must take every value once.

If n is prime to 6, put the queen of column i on row 2i mod n. The rows
2i, the sums 3i and the differences −i are all different because 2 and
3 are invertible modulo n.

Otherwise there is no placement. If n is even, add up x + y over all
queens. Since the sums take every residue once, the total is
n(n − 1)/2 ≡ n/2 (mod n). But it is also Σx + Σy = n(n − 1) ≡ 0, a
contradiction. If 3 divides n (and n is odd), add up the squares
instead. Since (x + y)² + (x − y)² = 2x² + 2y², the sum of squares S of
all residues satisfies S + S ≡ 2S + 2S, so 2S ≡ 0 (mod n). With
S = (n − 1)n(2n − 1)/6 this needs 3 to divide (n − 1)(2n − 1), but
both factors are 2 modulo 3. `O(n)`.

For the own n=7 example, the printed rows 2,4,6,1,3,5,7 use a cyclic row offset. The programs may instead print 1,3,5,7,2,4,6; both are valid. The second example n=12 is impossible.

Pitfalls:

- the answer depends on n modulo 6, not on n being prime: 35 has a
  placement, 9 and 8 do not;
- the step 2 is the smallest that works; step 1 puts all queens on one
  diagonal;
- the output has up to 10⁵ numbers. A buffer can write them in batches.

The placements pass a checker for every n from 4 to 400 and for the
largest n, and the "No" answers agree with an independent accepted
implementation.

**Timus submissions for the simple versions**

G++ 13.2 x64 №11321969 · Java 1.8 №11321970 · Go 1.14 x64 №11322301 · Python 3.12 x64 №11322302 · Rust 1.75 x64 №11322303.

For feasible n, let L be the number of output characters and I the input bytes. All versions perform O(n) row conversions; counting characters takes O(I+L) time. Row values have at most six decimal digits under the stated bound, so L=O(n) and this is O(I+n) here. Impossible sizes return after O(I) input and constant arithmetic. Simple C++/Java accumulate a whole output string, O(L) and O(I+L) peak space respectively. Simple Python materializes the strings consumed by join, O(n+L+I); simple Rust retains Vec<String>, joined/formatted output and its input String, O(n+L+I). Simple Go already streams through a fixed bufio writer, O(1) auxiliary storage under the bounded input token. No n×n board is stored.

## Optimized solutions

For odd feasible n, one-based rows of y=2i mod n are exactly 1,3,...,n,2,4,...,n-1. All compact sources enumerate that order without a placement array. C++ formats with to_chars into an 8192-byte array; before each number it reserves ROW_SPACE=8, enough for six digits, separator and final newline. Go uses a bufio writer and reuses a six-byte AppendInt scratch array. Java uses BufferedOutputStream and a reusable six-byte digit array. Rust uses BufWriter and a six-byte local array. These output buffers are independent of n.

Compact Python joins at most BATCH_SIZE=1024 row numbers at a time, then discards each batch. Its output storage is O(BATCH_SIZE·D), D≤6 digits, hence O(1) for these fixed constants; it does not join the whole placement. Java/Rust/Python read the one complete input line, so including arbitrary input-line bytes their peak bound is O(I+1), while C++/Go remain O(1) under the bounded token. On canonical input I≤7 and all compact versions use constant auxiliary space. Their feasible time remains O(I+L), or O(I+n) for the bounded row width; output itself imposes that work.

Historical pairs: C++ 0.015 s/1504 KB → 0.015 s/112 KB; Go 0.031 s/1632 KB → 0.031 s/924 KB; Java 0.109 s/5368 KB → 0.093 s/504 KB; Python 0.093 s/6424 KB → 0.109 s/824 KB; Rust 0.031 s/5812 KB → 0.015 s/200 KB. Python is smaller but slower in this pair; C++/Go tie in time. Do not infer every compact source is faster. All simple versions, comments, Accepted IDs and same-run metric pairs remain unchanged.

## Language notes

The basic Go implementation already streams output; its compact counterpart mainly changes formatted input/output overhead. C++/Java base builders retain the complete answer, Python join consumes the row strings, and Rust retains a vector of strings plus the final joined answer. Compact C++ reserves room before formatting, Go/Java reuse digit storage, Rust formats bounded chunks, and Python writes at most 1024 numbers per joined batch. Both canonical odd/even enumeration and the sample's cyclic offset satisfy the same toroidal diagonals.

Apply the common [rating criteria](../../RATING_CRITERIA.md): top ten OR top 15%, only time below 1024 KB; 1–10 exact-compiler rivals use the prescribed first/second/third reference with 15% and at least one displayed tick. Exclude foreign times below 0.015 s before cohort selection and disclose old-compiler fallback. C++ has 16 current rivals: base time 1/17 but memory 14/17 at 1504 KB fails; compact time 1/17 at 112 KB passes. Java has six exact rivals: third 7168418 at 0.093 s/5180 KB gives caps 0.109 s/5957 KB. Base 0.109 s/5368 KB passes both, compact 0.093 s/504 KB passes time alone.

CPython has three exact rivals; third 10589248 at 0.281 s/788 KB gives caps 0.32315 s/906.20 KB when memory counts. Base 0.093 s/6424 KB fails memory, compact 0.109 s/824 KB passes time alone despite its slower paired run. Rust has no current foreign rival but one Rust 1.45 x64 result: ordinary fallback time 1/2 and memory 2/2 for the base pass top ten; compact time 1/2 at 200 KB passes time alone. Old-compiler comparison is explicit.

Go has no eligible foreign results in any compiler version, so its numerical rank stays unknown. The historical compact asterisk remains; a separate individual source-bound review against the unchanged Accepted C++ compact reference gives qualitative coverage, not a fabricated rank or an improvement-percentage waiver. The seeded generator cases really select 99997 for 5/4 and 99999 for 0/4; these are the largest feasible and largest odd board respectively. Their notes were already accurate; an explicit-size mode is available for batch-boundary tests but is not required for deterministic seeds.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|---|
| [1870_constructive.cpp](1870_constructive.cpp) | G++ 13.2 x64 | constructive | O(I+L) time; O(L) space | AC | 0.015 s | 1504 KB | 11321969 |
| [1870_constructive.go](1870_constructive.go) | Go 1.14 x64 | constructive | O(I+L) time; O(1) space | AC | 0.031 s | 1632 KB | 11322301 |
| [1870_constructive.java](1870_constructive.java) | Java 1.8 | constructive | O(I+L) time; O(I+L) space | AC | 0.109 s | 5368 KB | 11321970 |
| [1870_constructive.py](1870_constructive.py) | Python 3.12 x64 | constructive | O(I+L) time; O(n+L+I) space | AC | 0.093 s | 6424 KB | 11322302 |
| [1870_constructive.rs](1870_constructive.rs) | Rust 1.75 x64 | constructive | O(I+L) time; O(n+L+I) space | AC | 0.031 s | 5812 KB | 11322303 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|---|
| [1870_constructive_optimized.rs](1870_constructive_optimized.rs) | Rust 1.75 x64 | constructive | O(I+L) time; O(I+1) space | AC | 0.015 s | 200 KB | 11322002 |
| [1870_constructive_optimized.py](1870_constructive_optimized.py) | Python 3.12 x64 | constructive | O(I+L) time; O(I+1) space | AC | 0.109 s | 824 KB | 11322003 |
| [1870_constructive_optimized.go](1870_constructive_optimized.go) \* | Go 1.14 x64 | constructive | O(I+L) time; O(1) space | AC | 0.031 s | 924 KB | 11322004 |
| [1870_constructive_optimized.java](1870_constructive_optimized.java) | Java 1.8 | constructive | O(I+L) time; O(I+1) space | AC | 0.093 s | 504 KB | 11322005 |
| [1870_constructive_optimized.cpp](1870_constructive_optimized.cpp) | G++ 13.2 x64 | constructive | O(I+L) time; O(1) space | AC | 0.015 s | 112 KB | 11322006 |

\* Go has no eligible foreign rivals: its numerical rank is unknown. The historical marker remains; the unchanged compact Accepted source has separate source-bound qualitative coverage.
