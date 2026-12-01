# 1350. Canteen

[Timus 1350](https://acm.timus.ru/problem.aspx?space=1&num=1350) · difficulty 384 · implementation

Original problem by Pavel Egorov, from the School Championship, March 2005.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

A menu has N ≤ 100 products, and the meal of the day is made of M
different ones of them, nobody knows which. K + 1 ≤ 101 students eat it;
for each the products that are dangerous for them are known. The first
student ate and was fine. For each of the other K students print `YES`
if the meal is surely harmless for them, `NO` if it surely holds
something dangerous for them, and `MAYBE` if both can be.

Time limit: 1 second. Memory limit: 64 MB.

## Input

Integer N, 1 ≤ N ≤ 100, followed by N nonempty product names of at
most 40 Latin letters/digits. Names are case-sensitive. Integer K,
1 ≤ K ≤ 100, precedes K+1 student blocks: integer Ni, 0 ≤ Ni ≤ N,
then Ni dangerous menu-product names. Block zero is the first student.
The final integer M satisfies 0 ≤ M ≤ N. The first student's harmless
observation restricts possible meals to M-subsets of the remaining menu.

## Output

K lines with `YES`, `NO` or `MAYBE`.

## Checking

Repository tests compare the output tokens exactly; whitespace between tokens is insignificant.

## Examples

### Example 1

Input:

```
7
Rafinad
Kefir
Pastila
Smetana
Chokolade
Kljukva
Imbir
3
3
Rafinad
Kefir
Imbir
1
Rafinad
3
Kefir
Kljukva
Smetana
2
Imbir
Smetana
3
```

Output:

```
YES
NO
MAYBE
```

## Solution

Since the first student was fine, none of that student's dangerous
products is in the meal: the meal is some M products of the rest, the
safe set S. For another student with dangerous products D:

- if M = 0, or no product of S is in D, every possible meal is harmless:
  `YES`;
- if fewer than M products of S are outside D, every meal of M products
  must take one from D: `NO`;
- otherwise a meal can avoid D and another can include it: `MAYBE`.

See Language notes for input work, hash worst cases and retained storage.

Pitfalls:

- with M = 0 nothing is eaten and everyone is fine (test 02);
- names are case-sensitive: `Milk` and `milk` are two products (test 04);
- dangerous products outside S do not matter, since they cannot be in
  the meal.

The answers were compared with trying every possible meal on 400 random
canteens of up to 6 products.

## Optimized solutions

`1350_bitmask_implementation.java`. The distinct bitset variant stores dangerous menu products in 64-bit words per student. Names are looked up in an open-addressed table with full character comparison after collisions; one reusable 40-character token buffer avoids allocating a String for every occurrence, and only menu names are retained. Unknown names are ignored; OR sets remove duplicates. Count each student’s dangerous products outside student zero’s danger set by Long.bitCount, then apply the same YES/NO/MAYBE conditions. With P distinct menu products, K other students, W=ceil(P/64), and I input bytes: expected O(I+KW+P) time and O(P+KW+K) state, with bounded names. Collisions can worsen lookup time but cannot change answers. Both implementation baselines remain.

Exact-source Java 1.8 Accepted #11326945: 0.109 s / 448 KB. Saved current-Java comparison, 2026-11-20: time rank 6/29, memory rank 1/29. With memory below 1024 KB, strict admission uses time only.

- `1350_bitmask_implementation.java`: 0.109 s / 448 KB; retained teaching base `1350_implementation.java`: 0.14 s / 6524 KB; time change -22.1%; memory change -93.1%.

The compact versions assign an index to each product on the menu. C++ and Rust look up the index in a sorted vector, while Go uses a hash table. Rust reuses a buffer for each input token. An array records the last student who mentioned each product, so duplicate names in one list are counted once. After excluding the first student’s dangerous products, keep only the number of eligible dangerous products for each other student. Those counts are enough once the meal size is read.

The [criteria](../../RATING_CRITERIA.md) admit Python's base by the
third reference among seven exact CPython rivals: limits
`0.093 s / 2695.60 KB`, both required for `0.078 s / 2240 KB`.
Its obsolete star is removed; rank 3/15 is descriptive, not the
admission method. Go uses the recorded same-language older-compiler
fallback and passes. Java is covered by the bitset file at time rank
6/29 with 448 KB; the teaching and older buffered Java files still
miss their required targets. Qualifying bases need no duplicate files.

`1350_implementation_optimized.java`. Java retains the algorithm and its data structures described for the simple version. A fixed byte buffer and FastInput replace Scanner and its regular-expression and locale machinery. Integer tokens are parsed directly; strings still use UTF-8 decoding when requested, and decimal tokens retain explicit numeric conversion. Lookahead keeps a token only when needed. The output algorithm is unchanged. This removes general-purpose parsing overhead; the table describes algorithmic work, with input scanning linear in the number of bytes and a bounded input buffer.

Compared with `1350_implementation.java`: time 0.140 s → 0.125 s; memory 6524 KB → 3 484 KB.

## Language notes

Let T be the total listed danger entries, L≤40 the maximum name length,
I input bytes and B bounded I/O storage. All simple files keep the
menu and all K+1 danger sets. C++ ordered sets take
`O(I+NK log(N+1))` time for bounded names. Go/Java/Rust/Python hash
sets take expected `O(I+NK)`; a conservative collision worst case is
`O(I+N²K)`. These are not unconditional constant-time hash operations.

The sets store `O((N+T)L+N+K+B)` auxiliary data. Python/Rust additionally
retain the full input I; Python's temporary set differences add O(N),
already covered. Java retains O(K) output. The Java bitset variant
uses `O(PL+(K+1)W+K+B)` state, W=ceil(P/64), P≤N. Its open addressing
also has a worst-case O(P) probes per lookup, though equality checks
keep collisions correct. Name-byte work is included in I or bounded L.

These notes describe the simple implementations.

- All five solutions count the products of S inside and outside D.

## Solutions

The earlier qualitative approval of `1350_implementation_optimized.rs` has been individually revalidated against `1350_implementation_optimized.cpp` under the current documented constraints and checking rule. Both Accepted source hashes are unchanged, and the current repository suites passed for the candidate and reference. The renewed statement binding is recorded in the private review ledger. This is qualitative evidence for that source, not a numerical rank or approval of every distinct implementation.

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1350_implementation.cpp](1350_implementation.cpp) | G++ 13.2 x64 | implementation | O(I+NK log(N+1)) | AC | 0.062 s | 1344 KB | 11285155 |
| [1350_implementation.go](1350_implementation.go) | Go 1.14 x64 | implementation | Expected O(I+NK); worst O(I+N^2 K) | AC | 0.031 s | 2156 KB | 11285156 |
| [1350_implementation.java](1350_implementation.java) \* | Java 1.8 | implementation | Expected O(I+NK); worst O(I+N^2 K) | AC | 0.140 s | 6524 KB | 11285160 |
| [1350_implementation.py](1350_implementation.py) | Python 3.12 x64 | implementation | Expected O(I+NK); worst O(I+N^2 K) | AC | 0.078 s | 2240 KB | 11285157 |
| [1350_implementation.rs](1350_implementation.rs) | Rust 1.75 x64 | implementation | Expected O(I+NK); worst O(I+N^2 K) | AC | 0.015 s | 1560 KB | 11285161 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1350_implementation_optimized.cpp](1350_implementation_optimized.cpp) | G++ 13.2 x64 | implementation | O(N·K·log N) | AC | 0.015 s | 424 KB | 11310451 |
| [1350_implementation_optimized.go](1350_implementation_optimized.go) | Go 1.14 x64 | implementation | O(N·K) expected | AC | 0.031 s | 944 KB | 11310453 |
| [1350_implementation_optimized.rs](1350_implementation_optimized.rs) \* | Rust 1.75 x64 | implementation | O(N·K·log N) | AC | 0.015 s | 192 KB | 11310869 |
| [1350_bitmask_implementation.java](1350_bitmask_implementation.java) | Java 1.8 | bitmask, implementation | Expected O(I+KW+P) time; O(P+KW+K) space | AC | 0.109 s | 448 KB | 11326945 |
| [1350_implementation_optimized.java](1350_implementation_optimized.java) \* | Java 1.8 | implementation | O(N·K) | AC | 0.125 s | 3484 KB | 11324808 |

\* The two Java rows miss known numerical targets. Rust has no eligible
rivals, so its numerical comparison is unknown. The earlier model-assisted
batch approval binds the old statement and requires renewal after the
restored input constraints; it is not automatically carried forward.
