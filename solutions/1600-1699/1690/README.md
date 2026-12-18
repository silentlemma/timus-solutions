# 1690. Army of Mages

[Timus 1690](https://acm.timus.ru/problem.aspx?space=1&num=1690) · difficulty 638 · constructive

Original problem by Eugene Kurpilyanskiy, from the Ural SU Contest at the Petrozavodsk Winter Training Camp, February 2009.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

There are 5 n candidates living at distinct lattice points. Two mages
respect each other when the segment between their houses passes
through another lattice point. Choose n candidates who all respect one
another, or report that it is impossible.

Time limit: 1 second. Memory limit: 64 MB.

## Input

n (1 ≤ n ≤ 5000), then the 5 n houses, integers up to 10000 in absolute
value.

The first line contains n; each of the following 5 n lines contains the two coordinates of one house. Candidate indices are 1 through 5 n in input order.

## Output

OK and the numbers of the chosen candidates, or IMPOSSIBLE. Any valid
army is accepted.

For an army print OK on the first line and n distinct 1-based indices on the second line, in any order. The impossibility form is IMPOSSIBLE alone; the pigeonhole proof below shows it cannot occur for valid input.

## Checking

The manifest uses `judging: checker`. checker.py ignores its expected-output argument and validates the submitted army directly. It requires the exact token OK, exactly n distinct integer indices in 1..5 n, and pairwise respect. A shared coordinate-parity class proves the midpoint condition immediately; otherwise it checks every chosen pair using gcd(|dx|,|dy|)≥2. Same parity is sufficient, not necessary: valid mixed-parity armies are accepted, including our example and stored test 09. It ignores whitespace layout and does not enforce the stated two-line formatting. IMPOSSIBLE, duplicate/out-of-range indices, a wrong count or an incompatible pair fail. The former displayed example is preserved as test 12.

## Examples

### Example 1

Input:

```
3
0 0
3 0
0 3
1 1
2 1
1 2
2 2
-3 0
0 -3
-1 -1
-2 -1
-1 -2
-2 -2
4 5
5 4
```

Output:

```
OK
3 1 2
```

## Solution

The segment from (x 1, y 1) to (x 2, y 2) has a lattice point strictly
inside exactly when gcd(|x 1 − x 2|, |y 1 − y 2|) ≥ 2. In particular two
houses with the same parities of x and of y differ by even amounts, so
the midpoint of their segment is a lattice point.

There are only four parity classes, and 5 n houses in four classes put
at least ⌈5 n / 4⌉ ≥ n houses into one of them. So the answer is always
OK: take any n houses from the largest class. `O(n)`.

Auxiliary space: the teaching C++ vectors and Java boxed-integer lists retain all 5 n indices; Java additionally builds its output string. Go and Rust instead retain 5 n decimal index strings plus the joined answer; Rust also keeps the whole input String. Teaching Python first reads and splits the entire input into 10 n+1 integers, then stores 5 n group indices, a selected slice and output strings. With input length I and answer length B their storage is O(I+n+B) for read-all paths, O(n+B) for streaming paths. Under n≤5000 each index has at most 5 digits, so B≤6 n+3 and all are O(n) with conventional bounded-width input. Input whitespace still counts toward I. The arithmetic/grouping is O(n), character I/O O(I+B); no pairwise graph or quadratic compatibility matrix is built by a solution.

The first-quota proof also bounds index storage: before any class reaches n, every class holds at most n−1 indices; at the first success the read prefix is at most 4(n−1)+1≤19997. Thus all stored indices fit unsigned 16 bits (even all 5 n≤25000 would fit). Java/Go/Rust reserve 4 n two-byte entries, plus counts and buffered I/O. C++ reserves a fixed 4×5000×2=40000-byte index array even for n=1, an 8192-byte parser and four counts. Python uses four growing array("H") groups (two-byte elements on the tested interpreter), with at most 4 n−3 logical entries plus capacity overhead, one input line and an O(B) joined answer; Java also builds O(B) output. Buffered read-ahead may consume extra bytes, but does not require parsing later houses.

Pitfalls:

- IMPOSSIBLE never happens;
- the parity of a negative coordinate must come out as 0 or 1: −3 is
  odd, which `x & 1` gets right in two's complement while `x % 2` gives
  −1 in C-like languages (test 03).

The checker accepts any n distinct candidates who pairwise respect one
another, testing every pair unless they share a parity class. The
answers of an independent accepted implementation pass it too.

## Optimized solutions

The C++ version outputs the first parity class that reaches n houses. Among the first 4(n − 1) + 1 houses, at least one of the four classes must reach that count, so the remaining coordinates need not be read. The version uses 16-bit indices. Time and space are O(n). The metrics come from submission 11316979.

Java also stops when the first parity class reaches n houses. It parses coordinates directly from buffered input and stores candidate indices in one compact 16-bit array. Time and extra space are O(n). Metrics come from submission 11317072.

Rust also stops when the first parity class reaches n houses. It parses coordinates directly from buffered input and stores candidate indices in one compact 16-bit array. Time and extra space are O(n). Metrics come from submission 11317069.

Go also stops when the first parity class reaches n houses. It parses coordinates directly from buffered input and stores candidate indices in one compact 16-bit array. Time and extra space are O(n). Metrics come from submission 11317064.

Python also stops when the first parity class reaches n houses. It reads coordinates line by line and stores the selected indices in compact 16-bit arrays. Time and extra space are O(n). Metrics come from submission 11317060.

**Timus submissions for the simple versions**

G++ 13.2 x64 №11317205 · Java 1.8 №11317207 · Rust 1.75 x64 №11317211.

## Language notes

Apply the common [rating criteria](../../RATING_CRITERIA.md). C++ teaching and optimized versions pass time-only ordinary ranks 7/23 and 1/23. Java has six exact-version rivals: third #6864331 (0.140 s /5496 KB) gives limits 0.1610 s /6320.40 KB; teaching 0.125 s /1832 KB passes both, and optimized 0.125 s /744 KB compares time only and also passes. The old Java-failure claim is obsolete.

CPython has four exact-version rivals: third #10866487 (0.140 s /2680 KB), time limit 0.1610 s and, when required, memory limit 3082 KB. Teaching 0.125 s /6128 KB misses memory, while optimized 0.078 s /952 KB passes time only. Rust has one exact-version rival #11117171 (0.062 s /956 KB), limits 0.078 s /1099.40 KB: teaching 0.046 s /2116 KB misses memory, optimized 0.046 s /248 KB passes time only. Ordinary top-ten rank is not an alternative to these sparse comparisons. Distinct simple versions remain for clarity; C++ and Java bases can cover without duplicate copies.

Go has no eligible rival even after same-language compiler fallback. Its numerical rating is unknown, not a measured failure. The private ledger qualitatively approves the exact optimized source against the exact Accepted C++ reference; the approval is revalidated against the current statement/checker description. The existing Go asterisk is retained because unknown ratings do not automatically add or remove markers. All paired Accepted IDs, compilers, times and memories remain unchanged.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|---|
| [1690_constructive.cpp](1690_constructive.cpp) | G++ 13.2 x64 | constructive | O(n) | AC | 0.031 s | 292 KB | 11317205 |
| [1690_constructive.go](1690_constructive.go) | Go 1.14 x64 | constructive | O(n) | AC | 0.046 s | 4436 KB | 11322031 |
| [1690_constructive.java](1690_constructive.java) | Java 1.8 | constructive | O(n) | AC | 0.125 s | 1832 KB | 11317207 |
| [1690_constructive.py](1690_constructive.py) | Python 3.12 x64 | constructive | O(n) | AC | 0.125 s | 6128 KB | 11322032 |
| [1690_constructive.rs](1690_constructive.rs) | Rust 1.75 x64 | constructive | O(n) | AC | 0.046 s | 2116 KB | 11317211 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|---|
| [1690_constructive_optimized.cpp](1690_constructive_optimized.cpp) | G++ 13.2 x64 | constructive | O(n) | AC | 0.015 s | 132 KB | 11316979 |
| [1690_constructive_optimized.py](1690_constructive_optimized.py) | Python 3.12 x64 | constructive | O(n) | AC | 0.078 s | 952 KB | 11317060 |
| [1690_constructive_optimized.go](1690_constructive_optimized.go) \* | Go 1.14 x64 | constructive | O(n) | AC | 0.031 s | 948 KB | 11317064 |
| [1690_constructive_optimized.rs](1690_constructive_optimized.rs) | Rust 1.75 x64 | constructive | O(n) | AC | 0.046 s | 248 KB | 11317069 |
| [1690_constructive_optimized.java](1690_constructive_optimized.java) | Java 1.8 | constructive | O(n) | AC | 0.125 s | 744 KB | 11317072 |

\* Accepted. Go has no eligible rival, so its numerical rating is unknown. Qualitative algorithm approval is recorded privately; this retained marker does not assert a measured failure.
