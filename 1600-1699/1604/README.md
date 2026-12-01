# 1604. In the Country of Fools

[Timus 1604](https://acm.timus.ru/problem.aspx?space=1&num=1604) · difficulty 139 · greedy

Original problem by Alexander Ipatov (idea by Alexander Toropov), from the Ninth Ural State University Open Personal Contest, March 1, 2008.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

There are k kinds of speed limit signs, nᵢ signs of kind i, at most
10000 signs in all. Place them all along a road so that drivers change
speed as often as possible: a change happens at the first sign and at
every sign that differs from the one before. Any best order is
accepted.

Time limit: 1 second. Memory limit: 64 MB.

## Input

k, then n₁, …, nₖ, where 1 ≤ k ≤ 10000, each nᵢ is positive,
and their sum is at most 10000.

## Output

Print exactly n=Σnᵢ integer IDs in road order, each in 1..k, using ID i exactly nᵢ times. Maximize the changes, counting the first sign as a change. Any optimal order is valid; the example is only one witness.

## Checking

The local checker tokenizes whitespace and requires exactly n digit-only integer tokens. It verifies every required multiplicity nᵢ; together with the length check this also excludes IDs outside 1..k. It counts equal adjacent pairs and requires exactly max(0,2 m−n−1), where m=max nᵢ, giving n−max(0,2 m−n−1) speed changes. It does not compare against the expected witness file: a different optimal order is accepted, with arbitrary spaces/newlines between IDs. Missing/extra tokens, wrong counts, invalid IDs and a suboptimal adjacency count are rejected.

## Examples

### Example 1

Input:

```
3
3 1 1
```

Output:

```
1 2 1 3 1
```

Here m=3,n=5 and the minimum equal-neighbor count is 0. The shown order uses the first kind three times and each other kind once. Swapping kinds 2 and 3 is another valid answer. The previous published example is retained as test 08.

## Solution

Changing speed as often as possible means having as few equal
neighbours as possible. Let m be the largest count and n the total. The
other n − m signs split the m signs of the commonest kind into at most
n − m + 1 groups, so at least max(0, 2 m − n − 1) neighbours are equal.

A greedy order reaches this bound: always place the kind with the most
signs left, unless it was the previous sign, in which case place the
kind with the second most. A heap gives both in `O(log(k+1))`, so the whole
order takes `O(n log(k+1))`.

The tests use a checker that counts the equal neighbours and compares
them with the bound. The bound itself was checked against an exhaustive
search over all orders of small sets of signs.

Pitfalls:

- equal neighbours are unavoidable exactly when 2 m > n + 1, and the
  greedy puts them together at the end (test 05); at 2 m = n + 1 they
  can still be avoided (tests 02 and 04);
- taking the commonest kind every time without looking at the previous
  sign repeats it; taking kinds in turn ignores the counts and can run
  out of other kinds too early (test 07).

For every valid k≥1 the heap construction uses O(n log(k+1)) time, including the Θ(n) output when k=1; n≥k also covers building the heap. This counts bounded integer operations and emitted IDs, with raw text parsing accounted separately. The active heap stores O(k) entries and the greedy state is O(1). Teaching C++/Java/Python and both teaching/parsing Rust retain O(n) answers or decimal text (IDs have at most five digits); teaching Go streams buffered output and needs O(k) live heap storage. Packed C++ streams too but reserves a fixed array of 10000 ints, regardless of k. Typed Go and optimized Java use O(k) heap storage and fixed output buffers. Packed Python uses O(k) heap entries and 256-ID output chunks, with input tokens released before the loop; whole-input/token storage contributes O(I) during reading. Streaming Rust still retains O(I+k) input/heap storage, while parsing Rust also retains the full output, unlike the streaming alternative. Runtime allocation/GC overhead is separate from these live data bounds.

## Optimized solutions

`1604_constructive.py`. A different constructive algorithm avoids the heap. Here T=n and K=k. Choose a most numerous kind A. When f_A≤ceil(T/2), place its copies in even slots first and fill the remaining even/odd slots by the other kinds; each remaining frequency is at most f_A, so a wrapped group cannot meet its own even segment. When A dominates, begin with 2 f_A−T copies of A, then alternate each remaining sign with A; the equal-neighbor count is exactly max(0,2 f_A−T−1), matching the unavoidable lower bound. This linear construction accepts any optimal witness, not only the heap order. Uint 16 counters and answer IDs fit because K,T≤10000; Input refills use 512-byte blocks plus an incomplete token; output uses 128-ID blocks. Temporary slice arrays remain within O(T) storage. O(K+T) time and O(K+T) storage, with no sorted index array. Preserve both heap teaching and optimized heap sources. The selected exact CPython receipt is 0.062 s / 944 KB.

Exact-source Python 3.12 x64 Accepted #11327876: 0.062 s / 944 KB. Saved 2026-11-20 compiler-cohort ranks, time then memory: 1/112; 1/112. Strict admission uses time only below 1024 KB: top ten or top 15%, ties share rank and percentage cutoff rounds up. Both metrics rank first; no asterisk. The preserved previous variant has its own paired receipt #11304460 (Python 3.12 x64): 0.093 s / 1028 KB; do not mix measurements or runtimes. All teaching sources remain unchanged.

- `1604_constructive.py`: 0.062 s / 944 KB; retained teaching base `1604_greedy.py` (Python 3.12 x64): 0.093 s / 1776 KB.

The optimized C++ solution packs a kind and its count into one `int`,
count·2¹⁴ + kind: both are at most 10000, below 2¹⁴ = 16384, so the two
fields never overlap, and comparing the packed numbers compares first
the counts and then the kinds, as with the pairs. The heap is a fixed
array of 10000 such numbers run by `std::push_heap` and `std::pop_heap`
instead of a `priority_queue` of pairs, and the kinds are printed with
`printf` as they come instead of being collected in a string:
[1604_greedy_optimized.cpp](1604_greedy_optimized.cpp).

The optimized Go solution writes its own heap over a slice of signs,
reserved for k entries, instead of `container/heap`, which turns every
pushed and popped sign into an `interface{}` value and allocates it. The
numbers are parsed byte by byte from the `bufio.Reader` instead of with
`fmt.Fscan`: [1604_greedy_optimized.go](1604_greedy_optimized.go).

The optimized Java solution passes the `PriorityQueue` an ordinary
`Comparator` class instead of a lambda, whose first use loads extra
machinery of the runtime. When a kind is placed, its array is taken out
of the heap anyway, so the solution lowers the count in that array and
puts it back instead of creating a new one for every sign. The kinds go
out through a `BufferedWriter` instead of a `StringBuilder`:
[1604_greedy_optimized.java](1604_greedy_optimized.java).

The optimized Python solution packs the heap entry (−count, kind) into
one integer, −count·(k + 1) + kind, instead of a tuple: the kind is from
1 to k, below the base k + 1, so the integers compare exactly like the
tuples, and `divmod` recovers both fields. It reads the input as bytes,
frees the list of tokens before the main loop, and writes the kinds in
chunks of 256 instead of keeping the whole order in memory:
[1604_greedy_optimized.py](1604_greedy_optimized.py).

The optimized Rust solution writes each kind through a `BufWriter` as it
is placed instead of collecting up to 10000 strings in a `Vec` and
joining them into one more string: [1604_greedy_optimized.rs](1604_greedy_optimized.rs).

### Measured gains

The following percentages are historical comparisons of the paired receipts shown in the tables, not current admission requirements. All versions remain Accepted. Negative reduction denotes increased cost; one timing pair does not establish a general speedup. The asterisk concerns the shared rating target only.

- `1604_greedy_optimized.cpp`: time reduction +0.00%; memory reduction
  +49.32%; base: `1604_greedy.cpp`.

- `1604_greedy_optimized.go`: time reduction +51.61%; memory reduction
  +49.27%; base: `1604_greedy.go`.

- `1604_greedy_optimized.java`: time reduction +19.87%; memory reduction
  +64.35%; base: `1604_greedy.java`.

- `1604_greedy_optimized.py`: time reduction +0.00%; memory reduction
  +42.12%; base: `1604_greedy.py`.

- `1604_greedy_optimized.rs`: time reduction -313.33%; memory reduction
  +56.70%; base: `1604_greedy.rs`.

### Accepted source update

The entries below use the shared [rating criteria](../../RATING_CRITERIA.md) and exact-source Accepted evidence. Earlier performance discussions describe historical runs and snapshots, not a separate current admission rule. Meaningful simple versions and earlier distinct implementations remain available.

`1604_greedy_parsing_optimized.rs`. Retain the archived algorithm and its integer types. Convert decimal integer tokens directly instead of calling the general string parser; negative values are accumulated with their sign so the minimum signed value remains representable. Existing input storage and algorithmic bounds are unchanged.

Accepted #11328575 (Rust 1.75 x64): **0.031 s / 988 KB**. Archived comparison: `1604_greedy.rs` (Rust 1.75 x64) — 0.015 s / 1044 KB (#11288144).

## Language notes

All twelve meaningful files remain. Current cached numerical coverage is supplied by the C++/Go/Java teaching and optimized heaps, Python `1604_constructive.py`, and Rust `1604_greedy_parsing_optimized.rs`; each has its own source-bound Accepted evidence. The retained packed Python heap and streaming Rust heap still carry their existing rating-target asterisks, not correctness warnings. Separate teaching files need correctness, not fast rankings. Apply the shared [rating criteria](../../RATING_CRITERIA.md), ignoring memory only for candidates strictly below 1024 KB. Thus the 944-KB constructive Python and 988-KB parsing Rust use time only, while 1028-KB packed Python, 1108-KB Go and 1232-KB Java still compare both applicable metrics. The Rust parser keeps the teaching output list; it is not the streaming file. Historical percentage gains below are observations, not a separate 30% admission rule. Source bytes, comments and all paired Accepted measurements are unchanged.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1604_greedy.cpp](1604_greedy.cpp) | G++ 13.2 x64 | greedy | O(n log(k+1)) | AC | 0.015 s | 292 KB | 11288133 |
| [1604_greedy.go](1604_greedy.go) | Go 1.14 x64 | greedy | O(n log(k+1)) | AC | 0.031 s | 2184 KB | 11288136 |
| [1604_greedy.java](1604_greedy.java) | Java 1.8 | greedy | O(n log(k+1)) | AC | 0.156 s | 3456 KB | 11288142 |
| [1604_greedy.py](1604_greedy.py) | Python 3.12 x64 | greedy | O(n log(k+1)) | AC | 0.093 s | 1776 KB | 11288140 |
| [1604_greedy.rs](1604_greedy.rs) | Rust 1.75 x64 | greedy | O(n log(k+1)) | AC | 0.015 s | 1044 KB | 11288144 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1604_greedy_optimized.cpp](1604_greedy_optimized.cpp) | G++ 13.2 x64 | greedy | O(n log(k+1)) | AC | 0.015 s | 148 KB | 11304457 |
| [1604_greedy_optimized.go](1604_greedy_optimized.go) | Go 1.14 x64 | greedy | O(n log(k+1)) | AC | 0.015 s | 1108 KB | 11304458 |
| [1604_greedy_optimized.java](1604_greedy_optimized.java) | Java 1.8 | greedy | O(n log(k+1)) | AC | 0.125 s | 1232 KB | 11304459 |
| [1604_greedy_optimized.py](1604_greedy_optimized.py) \* | Python 3.12 x64 | greedy | O(n log(k+1)) | AC | 0.093 s | 1028 KB | 11304460 |
| [1604_constructive.py](1604_constructive.py) | Python 3.12 x64 | constructive | O(K+T) time and storage | AC | 0.062 s | 944 KB | 11327876 |
| [1604_greedy_optimized.rs](1604_greedy_optimized.rs) \* | Rust 1.75 x64 | greedy | O(n log(k+1)) | AC | 0.062 s | 452 KB | 11304461 |
| [1604_greedy_parsing_optimized.rs](1604_greedy_parsing_optimized.rs) | Rust 1.75 x64 | greedy, parsing | O(n log(k+1)) | AC | 0.031 s | 988 KB | 11328575 |

\* Accepted; the rating target under [RATING_CRITERIA.md](../../RATING_CRITERIA.md) is not yet met. This version may be optimized further.
