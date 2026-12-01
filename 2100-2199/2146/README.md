# 2146. Smallest circular period after at most k letter changes

[Timus 2146](https://acm.timus.ru/problem.aspx?space=1&num=2146) · difficulty 641 · strings

Original problem by Valentin Zuev, from the Ural Team Programming Contest 2019.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

A drum has n sectors in a circle, each with a lowercase letter. It has
period p when every sector matches the one p positions further around.
Change at most k letters so that the smallest period is as small as
possible, and print that period and the new drum. Any optimal drum is
accepted. The limits are 5 seconds and 256 MB.

## Input

First line:integers n,k with 1≤n≤100000 and 0≤k≤n. Second line:EXACTLY n lowercase LATIN letters a..z. The input starts at a fixed marked sector and proceeds clockwise. Sector positions keep their identities when letters change.

## Output

First line:the smallest achievable POSITIVE circular period. Second line:exactly n lowercase LATIN letters after at most k changes, starting at the SAME marked sector and in the SAME clockwise direction as input. A rotation or reversal is not a free relabeling. Fewer than k edits are allowed; any optimal repaired string is valid.

## Checking

Local checker.py reads two whitespace-separated output tokens, compares the numeric period to the stored/reference optimum, verifies length n and Latin a..z, counts position-by-position changes≤k, and verifies that the output string's SMALLEST circular period equals the printed period. It accepts alternative optimal repairs/ties, not an exact copy of the reference string. It does not independently establish the original input's optimum; stored/reference period values therefore need independent validation. Token whitespace is more permissive than the required two-line layout. No floating tolerance.

## Examples

### Example 1

Input:

```
6 3
axcybz
```

Output:

```
3
abcabc
```

### Example 2

Input:

```
4 1
abaa
```

Output:

```
1
aaaa
```

### Example 3

Input:

```
4 0
aaba
```

Output:

```
4
aaba
```

## Solution

On a circle, periods p and n give the period gcd(p, n), so the smallest
period always divides n and only the divisors of n need to be tried. For
a divisor d the sectors split into d classes of positions with the same
remainder modulo d, and period d means each class has one letter. The
cheapest way keeps the most frequent letter of each class, so the
number of changes is n minus the sum of those frequencies.

The divisors are tried from the smallest, and the first one with at most
k changes is the answer, with every class filled with its most frequent
letter. That drum cannot have a smaller period d′: it would then be a
drum with period d′ at most k changes away, and d′ would have been
accepted first. Counting the letters takes O(n) per divisor, and n ≤ 10⁵
has at most 128 divisors.

Own example 1 uses classes "ay","xb","cz" for d=3; choosing a,b,c gives abcabc with three changes. Six distinct input letters need five changes for d=1 and four for d=2, so d=3 is optimal. Own example 2,abaa with one edit, becomes aaaa; example 3,aaba with zero edits, keeps circular period 4.

Write τ(n) for the NUMBER OF POSITIVE DIVISORS (the old d(n)), and I for input bytes. Complete time is O(I+n*τ(n)) for the FIXED 26-letter alphabet, including scanning candidate integers, reconstruction and output; explicit alphabet factors are constant. Counting one divisor uses O(n+26 d), and Python set/count may scan each class for up to 26 distinct letters, still O(26 n). An independent full divisor sieve verifies max τ(n)=128 for ALL n≤100000, including 83160; this is a bound, not a runtime guarantee.

Basic C++/Go/Java/Rust keep 26 d integer counters plus d chosen letters and n input/output letters:O(26 n+n) live auxiliary storage, with full-input Rust additionally O(I). Basic Python has no 26 d counter matrix:it retains full input, strided class strings, distinct-letter sets, d chosen characters and output repetition, O(I+n) peak. Optimized Go and Rust also retain COMPLETE input (ReadAll/String), not a streaming reader, plus a reusable n/2-byte pattern and bounded writer buffers:O(I+n+26). Optimized Java uses n drum bytes, n/2 pattern bytes,26 integer counters and bounded input/output streams:O(n+26). Optimized Python retains full byte input, pattern n/2, a temporary class slice and repeated output bytes, O(I+n) including temporaries.

Optimized C++ actually reserves drum[100001] and pattern[50000], with 26 counters. This is O(MAX_LENGTH+26) allocated storage for fixed MAX_LENGTH=100000, becoming O(n) when the input bound scales; it is not O(d) actual allocation for a tiny divisor. Every proper divisor is≤n/2, so the pattern buffer suffices; n=1 bypasses repair and prints the original. None of the optimized WHOLE programs is constant-space just because its counters are reused. All ten Accepted source bytes/comments and five simple versions remain unchanged.

## Optimized solutions

The optimized native versions reuse one 26-entry alphabet counter table for one rotation class at a time, instead of storing all 26 d counters together. Changes from completed classes are nonnegative, so a divisor can be abandoned once their sum exceeds k. They only repair proper divisors≤n/2; if none works, n with the ORIGINAL string is always feasible. The first feasible divisor's reconstruction cannot have smaller fundamental period, because that would give a previously feasible smaller divisor. Different tie-breaking among most-frequent letters is valid.

C++ prints pattern chunks directly. Go uses ioutil.ReadAll and an input slice, a reusable half-length pattern and bufio.Writer; Rust uses a retained String, byte slices, one 26-u32 table and BufWriter. Java uses BufferedInputStream, fixed byte arrays and BufferedOutputStream. Python's optimized version uses strided BYTE slices, a constant-class shortcut and byte-string count operations rather than the base Unicode string implementation; it still allocates whole output repetition. These change storage/constants and early rejection, not the O(I+n*τ(n)) bound.

Paired Accepted observations remain:C++0.046 s/10404 KB →0.031 s/264 KB; Go 0.203 s/51504 KB →0.031 s/1360 KB; Java 0.156 s/15172 KB →0.109 s/680 KB; Python 1.375 s/2528 KB →1.046 s/924 KB; Rust 0.109 s/20756 KB →0.031 s/368 KB. All submission IDs stay paired with their own measurements in the tables. Timing observations do not prove a portable causal speedup.

## Language notes

Use the shared [rating criteria](../../RATING_CRITERIA.md):ordinary top 10 OR top 15% for all families, shared ties and rounded-up percentages. EXACT-compiler 1–10 foreign rivals REPLACE ranks with reference 1/2/3,15% slack and at least one displayed tick. OUR memory<1024 KB waives memory, otherwise BOTH apply. Exclude our author and foreign times below 0.015 s BEFORE selecting cohorts; floor only our faster times. No first-place,30%-gain,ID/date or empty-cohort admission rule.

Go DOES have ONE exact 1.14 rival#10539065 at 0.156 s/2472 KB:limits 0.17940 s/2842.80 KB; optimized 0.031 s/1360 KB passes BOTH, while basic 0.203 s/51504 KB fails. Java has FIVE exact 1.8 rivals:THIRD#9358566 at 0.218 s/12248 KB gives 0.25070 s/14085.20 KB; basic 0.156 s/15172 KB fails memory, optimized 680 KB passes time only. C++ optimized 264 KB passes time 2/42; basic 10404 KB passes time 8/42 but fails memory 31/42. Python optimized 924 KB uses time only,3/21; basic 2528 KB passes BOTH time 5/21 and memory 7/21, already covering its fast set without a duplicate. The obsolete Python second-place/memory-improvement explanation is removed.

Rust has ZERO foreign submissions even across old compilers. Numerical ranking remains UNKNOWN, not a proved failure or invented first place. Its selected optimized exact Accepted#11317237 at 0.031 s/368 KB has source-bound qualitative algorithm approval against exact Accepted C++ optimized#11317091; the complete current contract is individually revalidated in the private ledger. The existing Rust star is retained to mark the unresolved numerical comparison, with no claim of a known threshold failure. Basic Rust remains for teaching. Paired metrics and source identities are unchanged.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|---|
| [2146_strings.cpp](2146_strings.cpp) | G++ 13.2 x64 | strings | O(I+n*τ(n)) | AC | 0.046 s | 10404 KB | 11318161 |
| [2146_strings.go](2146_strings.go) | Go 1.14 x64 | strings | O(I+n*τ(n)) | AC | 0.203 s | 51504 KB | 11322045 |
| [2146_strings.java](2146_strings.java) | Java 1.8 | strings | O(I+n*τ(n)) | AC | 0.156 s | 15172 KB | 11318171 |
| [2146_strings.py](2146_strings.py) | Python 3.12 x64 | strings | O(I+n*τ(n)) | AC | 1.375 s | 2528 KB | 11322046 |
| [2146_strings.rs](2146_strings.rs) | Rust 1.75 x64 | strings | O(I+n*τ(n)) | AC | 0.109 s | 20756 KB | 11322048 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|---|
| [2146_strings_optimized.cpp](2146_strings_optimized.cpp) | G++ 13.2 x64 | strings | O(I+n*τ(n)) | AC | 0.031 s | 264 KB | 11317091 |
| [2146_strings_optimized.go](2146_strings_optimized.go) | Go 1.14 x64 | strings | O(I+n*τ(n)) | AC | 0.031 s | 1360 KB | 11317238 |
| [2146_strings_optimized.java](2146_strings_optimized.java) | Java 1.8 | strings | O(I+n*τ(n)) | AC | 0.109 s | 680 KB | 11317242 |
| [2146_strings_optimized.py](2146_strings_optimized.py) | Python 3.12 x64 | strings | O(I+n*τ(n)) | AC | 1.046 s | 924 KB | 11317245 |
| [2146_strings_optimized.rs](2146_strings_optimized.rs) \* | Rust 1.75 x64 | strings | O(I+n*τ(n)) | AC | 0.031 s | 368 KB | 11317237 |

\* Rust has no foreign comparison sample:the numerical target is unknown. Its optimized source has source-bound qualitative approval; the existing marker is retained without asserting a numerical failure.
