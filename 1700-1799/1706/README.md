# 1706. Cipher Message 2

[Timus 1706](https://acm.timus.ru/problem.aspx?space=1&num=1706) · difficulty 674 · strings

Original problem by Dmitry Ivankov, from the Thirteenth Ural Championship in Sports Programming, April 4, 2009.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

Take a string s of length n and a key k < n. For every position i,
look at the k characters starting at i, wrapping around to the start
of s when the end is reached, and count the distinct non-empty
substrings of that window. Print the n counts.

Time limit: 3 seconds. Memory limit: 64 MB.

## Input

k (1 ≤ k ≤ 1000) on the first line, s on the second: lowercase Latin
letters, its length n with k < n ≤ 4000.

## Output

The n counts, separated by spaces.

## Checking

The manifest uses `judging: tokens`. It compares exactly n decimal count tokens in circular start order, ignoring separating whitespace and final newlines. Different order, missing/extra counts, leading zeroes or added plus signs do not match the reference tokens; no floating-point tolerance is used. Separate local checks enumerate substring sets on small windows and use an independent suffix automaton for larger windows. The displayed example is our own; the former one remains test 13.

## Examples

### Example 1

Input:

```
3
aabca
```

Output:

```
5 6 6 5 3
```

## Solution

Repeat s so that every window is a plain slice [a, a + k). Count each
distinct substring of a window at its leftmost start j. Starting at j,
the window holds the lengths 1 … a + k − j, and a length is already
taken exactly when some earlier start j′ of the window, a ≤ j′ < j,
shares at least that many characters with j. So the window's count is
the sum over j of max(0, a+k-j-best[j]), where best[j] is the
longest common prefix of j with an earlier start in the window.

Precisely, a window contributes `sum(max(0, a+k-j-best[j]) for j in range(a,a+k))`. Clamp each entire difference, not best[j] itself. A matching prefix may extend beyond the window: if only one character remains but best[j] is 2, the new contribution is 0, not−1. Equivalently cap the duplicate length at the remaining suffix length. The first start has no earlier start and best[a]=0.

Auxiliary storage in the teaching versions: four text copies, common[k], best[n+3 k] and n answers, hence O(n+k) entries plus input and output text. C++/Java use 32-bit common/best with 64-bit answers; current x64 Go/Rust use native-width prefix entries, and Python lists hold references/integers rather than packed cells. Java also retains input/repeated StringBuilders, character arrays and the formatted answer; Python and teaching Rust build output strings, while C++/Go print through stdio/buffers. For B output characters use O(n+k+B) total storage; every answer≤k(k+1)/2≤500500 has at most 6 digits, so B≤7 n here.

Optimized Rust allocates a tape of M=n+2 k−2 bytes, k u16 prefix lengths, M u16 maxima and n u32 answers, plus input and BufWriter. Its fused loop updates a prefix and immediately sums its fresh contribution, avoiding a second scan per window. Go uses the same shorter/fused traversal but fixed maximum arrays:4032 input bytes,6000 tape bytes,1000 u16 common,6000 u16 best,4000 native-int answers and 28000 output bytes. On x64 these payloads total 84032 bytes, even for tiny inputs. M≤5998 and at most n+k−1≤4999 updates can accumulate in one prefix, safely within u16. Both avoid arithmetic overflow because the final count≤500500; neither requires an n-by-k LCP matrix.

Go over a from right to left. When a becomes a window's left end,
only one new earlier start, a itself, enters every best[j], so best[j]
is raised to lcp(a, j) for j = a + 1 … a + k − 1. These prefixes
come from the previous step: lcp(a, a + d) is lcp(a + 1, a + 1 + d)
+ 1 when the characters at a and a + d match, and 0 otherwise, so one
array indexed by the distance d holds them. Each step costs O(k), and
the sweep starts at a = n + 2 k so that prefixes up to length k
are already correct. `O((n + k) · k)` time,
`O(n + k)` memory.

Pitfalls:

- windows wrap around the end of s; four copies of s keep every
  comparison of the sweep inside the text;
- a suffix automaton per window also works, but costs about n · k
  automaton steps with 26-way transitions;
- k = 1 gives a 1 for every position (test 02).

Independent local checks count literal substring sets for small circular windows and suffix-automaton states for larger ones. This avoids validating one LCP sweep only against another copy of the same recurrence.

## Optimized solutions

PyPy reuses the common-prefix data as the window moves and handles a constant string or a width of one directly. Submission 11318443 took 0.171 s and used 3140 KB, versus 1.703 s and 1112 KB for the base.

The distinguishing Python/PyPy traversal builds next_equal[position], the next occurrence of the same letter, using 26 nearest-position entries in a reverse pass. For each start it follows only equal-letter positions inside the window, rather than scanning every distance. common[d] is extended only when updated[d]==start+1; otherwise the skipped preceding diagonal had a mismatch and the length must restart at 1. covered_until[j]=j+best[j] stores the absolute end of duplicated prefixes, initialized to j; the summation uses max(0,end-covered_until[j]). That final summation still visits every position, so the worst bound remains O((n+k)k), not a new subquadratic algorithm.

The shorter tape has M=n+2 k−2 positions and is sliced from at most three copies because k<n. next_equal and covered_until have M list entries, common/updated have k, nearest has 26 and answer has n; integer objects/list references and the joined B-character output remain. Both constant strings and k=1 return [k]*n directly. An all-equal width-k window has exactly k distinct nonempty substrings.

Rust reuses the common-prefix data as the window moves and handles a constant string or a width of one directly. Submission 11317312 took 0.031 s and used 264 KB, versus 0.031 s and 396 KB for the base.

**Timus submissions for the simple versions**

G++ 13.2 x64 №11318452 · Java 1.8 №11321788.

Go reuses the common-prefix lengths as the window moves. The prefix lengths fit in 16-bit integers, and the answers are written in one buffer. Go 1.14 x64, submission 11320883. Time 0.031 → 0.031 s, memory 1308 → 900 KB.

## Language notes

Use the common [rating criteria](../../RATING_CRITERIA.md). C++260 KB and Java 948 KB compare time alone and pass ordinary time ranks 3/32 and 1/12. Rust has one exact-version rival #10716799 (1.187 s /652 KB), effective time limit 1.36505 s. Both Rust sources are below 1024 KB and their 0.031 s passes time alone; the previous Rust-failure wording is obsolete. C++/Java/Rust teaching files may cover without identical optimized copies; distinct alternatives remain.

Neither Go nor Python/PyPy has an eligible rival even after same-language compiler fallback. Their numerical ratings are unknown. The exact optimized Go and PyPy sources have qualitative approvals against the exact Accepted C++ reference, privately revalidated for the current description. The two existing Go/PyPy asterisks are retained and explained as unknown, not measured failures. PyPy and CPython are separate interpreter versions; the historical PyPy 0.171 s /3140 KB and CPython teaching 1.703 s /1112 KB are distinct paired runs, not a controlled same-runtime benchmark. All Accepted IDs/compiler/time/memory pairs remain unchanged.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|---|
| [1706_strings.cpp](1706_strings.cpp) | G++ 13.2 x64 | strings | O((n + k) k) | AC | 0.031 s | 260 KB | 11318452 |
| [1706_strings.go](1706_strings.go) | Go 1.14 x64 | strings | O((n + k) k) | AC | 0.031 s | 1308 KB | 11322038 |
| [1706_strings.java](1706_strings.java) | Java 1.8 | strings | O((n + k) k) | AC | 0.125 s | 948 KB | 11321788 |
| [1706_strings.py](1706_strings.py) | Python 3.12 x64 | strings | O((n + k) k) | AC | 1.703 s | 1112 KB | 11322039 |
| [1706_strings.rs](1706_strings.rs) | Rust 1.75 x64 | strings | O((n + k) k) | AC | 0.031 s | 396 KB | 11322041 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|---|
| [1706_strings_optimized.py](1706_strings_optimized.py) \* | PyPy 3.10 x64 | strings | O((n + k) k) | AC | 0.171 s | 3140 KB | 11318443 |
| [1706_strings_optimized.rs](1706_strings_optimized.rs) | Rust 1.75 x64 | strings | O((n + k) k) | AC | 0.031 s | 264 KB | 11317312 |
| [1706_strings_optimized.go](1706_strings_optimized.go) \* | Go 1.14 x64 | strings | O((n + k) k) | AC | 0.031 s | 900 KB | 11320883 |

\* Accepted. Go and PyPy have no eligible rivals, so numerical ratings are unknown. Source-bound qualitative approvals are recorded privately; retained markers do not assert measured failures.
