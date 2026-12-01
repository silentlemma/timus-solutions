# 1756. One and a Half Diggers

[Timus 1756](https://acm.timus.ru/problem.aspx?space=1&num=1756) · difficulty 179 · math

Original problem by Magaz Asanov, from the XI USU Open Personal Contest, March 13, 2010.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

m diggers dig a trench in exactly d₁ days, all working every day. Plan
how many diggers work on each of d₂ days so that the same trench is
dug in exactly d₂ days with as few diggers hired as possible. A day
with nobody working is allowed.

Time limit: 0.5 seconds. Memory limit: 64 MB.

## Input

m, d₁ and d₂ (1 ≤ m, d₁, d₂ ≤ 10000).

## Output

d₂ numbers: the diggers working on each day. Any best plan is
accepted.

Print the d₂ counts on one line; an idle last day is also allowed.

## Checking

The constructive checker ignores the expected-output file. It requires exactly d₂ digit-only nonnegative integer tokens, sum m·d₁ and maximum at most ceil(m·d₁/d₂); the positive total then forces the optimal peak. Any optimal distribution is accepted, including reordered or unbalanced counts and an idle final day. Whitespace and leading zeroes are allowed; signs, fractions, wrong totals, excessive peaks and extra/missing tokens fail. No numerical tolerance applies.

## Examples

### Example 1

Input:

```
2 3 8
```

Output:

```
0 0 1 1 1 1 1 1
```

## Solution

The trench takes W = m·d₁ digger-days. The number of diggers to hire
is the largest daily number, and d₂ days with at most k diggers each
give at most k·d₂ digger-days, so at least ⌈W / d₂⌉ diggers are
needed. That many are enough: with W = q·d₂ + r, put q diggers on
d₂ − r days and q + 1 on the other r. `O(d₂)`.

Our example has W=2·3=6 over eight days: two idle days and six days with one worker. Hiring one worker is optimal; the idle days may also be placed last.

Pitfalls:

- m·d₁ reaches 10⁸, which is fine in 32 bits but worth noticing;
- when W < d₂ some days have nobody working;
- the daily numbers must add up to W exactly, not just reach it.

For small totals, independent capacity DP searches for the smallest feasible daily maximum. Current fixed/generated inputs and their stored plans are checked for legality and optimality; every retained source passes the complete fixture suite. These checks are separate from Accepted timing.

## Optimized solutions

`1756_math_optimized.java`. Java keeps the optimal balanced-day plan: total=m*d1, low=total/d2 and extra=total%d2. Emit d2-extra days with low workers and extra days with low+1, reaching the minimum possible peak ceil(total/d2). Zero-worker days remain valid. Convert each of the two numbers to decimal bytes once; a reusable block of at most 16384 bytes repeats space-number groups instead of building the whole output line or writing each day separately. Zero-length runs are skipped without changing the first-number state. Time O(d2) for the bounded digits, auxiliary space fixed. The teaching construction is unchanged.

Exact-source Java 1.8 Accepted #11327526 is 0.093 s / 444 KB. The saved 2026-11-20 and current cached comparisons give time 4/54 and memory 1/54. Below 1024 KB only time is required, so it passes top ten; there is no separate first-place target or asterisk. Previous optimized #11307303 (0.171 s / 456 KB) is a different historical paired run. Teaching Java retains its own 0.125 s / 2020 KB pair.

- `1756_math_optimized.java`: 0.093 s / 444 KB; retained teaching base `1756_math.java`: 0.125 s / 2020 KB.

The optimized Python solution formats the two possible daily numbers
once and builds the line by repeating the two strings, instead of making
a list of up to 10000 integers and converting each of them to a string:
[1756_math_optimized.py](1756_math_optimized.py).

The optimized Rust solution formats the two possible daily numbers once
and writes them straight to a `BufWriter`, instead of making up to
10000 strings and joining them into one more: [1756_math_optimized.rs](1756_math_optimized.rs).

### Measured gains

The paired reductions below are measured observations, not a separate admission rule. A negative reduction means an increase. Teaching sources remain available; one judge tick is not a portable speed guarantee.

- `1756_math_optimized.py`: time reduction +37.60%; memory reduction
  +59.93%; base: `1756_math.py`.

- `1756_math_optimized.rs`: time reduction +51.61%; memory reduction
  +68.39%; base: `1756_math.rs`.

## Language notes

W=m·d₁≤10⁸ and all counts fit signed 32 bits; native 64-bit and Python integers are sufficient. With bounded decimal width, writing d₂ numbers requires O(d₂) time. C++/Go stream with constant algorithmic state and fixed library buffers. Java base builds a full StringBuilder; Python base keeps the daily list and joined strings; Rust base keeps d₂ formatted strings plus their join: O(d₂) output storage. Python compact formats two counts once but still builds/slices the whole answer, O(d₂) space. Rust compact keeps two bounded count strings and streams to BufWriter, constant output state. Both Rust sources and compact Python retain the full physical input I, and simple Python reads a whole line: add O(I) peak input storage. Java compact uses a fixed 4096-byte reader; each nonempty run formats one count, emits the first number without a space and repeatedly writes a run-specific block of at most 16384 bytes. Its zero-length run returns before touching first-number state. Library/allocator overhead is separate.

Use the shared [criteria](../../RATING_CRITERIA.md): top 10 OR top 15% for all families, time alone below 1024 KB, sparse reference instead of rank with 1–10 exact-compiler rivals. Exclude foreign times below 0.015 s; use the larger relative/one-tick allowance. No separate first-place or 30%-improvement target applies.

Current cache: C++ has 71 rivals, base 124 KB passes time 1/72. Go has one exact rival #9247940 (0.046 s/1136 KB), giving limits 0.062 s/1306.40 KB; base 0.031 s/1060 KB passes both. Java has 53 rivals: base time/memory 24/54 fail, compact 444 KB passes time alone at 4/54. CPython has four exact rivals, not all 15 Python/PyPy entries: third #10938442 (0.078 s/1280 KB) gives limits 0.093 s/1472 KB; base 0.125 s/1148 KB fails time, compact 0.078 s/460 KB passes time alone. Rust has no current rival, but same-language fallback has two Rust 1.58 results: base 620 KB passes time 3/3, compact 196 KB passes time 1/3. Qualifying bases need no duplicates; distinct compact alternatives remain. No peerless qualitative review is needed.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1756_math.cpp](1756_math.cpp) | G++ 13.2 x64 | math | O(d2) | AC | 0.015 s | 124 KB | 11304258 |
| [1756_math.go](1756_math.go) | Go 1.14 x64 | math | O(d2) | AC | 0.031 s | 1060 KB | 11289576 |
| [1756_math.java](1756_math.java) | Java 1.8 | math | O(d2) | AC | 0.125 s | 2020 KB | 11304259 |
| [1756_math.py](1756_math.py) | Python 3.12 x64 | math | O(d2) | AC | 0.125 s | 1148 KB | 11289577 |
| [1756_math.rs](1756_math.rs) | Rust 1.75 x64 | math | O(d2) | AC | 0.031 s | 620 KB | 11304260 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1756_math_optimized.java](1756_math_optimized.java) | Java 1.8 | math | O(d2) time; O(1) auxiliary space | AC | 0.093 s | 444 KB | 11327526 |
| [1756_math_optimized.py](1756_math_optimized.py) | Python 3.12 x64 | math | O(d2) | AC | 0.078 s | 460 KB | 11307291 |
| [1756_math_optimized.rs](1756_math_optimized.rs) | Rust 1.75 x64 | math | O(d2) | AC | 0.015 s | 196 KB | 11307300 |
