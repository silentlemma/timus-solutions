# 1718. Rejudge

[Timus 1718](https://acm.timus.ru/problem.aspx?space=1&num=1718) · difficulty 309 · implementation

Original problem by Alexander Ipatov, prepared by Alex Samsonov, from the NEERC 2009 Eastern Subregional Contest.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

Time limit: 0.5 seconds. Memory limit: 64 MB.

A problem had seven tests. Ten new tests were added after them, then
test 6 was removed, and all earlier solutions are rejudged. Each
author whose list of changed verdicts is not empty gets a letter.
Given the old verdicts, find the least and the greatest possible
number of letters.

## Input

First n (1≤n≤1000) is the number of submissions, not distinct authors. Each of the next n lines contains a nonempty author name of at most 30 characters and its old verdict. Names use Latin letters, digits, underscore, round parentheses and square brackets; distinct authors never have names differing only by letter case. Names contain no spaces and are used exactly as supplied.

AC means all seven old tests passed. CE means compilation failed and no test ran. ML X, TL X and WA X (1≤X≤7) mean all earlier tests passed and test X was the first failure, respectively memory limit, time limit or wrong answer. Test number is part of a verdict: WA 7 and WA 6 differ even though the failure kind agrees.

## Output

Print two integers in order: the minimum and maximum possible numbers of distinct authors receiving letters. An author receives one letter if at least one of their submissions changes verdict. Thus 0≤minimum≤maximum≤number of distinct authors≤n.

## Checking

The manifest uses `judging: tokens`: exactly two decimal integer tokens, minimum first and maximum second. Separating whitespace and final newlines are ignored; extra/missing tokens, swapped unequal counts, added signs or leading zeroes do not match. Independent checks simulate old test outcomes, delete old test 6, append ten new outcomes and recompute the first failing test before enumerating possible author-letter sets. This does not assume the source’s forced/optional classification. Our example includes an author in both categories but counts one letter; the previous example remains test 10.

## Examples

### Example 1

Input:

```
7
A_(1) WA 7
A_(1) AC
B[2] TL 6
B[2] ML 2
C_3 CE
D4 AC
E5 WA 5
```

Output:

```
1 3
```

## Solution

After the change, tests 1 … 5 stay, old test 7 becomes test 6, and the
new tests are 7 … 16. Each old verdict either surely changes, may
change, or surely stays:

- CE and failures on tests 1 … 5 stay, as the same tests come first;
- a failure on test 7 must change: that test is now number 6, so at
  best the verdict reads 6 instead of 7;
- AC may change, as a new test can fail, and a failure on test 6 may
  change, as that test is gone and the run continues to old test 7.
  If the run fails old test 7 the same way, the verdict stays the
  same, since that test is now number 6.

So the least number of letters is the number of authors with a failure
on test 7. The greatest adds those with an AC or a failure on test 6.
Names are counted in sets: `O(n log n)` in C++, expected `O(n)` otherwise.

Pitfalls:

- an author counts once, however many solutions change;
- a failure on old test 6 can keep exactly the same verdict, so it does
  not force a letter;
- names hold brackets and parentheses, but no spaces, so reading words
  works.

The maximum is the size of the UNION of mandatory and optional author sets, not the sum of their sizes. Python explicitly forms must|may; the other teaching files put mandatory authors into the possible set too. Repeated submissions therefore do not duplicate letters.

Let H≤30 be name length, d≤n distinct authors and I physical input bytes. Teaching C++ uses two ordered std::set trees: O(nH log(d+1)) time and O(dH) stored names/nodes. Hash-based Go/Java/Python/Rust use expected O(nH) time; table O(n) abbreviates this expected bound with H fixed. Without constant-time lookup assumptions, a conservative collision-dependent upper bound is O(n²H); no unconditional worst-case linear claim is made. All sets use O(dH) name payload or references plus O(d) entries/buckets. Go owns scanned strings; Java retains complete StringBuilder/tokenizer input and String keys. Python retains split tokens and creates a temporary union set; Rust borrows names from its retained input String. Full-input versions therefore use O(I+dH+n) total storage, with fixed parser buffers and output scalars additionally.

For sorting versions let m≤n be records whose verdict might change. Runtime is O(I+mH log(m+1)); each equal-name group contributes at most one letter, mandatory when any record is mandatory. C++ keeps NUL-terminated names in a byte vector and offsets in a fixed 1000-record array; offsets survive vector reallocations, and removing a rejected name shrinks logical size but not necessarily capacity. Its storage is O(nH+MAX_RECORDS), plus sorting stack. Rust retains I bytes and at most m borrowed-name/bool tuples, with unstable-sort stack: O(I+m). Go preallocates 1000 records of 30 name bytes plus one bool (31000-byte payload),4096 input bytes and 16 output bytes: 35112 fixed payload bytes even for n=1, plus scalars/stack. Zero padding distinguishes proper-prefix names because allowed name characters are nonzero ASCII. Length 30 exactly fits, and at most 1000 relevant records fit the array. Counts≤1000 require at most 10 output bytes including one space and newline.

## Optimized solutions

C++, Go and Rust filter out unchanged verdicts, sort the remaining records by author and count each group once. A group is mandatory if any record in it is mandatory. C++ keeps offsets into a name buffer, Rust borrows name slices from the input and Go stores each name in a fixed 30-byte field.

Paired measurements of the unchanged sources: C++ #11289295 (0.015 s /596 KB) to #11310341 (0.015 s /204 KB),392 KB lower memory with tied displayed time. Go #11289298 (0.031 s /1344 KB) to #11310848 (0.015 s /916 KB),428 KB lower. Rust #11289303 (0.046 s /532 KB) to #11310402 (0.031 s /360 KB),172 KB lower. Each time/memory pair is from its own Accepted. The one-tick Go/Rust differences do not by themselves prove an algorithmic speedup: sorting trades expected-linear hash insertion for O(m log m) comparisons while reducing allocation and per-author container overhead. Fixed-capacity Go also reserves its maximum arrays on tiny inputs. Java and Python already qualify using their existing simple files, so identical optimized copies are unnecessary.

## Language notes

Use the shared [rating criteria](../../RATING_CRITERIA.md). C++ both sources below 1024 KB compare time alone, rank 1/40. Java 1140 KB compares both, time 1/30 and memory 7/30 pass top 10. CPython has 4 exact-version rival submissions; third #11148170 (0.078 s /1052 KB) yields time limit 0.093 s. Our 0.078 s /724 KB passes time alone: its simple-file asterisk is obsolete and removed, with no source or measurement change. Ordinary top 10/top 15% is not an alternative to the sparse override.

Go has one exact rival #10237008 (0.031 s /1284 KB), time limit 0.046 s. The base 0.031 s /1344 KB passes both this and 1476.60 KB; sorting 0.015 s /916 KB compares time only and passes. Rust has no eligible rival after same-family compiler fallback, so its numerical ranking is unknown. The unchanged Rust sorting candidate has an individual qualitative approval against the unchanged exact Accepted C++ sorting reference, revalidated for the current contract in the private ledger. Its existing star is retained under the unknown-rating rule, not a claim of measured failure or first place.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1718_implementation.cpp](1718_implementation.cpp) | G++ 13.2 x64 | implementation | O(n log n) | AC | 0.015 s | 596 KB | 11289295 |
| [1718_implementation.go](1718_implementation.go) | Go 1.14 x64 | implementation | O(n) | AC | 0.031 s | 1344 KB | 11289298 |
| [1718_implementation.java](1718_implementation.java) | Java 1.8 | implementation | O(n) | AC | 0.078 s | 1140 KB | 11289301 |
| [1718_implementation.py](1718_implementation.py) | Python 3.12 x64 | implementation | O(n) | AC | 0.078 s | 724 KB | 11289299 |
| [1718_implementation.rs](1718_implementation.rs) | Rust 1.75 x64 | implementation | O(n) | AC | 0.046 s | 532 KB | 11289303 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1718_sorting.cpp](1718_sorting.cpp) | G++ 13.2 x64 | sorting | O(n log n) | AC | 0.015 s | 204 KB | 11310341 |
| [1718_sorting.rs](1718_sorting.rs) \* | Rust 1.75 x64 | sorting | O(n log n) | AC | 0.031 s | 360 KB | 11310402 |
| [1718_sorting.go](1718_sorting.go) | Go 1.14 x64 | sorting | O(n log n) | AC | 0.015 s | 916 KB | 11310848 |

\* Accepted; no eligible rival establishes the Rust sorting source’s numerical target. Its qualitative source review is recorded separately; the existing Rust marker is retained.
