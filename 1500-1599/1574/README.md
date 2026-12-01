# 1574. Mathematicians and Brackets

[Timus 1574](https://acm.timus.ru/problem.aspx?space=1&num=1574) · difficulty 353 · strings

Original problem by Alexander Toropov, from the USU Junior Contest (the Fourteenth Open Team Programming Contest for Schoolchildren of the Sverdlovsk Region), October 2007.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

Given a nonempty string of round brackets, with length 1 ≤ n ≤ 100000, count its cyclic cuts that produce a correct bracket sequence. A sequence is correct when the total number of opening and closing brackets is equal and every prefix has at least as many openings as closings. Cuts by 0 through n−1 positions count separately, including cuts that produce identical strings.

Time limit: 1 second. Memory limit: 64 MB.

## Input

The line of brackets.

## Output

The number of such shifts.

## Checking

Repository tests compare the complete output text, ignoring only trailing whitespace. Preserve meaningful spaces, line breaks, case and punctuation.

## Examples

### Example 1

Input:

```
)((())
```

Output:

```
1
```

### Example 2

Input:

```
(())(())
```

Output:

```
2
```

### Example 3

Input:

```
(()())
```

Output:

```
1
```

## Solution

Let p(j) be the balance after the first j characters, with p(0)=0. A rotation preserves total balance, so p(n)≠0 gives zero answers. Assume p(n)=0 and cut after i characters, 0≤i<n. For a rotated prefix of length t, its balance is p(i+t)−p(i) when t≤n−i. After wrapping past the original end it is p(n)−p(i)+p(i+t−n)=p(i+t−n)−p(i). Thus the original prefix index changes across the wrap, but every possible prefix is compared with p(i). All rotated balances are nonnegative exactly when p(i) is a global minimum.

Count minimum balances among p(0),…,p(n−1). Equivalently, count p(1),…,p(n), because p(0)=p(n) and those endpoints represent the same cyclic cut; count only one of them. The minimum and its occurrence count can be maintained online in O(n) time. Simple C++/Go/Java already do this while retaining the input string, O(n) input storage and O(1) numeric state. Simple Python and Rust materialize prefix arrays, O(n) extra storage. Distinct buffered variants stream without an n-cell array; Java uses 16384-byte blocks and Python 4096-byte blocks.

- a line such as `(())(())` gives the same correct line by two different
  shifts, and both count (the second example);
- the shift by zero counts too (the third example);
- an unbalanced line has no answer but 0, even when a shift keeps every
  balance non-negative (tests 04, 05).

## Optimized solutions

`1574_strings_optimized.java` uses the same online balance/minimum/count algorithm as simple Java. The simple version retains a String read by BufferedReader and has no prefix array; the distinct source reads 16384-byte blocks without retaining the bracket string. New minima reset the counter and equal minima increment it, with total nonzero giving zero. Both remain O(n) time, while the distinct source uses a fixed input buffer. The prefix-array teaching implementations are Python and Rust.

Exact Java 1.8 Accepted #11327330 remains 0.109 s / 560 KB. The saved 20 November 2026 comparison recorded time 5/22 and memory 2/22; below 1024 KB only time is tested, so the shared target qualifies it without a Java star. The earlier #11325019 at 0.125 s / 480 KB is a separate historical pair. These explicitly bound figures replace the unsupported conflicting Chinese 13/22 rank.

- `1574_strings_optimized.java`: 0.109 s / 560 KB; retained teaching base `1574_strings.java`: 0.125 s / 1196 KB.

`1574_strings_optimized.py` keeps the online minimum-prefix counter but reads fixed 4096-byte blocks. It retains no complete input string or prefix array, taking O(n) time and O(B) buffer storage for B=4096 plus bounded counters; it flushes before direct exit. The simple Python prefix-array implementation remains. Simple Java retains a line while counting online, and optimized Java streams blocks as described above.

Exact-source CPython 3.12 Accepted #11326664: 0.093 s / 676 KB. Comparison saved 2026-11-20 on the current language-family compiler cohort: time rank 1/45, memory rank 9/45. Below 1024 KB, strict admission uses time only.

- `1574_strings_optimized.py`: 0.093 s / 676 KB; retained teaching base `1574_strings.py` (Python 3.12 x64): 0.093 s / 5252 KB; time change +0.0%; memory change -87.1%.

`1574_strings_optimized.cpp`. Keep the exact online minimum-prefix-balance count. Read brackets in 16 KiB blocks with fread instead of one locked getchar call per character. A new lower balance resets the count to one; an equal minimum increments it. Ignore non-bracket separators as before, and output zero unless the final balance is zero. The nonempty full-length prefix represents the cyclic cut at the start. Time O(n), fixed auxiliary storage.

Exact-source Accepted #11326997: 0.015 s / 92 KB. Saved G++ 13.2 sample, 2026-11-20: time rank 1/58, memory rank 1/56. Teaching sources remain unchanged.

Earlier documented Python measurement: Compared with `1574_strings.py`: time 0.093 s → 0.14 s; memory 5252 KB → 1 412 KB.

The C++, Go and Rust variants count occurrences of the minimum prefix balance while reading the input. When a lower balance appears, reset the count to one. Count the prefixes of lengths 1 through n. When the final balance is zero, the length-n prefix replaces the empty prefix and the two represent the same cyclic cut. C++ uses buffered standard I/O, Go reads fixed-size blocks and Rust reads through the standard input buffer. Each takes O(n) time and O(1) extra space.

## Language notes

Use the shared [rating criteria](../../RATING_CRITERIA.md): top ten or top 15% for all five families; below 1024 KB compare time only. With 1–10 eligible rivals on the exact compiler, replace ranks by the robust first/second/third reference and the 15% allowance, with at least one displayed timer tick for time. Rival runs below 0.015 s are excluded before cohort selection; a candidate time below 0.015 s is instead floored to 0.015 s. Ties share a rank. A 30% improvement or a separate first-place language target is not a current admission route.

Current fast coverage uses unchanged optimized C++/Java/Python and qualifying simple Rust; Go has a source-bound qualitative approval of its unchanged optimized program without an eligible numerical rank. Separate simple Java/Python remain teaching sources and lose obsolete optimization-target stars. The existing optimized Go unresolved marker is retained. Every table pair remains its own exact Accepted measurement; no identical source copies are created.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1574_strings.cpp](1574_strings.cpp) | G++ 13.2 x64 | strings | O(n) | AC | 0.031 s | 500 KB | 11287829 |
| [1574_strings.go](1574_strings.go) | Go 1.14 x64 | strings | O(n) | AC | 0.031 s | 1768 KB | 11287832 |
| [1574_strings.java](1574_strings.java) | Java 1.8 | strings | O(n) | AC | 0.125 s | 1196 KB | 11287835 |
| [1574_strings.py](1574_strings.py) | Python 3.12 x64 | strings | O(n) | AC | 0.093 s | 5252 KB | 11287834 |
| [1574_strings.rs](1574_strings.rs) | Rust 1.75 x64 | strings | O(n) | AC | 0.046 s | 2068 KB | 11287836 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1574_strings_optimized.cpp](1574_strings_optimized.cpp) | G++ 13.2 x64 | strings | O(n) | AC | 0.015 s | 92 KB | 11326997 |
| [1574_strings_optimized.go](1574_strings_optimized.go) \* | Go 1.14 x64 | strings | O(n) | AC | 0.031 s | 824 KB | 11310380 |
| [1574_strings_optimized.rs](1574_strings_optimized.rs) | Rust 1.75 x64 | strings | O(n) | AC | 0.015 s | 208 KB | 11310379 |
| [1574_strings_optimized.java](1574_strings_optimized.java) | Java 1.8 | strings | O(N) time; O(1) auxiliary space | AC | 0.109 s | 560 KB | 11327330 |
| [1574_strings_optimized.py](1574_strings_optimized.py) | Python 3.12 x64 | strings | O(N) time; O(B) buffer space | AC | 0.093 s | 676 KB | 11326664 |

\* Accepted; optimized Go has no eligible numerical comparison. Its exact-source qualitative approval gives algorithmic coverage without a numerical rank; the existing unresolved marker is retained.
