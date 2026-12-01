# 1711. Code Names

[Timus 1711](https://acm.timus.ru/problem.aspx?space=1&num=1711) · difficulty 135 · greedy

Original problem by Alex Samsonov, prepared by Igor Chevdar, from the NEERC 2009 Eastern Subregional Contest.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

Time limit: 0.5 seconds. Memory limit: 64 MB.

Each of n problems has three candidate code names, and the problems
of a set go in the alphabetical order of their names. Pick one name
per problem so that the problems come in a given order, or report that
no choice works.

## Input

n (1 ≤ n ≤ 16), then n lines with the three names of each problem:
lowercase Latin letters, at most 20 per name, all names distinct. The
last line is the required order, a permutation of 1 … n.

## Output

The chosen names in the required order, one per line, or IMPOSSIBLE.
Any valid choice is accepted.

## Checking

The repository uses a semantic checker and accepts any output satisfying these conditions. The repository checker accepts IMPOSSIBLE exactly when the stored reference does. Otherwise it requires exactly n name tokens, each offered for the corresponding problem in the prescribed order, and strictly increasing names. Any valid choice is accepted; line breaks are not compared.

The checker trusts the reference impossibility flag; it does not solve existence independently. Local validation separately enumerates all 3ⁿ choices for small inputs and checks every reported name against its original problem. Both displayed examples are our own; previous ones remain tests 10–11.

## Examples

### Example 1

Input:

```
3
z zen zebra
aa apple az
a b beta
3 2 1
```

Output:

```
a
aa
z
```

### Example 2

Input:

```
2
x y z
a b c
1 2
```

Output:

```
IMPOSSIBLE
```

## Acceptance update

Refreshed files: [1711_greedy_parsing_optimized.rs](1711_greedy_parsing_optimized.rs). Their new exact-source Accepted results are listed in the solution tables. Earlier comparison measurements and rankings for these files refer to preceding source snapshots and are retained as historical evidence. The cached audit confirms qualifying coverage in every available language. Teaching versions are retained for clarity; a source that also serves as the fast version must meet the performance criterion.

## Solution

Go along the required order and give each problem the least of its
names that comes after the previous chosen name. If none does, the
answer is IMPOSSIBLE.

This greedy choice is safe. Suppose some valid choice exists, and
compare it with the greedy one problem by problem. By induction the
greedy name is never later than the valid one: the valid name for the
next problem comes after the valid previous name, so also after the
greedy previous name. It is therefore a candidate, and the greedy pick
is at most it. So the greedy run never gets stuck. `O(n)` comparisons
of short strings.

Pitfalls:

- the names are compared as strings, so a prefix comes first: "code"
  before "codenames";
- the order line lists problem numbers by their place in the set, not
  the place of each problem;
- any valid answer is accepted, so the tests use a checker.

Let L≤20 be the longest name and B the physical input size. Three choices per item make sorting or scanning a triple constant in count, but each comparison can inspect L characters. The teaching algorithm uses O(nL) character work plus input/output; O(n) in the tables treats L as bounded. All teaching versions store three names per item and up to n selected names/references, so auxiliary storage is O(nL), not O(1). C++ owns strings, including selected copies; Go stores strings with selected headers. Java also retains the whole input StringBuilder/tokenizer and an output StringBuilder. Python retains split tokens, sorted triples, n integer order entries and chosen references before joining the answer. Rust borrows name slices from its retained input String and joins selected slices for output. Whole-input Java/Python/Rust therefore use O(B+nL) total storage and O(B+nL) time; buffered C++/Go do not retain the physical input. The complete answer is at most n(L+1)≤336 bytes.

Optimized Java uses`3nL` name bytes,`3n` lengths and n(L+1) output bytes, scanning triples without sorting; no full input copy is needed. Optimized Python and Go still retain the full input: Python keeps split byte tokens and a bytearray answer; Go keeps fastInputData plus owned name strings and writes through a reusable buffer. Their storage is O(B+nL), not just the parser cursor. Optimized C++ has fixed 1008 name bytes plus 16 integers and 16 chosen pointers. Optimized Rust stores 48 fixed 20-byte name payloads and 16 selected names with length/padding fields, a 4096-byte refill buffer and a 336-byte output array; no heap input/name/output allocation is needed. These fixed-capacity arrays have constant maximum size under n≤16, while the generalized name storage is O(nL).

## Optimized solutions

The following measurement comparisons describe historical runs and source snapshots. Current exact-source Accepted IDs and paired measurements are in the tables; a historical percentage is not a separate inclusion rule.

`1711_greedy_optimized.java`. Keep the same least-feasible-name greedy rule. Read ASCII bytes directly from the existing System.in stream, store the three names per item in one flat byte bank with separate lengths, and scan candidates instead of sorting String arrays. Compare only the common prefix and then the lengths, so proper prefixes remain ordered correctly. Buffer the complete answer in a byte array and use ordinary System.out.write plus flush; if a later item is impossible, discard the partial answer. With B input bytes and name length L<=20, time is O(B+nL) and auxiliary storage O(nL). Three additional runs of these exact source bytes returned (0.125 s, 384 KB), (0.093 s, 340 KB), and (0.125 s, 336 KB). The table uses the actual middle run: time and memory reductions are 33.57% and 34.11% against the retained Java baseline. The variation is shown explicitly; the selected 0.093 s is not paired with the third run's 336 KB.

Compared with `1711_greedy.java`: time 0.140 s → 0.093 s; memory 516 KB → 340 KB.

`1711_greedy_optimized.py`. Keep the greedy rule: choose the smallest of the three names strictly larger than the previous name. Scan the three byte strings directly instead of sorting every triple and constructing a filtered list; consume the order tokens without a separate integer-order list. Accumulate output in one bytearray, replacing it by IMPOSSIBLE if a later choice fails, so no partial answer escapes. Names are lowercase ASCII of length L<=20, making byte order identical to lexical order. With B input bytes, time O(B+nL), storage O(B+nL), not constant space. Flush before os._exit(0). The measured time improves from 0.093 to 0.062 seconds, while memory increases from 492 to 776 KB; admission is the time gain, not a memory saving.

Compared with `1711_greedy.py`: time 0.093 s → 0.062 s; memory 492 KB → 776 KB.

The optimized C++ solution reads with `scanf` into a fixed array of
16 × 3 names of 21 bytes each, enough for n ≤ 16 and 20 letters plus the
terminating zero, instead of a vector of vectors of `std::string` read
through `iostream`. Instead of sorting the three names of a problem, it
scans them with `strcmp` for the least one after the previous choice,
remembers only pointers to the chosen names, and prints them with
`puts`: {1711_greedy_optimized.cpp}.

### Measured gains

Retain the meaningful teaching sources and distinct optimized implementations under [RATING_CRITERIA.md](../../RATING_CRITERIA.md). Paired historical reductions below are measurements, not a universal 30% condition; repeated judge timings alone do not prove an algorithmic speedup.

- `1711_greedy_optimized.cpp`: time reduction +51.61%; memory reduction
  +74.75%; base: `1711_greedy.cpp`.

### Accepted source update

The entries below use the shared [rating criteria](../../RATING_CRITERIA.md) and exact-source Accepted evidence. Earlier performance discussions describe historical runs and snapshots, not a separate current admission rule. Meaningful simple versions and earlier distinct implementations remain available.

`1711_greedy_optimized.go`. Keep the archived algorithm and its boundary rules. Replace fmt scanning and printing with decimal/token conversion and a reused output buffer. Input is read into a byte buffer, trading full-input storage for less general-purpose I/O overhead.

Accepted #11328588 (Go 1.14 x64): **0.031 s / 976 KB**. Archived comparison: `1711_greedy.go` (Go 1.14 x64) — 0.062 s / 1148 KB (#11289207).


`1711_greedy_parsing_optimized.rs`. Use fixed stack storage for the allowed 16 records, three names per record and at most 20 bytes per name. Read names as bounded byte tokens, keep exact lexicographic min-above-previous selection and write the bounded answer once. No input, name or answer heap allocation is required.

Historical Rust source snapshot and paired result follow. The current file is bound to #11330236 (0.015 s / 56 KB) in the table; do not transfer the older memory measurement to it.

Accepted #11329353 (Rust 1.75 x64): **0.015 s / 60 KB**.

## Language notes

One shared policy applies to all five families: top 10 or top 15% for required metrics, replaced by the reference comparison when 1–10 exact-version rivals exist. Rival times below 0.015 s are excluded; our time is floored there. Memory below 1024 KB means time only. There is no separate first-place or 30% improvement requirement.

Optimized C++100 KB passes time rank 1/88; teaching C++ rank 71/88 remains for clarity. Optimized Java 340 KB passes time 5/71, while teaching Java 50/71 does not need a speed pass. Go has one exact rival #9178875 (0.031 s / 1056 KB), time limit 0.046 s: optimized 0.031 s / 976 KB passes time only; teaching 0.062 s / 1148 KB misses time despite fitting its 1214.40 KB memory limit. CPython has 9 exact rivals; third #10751520 (0.078 s / 516 KB) gives time limit 0.093 s. Both Python sources below 1024 KB pass (0.093 and 0.062 s), regardless of the optimized source’s memory rank 20/21. Rust has one exact rival #11232410 (0.015 s / 228 KB), time limit 0.031 s: current optimized #11330236 (0.015 s / 56 KB) passes; teaching 0.046 s remains a simple version. Small-cohort limits replace ordinary ranks, not supplement them. No extra copy is needed where the base already qualifies.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1711_greedy.cpp](1711_greedy.cpp) | G++ 13.2 x64 | greedy | O(n) | AC | 0.031 s | 396 KB | 11304067 |
| [1711_greedy.go](1711_greedy.go) | Go 1.14 x64 | greedy | O(n) | AC | 0.062 s | 1148 KB | 11289207 |
| [1711_greedy.java](1711_greedy.java) | Java 1.8 | greedy | O(n) | AC | 0.140 s | 516 KB | 11289209 |
| [1711_greedy.py](1711_greedy.py) | Python 3.12 x64 | greedy | O(n) | AC | 0.093 s | 492 KB | 11304068 |
| [1711_greedy.rs](1711_greedy.rs) | Rust 1.75 x64 | greedy | O(n) | AC | 0.046 s | 236 KB | 11289213 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1711_greedy_optimized.cpp](1711_greedy_optimized.cpp) | G++ 13.2 x64 | greedy | O(n) | AC | 0.015 s | 100 KB | 11304441 |
| [1711_greedy_optimized.py](1711_greedy_optimized.py) | Python 3.12 x64 | greedy | O(B+nL) | AC | 0.062 s | 776 KB | 11325459 |
| [1711_greedy_optimized.java](1711_greedy_optimized.java) | Java 1.8 | greedy | O(B+nL) | AC | 0.093 s | 340 KB | 11325999 |
| [1711_greedy_optimized.go](1711_greedy_optimized.go) | Go 1.14 x64 | greedy | O(n) | AC | 0.031 s | 976 KB | 11328588 |
| [1711_greedy_parsing_optimized.rs](1711_greedy_parsing_optimized.rs) | Rust 1.75 x64 | greedy, parsing | O(n) | AC | 0.015 s | 56 KB | 11330236 |
