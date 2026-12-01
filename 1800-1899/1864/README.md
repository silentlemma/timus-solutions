# 1864. Get-Together at Den's

[Timus 1864](https://acm.timus.ru/problem.aspx?space=1&num=1864) · difficulty 177 · math

Original problem: folklore (prepared by Daniil Ayzenshteyn), from the Open Ural FU Championship, 2011.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

**Current source verification.** The current solution tables below now use source-verified Accepted receipts for the revised files. Earlier review notes mentioning pending submissions or historical table pairs describe the checkpoint before resubmission; those pending-Accepted statements are superseded by this verification. Time and memory in each current row come from its single listed submission. Separate simple versions are retained for clarity and are not optimization targets.

## Task

n friends came to Den's place; friend i bought aᵢ litres of juice, and
everybody, Den included, drank the same amount. Den then pays
100 roubles for the juice drunk by people who had not bought it, shared
fairly among the friends who bought more than they drank. How many
roubles does each friend get, rounded down?

Time limit: 1.0 second. Memory limit: 64 MB.

## Input

n (2 ≤ n ≤ 100), then a₁, …, aₙ (0 ≤ aᵢ ≤ 100) with a positive sum.

## Output

The roubles of every friend, rounded down.

## Checking

Repository tests compare the output tokens exactly; whitespace between tokens is insignificant.

## Examples

### Example 1

Input:

```
4
9 6 1 4
```

Output:

```
71 28 0 0
```

### Example 2

Input:

```
2
6 9
```

Output:

```
20 80
```

## Solution

Let S be the total juice and c=S/(n+1) each person's consumption, including Den. Friend i supplies max(0,a_i-c) litres for others; Den's 100 roubles are shared proportionally to those positive amounts. Multiply by n+1 to compute exact integer credits e_i=max(0,a_i(n+1)-S). The answer is floor(100 e_i/D), D=sum(e_i). Before clipping, sum(a_i(n+1)-S)=S>0, so D≥S>0. No division by zero is possible. Rounding each share down may leave undistributed money; do not adjust answers to sum to 100.

The simple C++/Go/Java/Rust programs compute S, all credits and their common denominator once: O(n) time, O(n) auxiliary storage for arrays/vectors and any retained output. Simple Python recomputes sum(over) inside the generator for EVERY answer; n sums of n credits make O(n²) time, still O(n) stored values. It is a correct teaching version and remains. Python and simple Rust also retain whole input: O(n+I) peak space and O(I) reading time for I input bytes. Stored magnitudes are bounded by the statement, so this is a fixed-word arithmetic model.

Here S≤10000, a_i(n+1)≤10100, each credit≤10100 and D≤(n+1)S≤1010000. Each numerator 100 e_i≤1010000, so signed 32-bit arithmetic suffices; i64 ports are also safe. Since each e_i≤D, every answer is 0..100. Zero purchases and purchases exactly equal to consumption receive zero.

In the own first example S=20, each of five people drinks 4. Positive surpluses are 5 and 2 litres; payouts floor(500/7)=71 and floor(200/7)=28, with two zeros and one rouble left. In the second, S=15 and each drinks 5: surpluses 1 and 4 yield 20 and 80. Den also drinks; omitting him changes the allocation.

## Optimized solutions

All compact versions use the same exact credit formula. Java reads integer digits directly through System.in.read(), with no explicit token buffer or Scanner regular expressions. It reuses bought[] for credits and writes at most four bytes per friend (0..100 plus a separator) into a 4n-byte array, then makes one output write. Only its parser comment changed in this review: executable tokens are unchanged, but Accepted 11327834 and 0.093 s/368 KB refer to the previous bytes; a fresh exact-source Accepted is required. Its unstarred historical row is correct under the common time target, not a separate first-place target.

C++ replaces two dynamic vectors with two fixed 100-entry int arrays. Rust reuses one fixed 100-entry i64 array for purchases and credits, reads/writes through C getchar/putchar and returns normally; existing safety comments remain. Those explicit arrays use 800 bytes on the recorded x64 compilers plus constant state, so auxiliary storage is O(1) with the fixed 100-friend capacity; time remains O(n). They do not allocate an n-sized input/output String.

The compact Go parser refills 256 bytes, retains a local cursor within a digit run, reuses the purchased-amount array for credits and appends numeric output with complete writes. Its arrays/output still take O(n) space. Both compact Python programs cache the common denominator once, reducing the basic O(n²) calculation to O(n), but retain O(n+I) values/input/output. The older PyPy source flushes stdout before os._exit(0); the CPython parsing version flushes stdout AND stderr. These shutdown choices do not change the mathematical result or guarantee a portable speed benefit.

Historical pairs stay separate: C++ 0.015 s/192 KB → 0.015 s/104 KB; Go 0.031 s/1116 KB → 0.015 s/804 KB; Java 0.125 s/1720 KB → 0.093 s/368 KB; Rust 0.031 s/236 KB → 0.046 s/48 KB. Python base CPython 0.093 s/412 KB → compact PyPy 0.140 s/212 KB changes both source and runtime and is slower in that pair; the distinct CPython compact is 0.062 s/640 KB. Rust is also smaller but slower; C++ ties. All meaningful simple versions and both distinct Python alternatives remain. A measured 30% improvement is historical information, not a current admission rule.

## Language notes

The common [rating criteria](../../RATING_CRITERIA.md) apply to all languages: top ten OR top 15%, with only time checked below 1024 KB. For 1–10 eligible exact-compiler rivals use the prescribed first/second/third reference with 15% regression and at least one displayed time tick instead of ranks. Exclude foreign times below 0.015 s before choosing the cohort; do not floor those rivals into the sample. Historical compiler fallback is explicit. Simple files are retained for clarity even when they miss the fast target.

C++ has 59 eligible current rivals: both time 1/60 at 192/104 KB pass by time. Go has two exact rivals; second 9276682 at 0.015 s/964 KB yields 0.031 s cap and 1108.60 KB when memory matters. Base 0.031 s/1116 KB fails memory; compact 0.015 s/804 KB needs only time and passes. Java has 58 current rivals: compact time 7/59 at 368 KB passes; base time 34/59 and memory 38/59 at 1720 KB fails. The compact Java comment revision still needs its own new Accepted; no old evidence is transferred to the changed bytes.

CPython has nine exact rivals. Third 11089049 at 0.078 s/428 KB gives max(0.08970,0.093)=0.093 s: both base 0.093 s/412 KB and compact 0.062 s/640 KB pass time alone. PyPy has ten exact rivals: third 10749056 at 0.109 s/292 KB gives 0.12535 s cap; the retained 0.140 s/212 KB variant fails time and keeps its asterisk despite low memory. Therefore the family is covered by CPython, and the PyPy alternative remains marked honestly.

Rust has no current rival but two historical rivals, Rust 1.25 and 1.58 x64. Ordinary fallback time ranks 2/3 and 3/3 pass top ten; at 236/48 KB memory is ignored. This is a recorded old-compiler comparison, not absent-data approval or a 30% exception. All Accepted IDs and metric pairs remain unchanged. The saved cohorts were fetched at different dates; no single snapshot date is invented.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1864_math.cpp](1864_math.cpp) | G++ 13.2 x64 | math | O(n) time; O(n) space | AC | 0.015 s | 192 KB | 11304246 |
| [1864_math.go](1864_math.go) | Go 1.14 x64 | math | O(n) time; O(n) space | AC | 0.031 s | 1116 KB | 11290890 |
| [1864_math.java](1864_math.java) | Java 1.8 | math | O(n) time; O(n) space | AC | 0.125 s | 1720 KB | 11290894 |
| [1864_math.py](1864_math.py) | Python 3.12 x64 | math | O(n²) time; O(n+I) space | AC | 0.093 s | 412 KB | 11290893 |
| [1864_math.rs](1864_math.rs) | Rust 1.75 x64 | math | O(n) time; O(n+I) space | AC | 0.031 s | 236 KB | 11304247 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1864_math_optimized.cpp](1864_math_optimized.cpp) | G++ 13.2 x64 | math | O(n) time; O(1) space | AC | 0.015 s | 104 KB | 11307321 |
| [1864_math_optimized.java](1864_math_optimized.java) | Java 1.8 | math | O(n) time; O(n) space | AC | 0.093 s | 364 KB | 11334001 |
| [1864_math_optimized.py](1864_math_optimized.py) \* | PyPy 3.10 x64 | math | O(n) time; O(n+I) space | AC | 0.14 s | 212 KB | 11325076 |
| [1864_math_optimized.rs](1864_math_optimized.rs) | Rust 1.75 x64 | math | O(n) time; O(1) space | AC | 0.046 s | 48 KB | 11325116 |
| [1864_math_parsing_implementation_optimized.py](1864_math_parsing_implementation_optimized.py) | Python 3.12 x64 | math, parsing, implementation | O(n) time; O(n+I) space | AC | 0.062 s | 640 KB | 11329018 |
| [1864_parsing_optimized.go](1864_parsing_optimized.go) | Go 1.14 x64 | parsing | O(n) time; O(n) space | AC | 0.015 s | 804 KB | 11329136 |

\* Accepted; the rating target under [RATING_CRITERIA.md](../../RATING_CRITERIA.md) is not yet met. This version may be optimized further.
