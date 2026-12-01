# 1011. The smallest population with a share strictly between two percentages

[Timus 1011](https://acm.timus.ru/problem.aspx?space=1&num=1011) · difficulty 248 · math, number_theory

Original problem from the Ural State University Championship 1997.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

Given two percentages `P` and `Q` (`0.01 ≤ P, Q ≤ 99.99`, at most two digits
after the decimal point, `P < Q`), find the smallest positive integer `n` for
which some integer `c` satisfies `P% < c / n < Q%`, both inequalities strict.

Time limit: 2 seconds. Memory limit: 64 MB.

## Input

`P` and `Q`, separated by a space or a line break. They may be written as
integers (`13`) or with one or two decimals (`14.1`, `12.50`).

## Output

The smallest `n`.

## Checking

Compare the exact answer tokens; whitespace formatting is immaterial.

- `1011_number_theory_optimized.cpp` (G++ 13.2 x64): 14 repository cases; 115 additional source-bound comparisons.

- `1011_number_theory.go` (Go 1.14 x64): 14 repository cases; 14 additional source-bound comparisons.

- `1011_number_theory.java` (Java 1.8): 14 repository cases; 115 additional source-bound comparisons.



## Examples

### Example 1

Input:

```
10 12
```

Output:

```
9
```

### Example 2

Input:

```
12.5
12.6
```

Output:

```
127
```

## Solution

First, avoid floating point. Both bounds have at most two decimals, so
`p = 100·P` and `q = 100·Q` are integers (hundredths of a percent), and the
condition becomes `p·n < 10000·c < q·n`.

**Scan over n.** For a given `n` the smallest `c` above the lower bound is
`c = ⌊p·n / 10000⌋ + 1`; `n` works exactly when this `c` is still below the
upper bound, `10000·c < q·n`. Try `n = 1, 2, ...`. The interval has width at
least `1/10000`, so some `n ≤ 10000` always works (the largest answer is
5001); the scan is instant.

**Stern–Brocot tree.** The answer is the smallest denominator of a fraction
strictly inside `(p/10000, q/10000)`. Descend the Stern–Brocot tree from
the bounds `0/1` and `1/0`: take the mediant `(a + c)/(b + d)` of the current
bounds; if it is at or below the interval it becomes the new left bound, at
or above it the new right bound, otherwise it is the answer. The first
fraction of the tree that falls inside an interval is the one with the
smallest denominator.

Pitfalls:

- reading the bounds as floating-point numbers: `14.1` is not exact in
  binary, and a comparison with `c / n` at the boundary can go either way;
- both inequalities are strict: with `P = 12.5`, `1/8` is not inside;
- `n = 1` never works, since `0 < P` and `Q < 100`.

## Optimized solutions

`1011_number_theory_optimized.java`. The same quotient-jump Stern-Brocot search finds the smallest denominator strictly between the two percentages. Read exact hundredths with a 256-byte parser and emit decimal bytes through a 128-byte buffer, avoiding per-byte input dispatch and formatted output. Equality at either endpoint remains excluded. Quotient steps take O(log WHOLE) arithmetic operations and O(1) numeric state, WHOLE=10000; a denominator at most 10001 suffices. This is a faster implementation of the retained number-theory algorithm, hence _optimized; retain both it and the short denominator-search teaching source.

Exact-source Java 1.8 Accepted #11327460: 0.109 s / 368 KB. Saved 2026-11-20 compiler-cohort ranks, time then memory: 10/73; 1/73. Strict admission uses time only below 1024 KB: top ten or top 15%, ties share rank and percentage cutoff rounds up. This Java row is unstarred under the shared criteria. The preserved previous variant has its own paired receipt #11308797 (Java 1.8): 0.125 s / 332 KB; do not mix measurements or runtimes. All teaching sources remain unchanged.

- `1011_number_theory_optimized.java`: 0.109 s / 368 KB; retained teaching base `1011_math.java` (Java 1.8): 0.125 s / 1580 KB.

`1011_number_theory_optimized.py`. The teaching source
`1011_number_theory.py` moves one mediant at a time. The optimized source
also changes the search: exact integer quotients skip the maximal run of
mediants that remain outside an endpoint. This reduces the descent from
`O(answer)` one-step moves to `O(log WHOLE)` quotient jumps with constant
numeric state (`WHOLE = 10000`). Both search the same open interval with
exact integer cross-products. Byte-based hundredths parsing, explicit
flushing and `os._exit(0)` additionally change input/finalization overhead.
The retained teaching version has no quotient jumps.

Exact-source CPython 3.12 Accepted #11327007: 0.078 s / 700 KB. Comparison saved 2026-11-20 on the current language-family compiler cohort: time rank 5/30, memory rank 14/30. Below 1024 KB, strict admission uses time only.

- `1011_number_theory_optimized.py`: 0.078 s / 700 KB; retained teaching base `1011_number_theory.py` (Python 3.12 x64): 0.109 s / 468 KB; time change -28.4%; memory change +49.6%.

Keep the denominator scan and the readable one-step Stern–Brocot sources. The fast tree versions retain adjacent fractions a/b and c/d outside the open percentage interval. Their mediant is the simplest fraction between them. If it is still outside, an exact integer quotient skips the maximal run of mediants on that side; every skipped fraction remains outside. The first inside mediant therefore has the smallest denominator. Parse percentages as integer hundredths and compare cross-products with WHOLE=10000, including equality in the rejected endpoints. Quotient jumps follow continued-fraction descent, using O(log WHOLE) steps and constant numerical state. Go uses portable bounded syscall buffers; The current optimized Python source uses byte input and its recorded CPython runtime.

- `1011_number_theory_optimized.cpp`: 0.015 s / 104 KB; base `1011_math.cpp`: 0.015 s / 352 KB; relative change: time -0.0%, memory -70.5%.
- `1011_number_theory.go`: 0.031 s / 280 KB; base `1011_math.go`: 0.015 s / 1088 KB; relative change: time +106.7%, memory -74.3%.
- `1011_number_theory.java`: 0.125 s / 332 KB; base `1011_math.java`: 0.125 s / 1580 KB; relative change: time -0.0%, memory -79.0%.


## Language notes

The comparison notes retain historical snapshots from 1–2 November 2026.
Current admission follows the shared [rating criteria](../../RATING_CRITERIA.md)
for every family: top ten or top 15%, replaced by the exact-compiler
comparison for 1–10 rivals; below 1024 KB only time is compared. There is no
separate first-place target. An empty sample proves no numerical rank and
needs a recorded algorithm review rather than automatic coverage.

Historical filters for those snapshots included a fixed submission-ID
cutoff of 10770000 outside C++ and a first-1000-row C++ memory comparison.
Those are not current admission rules or precise calendar filters. The
current audit uses its recorded compiler cohort and same-language fallback,
excludes our submissions and rival times below 0.015 s, and floors only our
own time for comparison. All paired historical measurements remain intact.

- C++: preferred teaching base `1011_math.cpp`; covering source `1011_number_theory_optimized.cpp`; time/memory places 1/3, other-author entries 155/155.

- Go: preferred teaching base `1011_math.go`; covering source `1011_number_theory.go`; time/memory places 2/1, other-author entries 1/1.

- Java: preferred teaching base `1011_math.java`; covering source `1011_number_theory.java`; time/memory places 2/1, other-author entries 5/5.

- Python/PyPy: Exact-source CPython 3.12 Accepted #11327007: 0.078 s / 700 KB. Comparison saved 2026-11-20 on the current language-family compiler cohort: time rank 5/30, memory rank 14/30. Below 1024 KB, strict admission uses time only.

- Rust: preferred teaching base `1011_math.rs`; covering source `1011_math.rs`; time/memory places 1/1, other-author entries 1/1.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1011_math.cpp](1011_math.cpp) | G++ 13.2 x64 | math | O(answer) | AC | 0.015 s | 352 KB | 11278046 |
| [1011_math.go](1011_math.go) | Go 1.14 x64 | math | O(answer) | AC | 0.015 s | 1088 KB | 11278054 |
| [1011_math.java](1011_math.java) | Java 1.8 | math | O(answer) | AC | 0.125 s | 1580 KB | 11278060 |
| [1011_number_theory.py](1011_number_theory.py) | Python 3.12 x64 | number_theory | O(answer) tree steps | AC | 0.109 s | 468 KB | 11278057 |
| [1011_math.rs](1011_math.rs) | Rust 1.75 x64 | math | O(answer) | AC | 0.015 s | 228 KB | 11278063 |

### Other Accepted approaches

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1011_number_theory.cpp](1011_number_theory.cpp) | G++ 13.2 x64 | number_theory | O(answer) tree steps | AC | 0.015 s | 352 KB | 11278050 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1011_number_theory_optimized.cpp](1011_number_theory_optimized.cpp) | G++ 13.2 x64 | number_theory | O(log WHOLE) quotient steps; O(1) numeric state | AC | 0.015 s | 104 KB | 11308795 |
| [1011_number_theory.go](1011_number_theory.go) | Go 1.14 x64 | number_theory | O(log WHOLE) quotient steps; O(1) numeric state | AC | 0.031 s | 280 KB | 11328258 |
| [1011_number_theory.java](1011_number_theory.java) \* | Java 1.8 | number_theory | O(log WHOLE) quotient steps; O(1) numeric state | AC | 0.125 s | 332 KB | 11308797 |
| [1011_number_theory_optimized.java](1011_number_theory_optimized.java) | Java 1.8 | number_theory | O(log WHOLE) quotient steps; O(1) numeric state | AC | 0.109 s | 368 KB | 11327460 |
| [1011_number_theory_optimized.py](1011_number_theory_optimized.py) | Python 3.12 x64 | number_theory | O(log WHOLE) quotient steps; O(1) numeric state | AC | 0.078 s | 700 KB | 11327007 |

\* Accepted; the rating target is not yet met. This version may be optimized further.
