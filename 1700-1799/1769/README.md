# 1769. Old Ural Legend

[Timus 1769](https://acm.timus.ru/problem.aspx?space=1&num=1769) · difficulty 206 · strings

Original problem by Daniil Ayzenshteyn, from the Fourteenth Ural Championship in Sports Programming, April 10, 2010.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

Given a non-empty line of decimal digits, find the smallest positive
integer whose decimal notation does not occur in the line.

Time limit: 1.0 second. Memory limit: 64 MB.

## Input

The line, at most 10⁵ digits.

## Output

That integer.

## Checking

Exact token comparison: output the single canonical decimal spelling of the smallest missing positive integer. Whitespace around it is ignored; wrong values, leading zeroes, signs, fractions and extra/missing tokens fail. No numerical tolerance applies.

## Examples

### Example 1

Input:

```
0123456789101112131415
```

Output:

```
16
```

## Solution

A line of n≤100000 digits has at most n windows of any fixed length, fewer than the 900000 positive six-digit integers. Therefore some six-digit integer is absent, and the first missing positive integer A has at most D=6 digits. Discard leading-zero windows; a number after such a zero is still examined from the next starting position. Mark all legal substrings of lengths1..D and scan positive integers in order. This proves minimality as well as the finite search bound.

C++/Go/Java/Rust bases already build numeric codes incrementally from each nonzero start; they do not create substring strings or keep string sets. They zero-initialize M=1000001 flags, perform O(Dn) marking operations and at most A≤999999 answer probes. Full time O(Dn+M), including initialization/scan; space includes the input plus O(M) flags. C++ uses packed vector<bool>; Go/Java/Rust use one boolean slot per code (Rust Vec<bool> is not bit-packed).

Base Python instead keeps all nonzero starting indices and a set of substring strings across all lengths. Slicing/hashing a length-l string costs O(l); expected hash-table work is O(D²n+D·A), with up to O(Dn) entries and O(D²n) character payload plus O(n) starts/input. Table bounds expose these costs rather than calling every base simply O(6n). D and M are fixed constants in this problem.

Our own example starts with zero then concatenates1..15: these all occur, 16 does not. Zero itself is not a candidate. Tests include leading zeros, repeated digits, full-length input and a rotated order-five decimal de Bruijn cycle: all90000 positive five-digit codes occur, forcing a six-digit answer. Independent substring-language checks verify the minimum; local correctness and judge timings are separate.

## Optimized solutions

Try lengths in increasing order. At length l use first=10^(l−1), count=9·first and modulus=10^l. C++/Go/Rust/Python maintain value=(10·value+digit) mod modulus; it is the suffix code including possible leading zeros. Mark only after l digits and only if value≥first. Probe codes in ascending order; the first gap is globally minimal because all shorter lengths were exhausted. A fresh marker container is allocated per length; the code does not literally reuse the same allocation or retain sets for all lengths.

C++/Go/Java/Rust store ceil(count/64) 64-bit words. Python uses bytearray(count), ONE BYTE per candidate, with seen.find(0): it is not a packed bitmap. Only Python’s base is being compared against a substring-string set; other bases already mark numeric arrays. Full time O(Dn+10^D) includes initialization and candidate scans. Packed markers need O(10^D) bits, Python O(10^D) bytes; add input storage. Fixed word/byte factors should not obscure the actual representation.

Java reads numeric digits into a100000-byte array through4096-byte blocks. Instead of modulo, after value=10·value+text[i], subtract text[i−l]·10^l when i≥l. This removes the outgoing digit exactly; the transient value is below10^7 and fits signed32. The other rolling numeric updates also fit native integers. Java’s prior optimized revision used556KB; current exact Accepted #11326952 is0.109s/588KB, so current memory is not a reduction against that revision.

## Language notes

Input space: C++ compact always reserves100001 chars on its stack; Java compact reserves100000 numeric bytes plus4096 input bytes. Go/Rust compact retain I physical input bytes and trim by views; Python compact reads/strips one whole line, adding O(I). Bases retain their input; Python additionally retains starts and string-set payload as described above. Marker bit count is rounded up to64, so no final-word access exceeds its allocation; valid codes are at most999999, below the native domain size1000001. Java bit63 masks may be signed, but bitwise membership still works.

The paired measurements in the tables are unchanged: C++ compact0.031s/376KB vs base0.015s/612KB; Go0.046s/1444KB vs0.031s/2740KB; Java0.109s/588KB vs0.156s/2124KB; Python0.250s/1452KB vs0.312s/23740KB; Rust0.031s/468KB vs0.031s/1472KB. These are measured observations, not universal time gains. All simple sources remain; qualifying bases need no identical fast copy.

Apply shared [criteria](../../RATING_CRITERIA.md): top10 OR top15% for all families, time alone below1024KB;1–10 exact-compiler rivals replace ranks with the sparse reference and larger relative/one-tick time allowance. Exclude foreign times below0.015s; absent peers do not imply first place. Current cache: C++72rivals gives base time1/73 pass, compact22/73 fails time despite376KB and retains its star. Go has one exact rival #10215115(0.171s/36488KB), limits0.19665s/41961.20KB, both sources pass both. Java41rivals: base time13/42 fails (memory2/42), compact588KB time5/42 passes. CPython has11exact rivals, so ordinary family ranking among20Python/PyPy: base time16/21 and memory20/21 fail, compact time10/21 and memory1/21 pass. Rust has no current rival, fallback to five Rust1.9/1.25/1.45/1.58 results: base time4/6 memory3/6 pass, compact468KB timealone4/6 passes. No peerless qualitative review is needed. Earlier1–2November snapshots are historical; the current rules do not require first place or30%improvement.

## Solutions

The simple table includes the preferred teaching sources and preserved Accepted alternatives. The language notes identify the preferred base for each family.

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1769_strings.cpp](1769_strings.cpp) | G++ 13.2 x64 | strings | O(Dn+M) | AC | 0.015 s | 612 KB | 11308926 |
| [1769_strings.go](1769_strings.go) | Go 1.14 x64 | strings | O(Dn+M) | AC | 0.031 s | 2740 KB | 11289655 |
| [1769_strings.java](1769_strings.java) | Java 1.8 | strings | O(Dn+M) | AC | 0.156 s | 2124 KB | 11308927 |
| [1769_strings.py](1769_strings.py) | Python 3.12 x64 | strings | O(D^2*n+D*A) | AC | 0.312 s | 23740 KB | 11308928 |
| [1769_strings.rs](1769_strings.rs) | Rust 1.75 x64 | strings | O(Dn+M) | AC | 0.031 s | 1472 KB | 11289658 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1769_strings_optimized.cpp](1769_strings_optimized.cpp) \* | G++ 13.2 x64 | strings | O(Dn+10^D) | AC | 0.031 s | 376 KB | 11308082 |
| [1769_strings_optimized.go](1769_strings_optimized.go) | Go 1.14 x64 | strings | O(Dn+10^D) | AC | 0.046 s | 1444 KB | 11308083 |
| [1769_strings_optimized.java](1769_strings_optimized.java) | Java 1.8 | strings | O(Dn+10^D) | AC | 0.109 s | 588 KB | 11326952 |
| [1769_strings_optimized.py](1769_strings_optimized.py) | Python 3.12 x64 | strings | O(Dn+10^D) | AC | 0.250 s | 1452 KB | 11308079 |
| [1769_strings_optimized.rs](1769_strings_optimized.rs) | Rust 1.75 x64 | strings | O(Dn+10^D) | AC | 0.031 s | 468 KB | 11308085 |

\* Accepted; the rating target is not yet met. This version may be optimized further.
