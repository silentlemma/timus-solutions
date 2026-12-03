# 1225. Rows of white, blue and red stripes

[Timus 1225](https://acm.timus.ru/problem.aspx?space=1&num=1225) · difficulty 35 · dp

Original problem from the Central Russia regional quarterfinal of the ACM ICPC 2002–2003, Rybinsk, October 2002.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

**Current Accepted receipts.** These revised files now have their own source-matched Accepted: `1225_math.py` — #11336122, 0.062 s / 660 KB. The tables use the time and memory from each single listed submission. Comparisons and rank observations labelled historical below refer to earlier receipts and do not override the current tables. Readable basic versions remain.

**Current rating check (saved cohorts).** Covered language families: cpp, go, java, python, rust. Memory below 1024 KB is ignored; at or above 1024 KB both time and memory are checked. Basic teaching versions are retained regardless of speed when another source covers the language.

## Task

A row of `N ≤ 45` stripes is made of white, blue and red ones. No two
neighbouring stripes share a colour, and a blue stripe must stand between
a white and a red one. Count the possible rows.

Time limit: 1 second. Memory limit: 64 MB.

## Input

One positive integer `1 ≤ N ≤ 45`, the number of stripes.

## Output

The number of rows.

## Checking

Repository tests compare the complete output text, ignoring only trailing whitespace. Preserve meaningful spaces, line breaks, case and punctuation.

## Examples

### Example 1

Input:

```
6
```

Output:

```
16
```

## Solution

A blue stripe needs neighbours on both sides, so a row never ends in
blue; it ends in white or red. Let `f(n)` count the valid rows of length
`n`. Before a last white stripe there is either red, which closes a valid
row of length `n − 1` ending in red, or blue preceded by red, which
closes a valid row of length `n − 2` ending in red; the same holds for
red with the colours swapped. By symmetry half of the rows of each length
end in red, so `f(n) = f(n − 1) + f(n − 2)` with `f(1) = f(2) = 2`:
twice the Fibonacci numbers. `O(N)`.

The recurrence implementations retain two integer accumulators, `O(1)` arithmetic entries. Under N≤45 the largest answer 2269806340 fits their 64-bit types (Python integers are also bounded here). They do O(N) additions, plus reader/library buffers and output formatting. Rust reads one input line; Python and optimized Go retain their input bytes, so add O(I) input space for I bytes rather than calling every reader constant-space. The generating-function Python source instead allocates O(N) bits for its numerator/division workspace and result, with at most 2945 numerator bits here; its one division is not constant work for unbounded N.

Pitfalls:

- a single stripe can be white or red but not blue, so `f(1) = 2`;
- for `N = 45` the count is 2,269,806,340, beyond 32-bit signed integers.

The formula was checked by brute force over all colourings up to 12
stripes, and every `N` from 1 to 45 was compared with a separately
written solution.

## Optimized solutions

`1225_math.py`. Alternative exact generating-function algorithm: valid flags number 2·Fib(N). With B=2^64, extract coefficient N−1 of 1/(1−x−x²) as floor(B^(N+1)/(B²−B−1)) mod B, then double it. For 1≤N≤45 the coefficients fit a base-B digit and the remaining positive tail is below one, so there is no carry. No floating point or embedded answers. One division on O(N)-bit integers (at most 2945-bit numerator), not constant-cost arithmetic for unbounded N. Keep the readable recurrence.

**Historical measurements.** previous exact-source `1225_math.py`, CPython 3.12 #11327782, records 0.062 s / 644 KB. Saved 2026-11-20 ranks are time 5/366 and memory 329/366. It passes on time alone below 1024 KB, without a separate first-place target or retained asterisk. previous simple recurrence #11283712 is 0.093 s / 372 KB, so the selected math run records less time and more memory. The distinct retained recurrence `1225_dp_optimized.py` has its own PyPy 3.10 receipt #11324831 at 0.140 s / 224 KB; it is not a receipt for the math algorithm and its minimum memory must not be paired with the CPython time.

**Historical measurements.** - `1225_math.py`: 0.062 s / 644 KB; retained teaching base `1225_dp.py` (Python 3.12 x64): 0.093 s / 372 KB.

The optimized Java solution parses the number byte by byte from
`System.in` instead of using `Scanner`: 0.093 s instead of 0.125 s and
316 KB instead of 1576 KB.

`1225_dp_optimized.py` retains the two-accumulator recurrence with O(N) additions. It reads raw input and explicitly flushes stdout before os._exit(0). Its PyPy 0.140 s / 224 KB versus base CPython 0.093 s / 372 KB is a paired observation across interpreters/runs, not an isolated experiment proving that exit or parsing caused a memory gain. The source and simple recurrence remain; teardown has no portable speedup guarantee and does not change asymptotic complexity.

Compared with `1225_dp.py`: time 0.093 s → 0.14 s; memory 372 KB → 224 KB.

### Accepted source update

The entries below use the shared [rating criteria](../../RATING_CRITERIA.md) and exact-source Accepted evidence. Earlier performance discussions describe historical runs and snapshots, not a separate current admission rule. Meaningful simple versions and earlier distinct implementations remain available.

`1225_dp_optimized.go`. Keep the archived algorithm and its boundary rules. Replace fmt scanning and printing with decimal/token conversion and a reused output buffer. Input is read into a byte buffer, trading full-input storage for less general-purpose I/O overhead.

Accepted #11328525 (Go 1.14 x64): **0.015 s / 920 KB**. Archived comparison: `1225_dp.go` (Go 1.14 x64) — 0.031 s / 1072 KB (#11283711).

The existing optimized Go source is already verified by its own Accepted #11330987: 0.015 s / 924 KB. The named output capacity and iterative recurrence are included in those accepted bytes; no Go resubmission is pending.

## Language notes

**Historical measurements.** Apply the shared [rating criteria](../../RATING_CRITERIA.md) and source-bound cache. Simple C++, both Go, optimized Java, CPython math and simple Rust qualify. Simple Java/Python remain unstarred teaching sources; the distinct PyPy recurrence still misses time and retains its marker. Below 1024 KB compare only time; simple Go at 1072 KB needs both metrics. Go and Rust use their applicable exact-compiler references. Earlier PyPy ranks 363/366 in time and 2/366 in memory are historical, not a separate previous first-place or 30%-gain criterion.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|------------|
| [1225_dp.cpp](1225_dp.cpp) | G++ 13.2 x64 | dp | O(N) | AC | 0.015 s | 128 KB | 11283710 |
| [1225_dp.go](1225_dp.go) | Go 1.14 x64 | dp | O(N) | AC | 0.031 s | 1072 KB | 11283711 |
| [1225_dp.java](1225_dp.java) | Java 1.8 | dp | O(N) | AC | 0.125 s | 1576 KB | 11283713 |
| [1225_dp.py](1225_dp.py) | Python 3.12 x64 | dp | O(N) | AC | 0.093 s | 372 KB | 11283712 |
| [1225_dp.rs](1225_dp.rs) | Rust 1.75 x64 | dp | O(N) | AC | 0.015 s | 216 KB | 11283714 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|------------|
| [1225_dp_optimized.java](1225_dp_optimized.java) | Java 1.8 | dp | O(N) | AC | 0.093 s | 316 KB | 11303728 |
| [1225_dp_optimized.py](1225_dp_optimized.py) \* | PyPy 3.10 x64 | dp | O(N) | AC | 0.14 s | 224 KB | 11324831 |
| [1225_math.py](1225_math.py) | Python 3.12 x64 | math | One O(N)-bit integer division; O(N) bits | AC | 0.062 s | 660 KB | 11336122 |
| [1225_dp_optimized.go](1225_dp_optimized.go) | Go 1.14 x64 | dp | O(N) | AC | 0.015 s | 924 KB | 11330987 |

\* Accepted; the rating target under [RATING_CRITERIA.md](../../RATING_CRITERIA.md) is not yet met. This version may be optimized further.
