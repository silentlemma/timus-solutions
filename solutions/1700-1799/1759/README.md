# 1759. Long-Livers

[Timus 1759](https://acm.timus.ru/problem.aspx?space=1&num=1759) · difficulty 462 · implementation

Original problem by Alexander Ipatov, from the XI USU Open Personal Contest, March 13, 2010.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

A list of n people gives each one's date of birth, the date they became
the oldest living person and the date of death; each person's second
date is the previous person's date of death. Find who lived the most
days, counting both the day of birth and the day of death. On a tie,
name the one who died first.

Time limit: 0.5 seconds. Memory limit: 64 MB.

## Input

n (1 ≤ n ≤ 100), then n lines of three valid Gregorian dates `dd.mm.yyyy`, separated by single spaces, from 01.01.1800 through 31.12.2009. Within each row, birth < title start < death. For every row after the first, title start equals the preceding row’s death. Birth dates are distinct, as are death dates. No additional sorting of births is required.

## Output

The number of that person in the list.

## Checking

The repository uses exact token comparison: output exactly the unique 1-based winning index. Whitespace around the token is ignored; extra/missing tokens, a different index or a differently spelled number such as `02`, `+2` or `2.0` are rejected. No numerical tolerance applies.

## Examples

### Example 1

Input:

```
3
27.02.1900 27.02.2000 28.02.2000
28.02.1900 28.02.2000 01.03.2000
01.03.1900 01.03.2000 02.03.2000
```

Output:

```
2
```

## Solution

Convert each birth/death date to an integer day number and compare inclusive lives, death − birth + 1. In the base implementations, move January/February to months 13/14 of the previous year. With adjusted year y and m=month−3, use 365·y + floor(y/4) − floor(y/100) + floor(y/400) + floor((153·m+2)/5) + day. This differs from the standard Gregorian ordinal by the same constant 306 for every legal date, which cancels in differences. Leap years are multiples of four, excluding ordinary centuries but including multiples of 400: 1800/1900 are ordinary, 2000 is leap.

The strict title/death chain makes death dates increase. Update only on a strictly longer life, retaining the earlier death on ties. Time is O(n), with a constant amount of arithmetic per date and O(1) comparison state; whole-input storage is specified below. The maximum possible inclusive life is 76701 days, so 16-bit storage would be insufficient; the actual native integers are wide enough.

Our example has lives 36526, 36527 and 36527 days. The second and third tie, and the second dies earlier, so the answer is 2. Every valid date in the allowed interval is checked against the standard date library; complete fixed/generated lists also verify validity and tie-breaking. Local correctness checks are separate from Accepted timings.

## Optimized solutions

The distinct Go/Rust alternatives read numeric date components directly and use the fixed 12-entry cumulative month table, completed years and the Gregorian leap correction after February. They compute all three dates per row, discarding the middle ordinal; this is 3n constant-time calendar evaluations, versus 2n in the bases. The table contains calendar constants, not precomputed answers. Both stream with O(1) auxiliary state. Go uses a 256-byte input buffer and 64-byte output buffer with interrupted-read/short-write handling; Rust uses C-runtime getchar/putchar and a C main. Output is at most four bytes (100 and newline); the 20-digit scratch is ample.

The unchanged Accepted Rust compact pair is 0.046 s / 52 KB versus base 0.031 s / 232 KB. It reduces measured memory, not measured time. All bases remain, and qualifying bases cover fast requirements without duplicate copies.

## Language notes

C++ scans numeric fields directly; base Go/Java keep only three fixed-width date strings per record, with temporary splitting/Scanner overhead. Their live algorithmic storage is O(1), excluding fixed library/runtime buffers. Base Python retains the whole input and its token list; base Rust retains the whole input String and borrows tokens, allocating only a three-integer Vec temporarily per converted date. Their peak space includes O(I) for I physical input bytes (O(n) for ordinary fixed-width records), plus constant comparison state. No version loops over elapsed years.

Apply the shared [criteria](../../RATING_CRITERIA.md): top 10 OR top 15%, time alone below 1024 KB; with 1–10 exact-compiler foreign entries use the sparse reference and the larger relative/one-tick allowance. Exclude foreign times below 0.015 s. The current cached snapshot has 25 C++ rivals: base 104 KB passes time at 1/26. Go has no current-compiler rival, so fallback to one Go 1.3 result gives base time 1/2 and memory 2/2 (both pass), compact 280 KB time alone 1/2. Java has 13 Java 1.8 rivals: combined base time 4/14, memory 6/14 passes both. Python has 18 exact CPython rivals, so ordinary family ranking among 32 Python/PyPy rivals applies: combined base 520 KB passes time alone 6/33. Their old stars are removed; Accepted measurements remain paired with their own IDs.

Rust has no foreign submission even after same-language fallback. Individual qualitative reviews compare both unchanged Rust sources with the exact Accepted C++ reference and validate linear calendar arithmetic, tie handling and bounded parsing/storage. This is algorithm review, not an invented numeric place; the base uses O(I) input storage whereas compact Rust streams. Both Rust alternatives are retained without a rating-failure star.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1759_implementation.cpp](1759_implementation.cpp) | G++ 13.2 x64 | implementation | O(n) | AC | 0.015 s | 104 KB | 11328292 |
| [1759_implementation.go](1759_implementation.go) | Go 1.14 x64 | implementation | O(n) | AC | 0.031 s | 1128 KB | 11289591 |
| [1759_implementation.java](1759_implementation.java) | Java 1.8 | implementation | O(n) | AC | 0.125 s | 1800 KB | 11328293 |
| [1759_implementation.py](1759_implementation.py) | Python 3.12 x64 | implementation | O(n) | AC | 0.093 s | 520 KB | 11328294 |
| [1759_implementation.rs](1759_implementation.rs) | Rust 1.75 x64 | implementation | O(n) | AC | 0.031 s | 232 KB | 11289594 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1759_implementation_optimized.go](1759_implementation_optimized.go) | Go 1.14 x64 | implementation | O(n) | AC | 0.031 s | 280 KB | 11315254 |
| [1759_implementation_optimized.rs](1759_implementation_optimized.rs) | Rust 1.75 x64 | implementation | O(n) | AC | 0.046 s | 52 KB | 11315247 |
