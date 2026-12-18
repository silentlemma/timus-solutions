# 1998. Completing ordered lifts despite interruptions

[Timus 1998](https://acm.timus.ru/problem.aspx?space=1&num=1998) · difficulty 378 · two_pointers

Original problem by Denis Dublennykh, prepared by Egor Shchelkonogov.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

Objects have a fixed lifting order. Each ordinary second lifts the first
object not currently held. At a listed interruption second no object is
lifted; instead, release held objects in reverse lifting order until
their total released weight is strictly greater than `k`, or until none
remain. Find the first second when all `n` objects are held
simultaneously. Interruptions after completion have no effect.

Bounds: `1≤n,m≤100000`, `1≤k≤10^9`, weights `1≤w[i]≤10000`, and strictly
increasing interruption times between 1 and `10^9`. Time limit 0.5
seconds; memory 64 MB.

## Input

First `n m k`, then `n` weights in lifting order, then `m` interruption
times. Each weight and time is on its own line.

## Output

One integer: the completion time in seconds.

## Checking

Outputs are compared token by token.

## Examples

```
5 1 4
1
2
3
4
5
4
```

```
8
```

After seconds 1–3 the held weights are 1, 2, 3. At second 4 no lift
occurs. Releasing 3 alone does not exceed 4, so weight 2 must also be
released; the released total is 5. Weight 1 stays held, and seconds 5–8
restore the remaining four objects. Completion is at 8.

## Solution

The held objects always form a prefix of the fixed order: a lift extends
it by one and an interruption removes a suffix. Thus its length `h`
completely describes the physical state.

### Precompute every interruption

Let `P[h]` be the weight of the first `h` objects, with `P[0]=0`. Define
`retreat[h]` as the prefix length remaining after an interruption from
height `h`.

If `P[h]≤k`, all held objects fall, so `retreat[h]=0`. Otherwise the
stopping position is the largest `q<h` with `P[h]−P[q]>k`. It leaves the
fewest objects released while already exceeding the threshold. For
`q>0`, the next larger prefix would have released weight at most `k`.
Equivalently, the answer is the predecessor of the first prefix sum at
least `P[h]−k`, clipped to zero.

Because all weights are positive, `P` strictly increases, and this
predecessor never moves left as `h` increases. Maintain one pointer `q`,
initially zero. For each `h=1..n`, advance it while `q+1<h` and
`P[h]−P[q+1]>k`, then set `retreat[h]=q`. The current pointer remains
admissible when the threshold increases; the stopping test proves no
larger pointer is admissible. Before the total exceeds `k`, it stays
zero. Set `retreat[0]=0`.

The pointer advances at most `n` times across all heights, so all
interruption transitions take linear time to build. Testing `>k` is
essential: a total equal to `k` requires one more release if any held
object remains.

### Jump between events

Maintain the last processed interruption time `time` and the current
height `h`, initially both zero. Before the next interruption at `t`,
exactly `t−time−1` ordinary seconds are available. If they suffice to
lift the remaining `n−h` objects, return `time+n−h`; completion is
strictly before `t`.

Otherwise increase `h` by that number of ordinary seconds, replace it by
`retreat[h]`, and set `time=t`. No lift occurs at `t`. After the final
interruption return `time+n−h`.

Inductively each jump performs exactly the lifts of the literal process,
and the precomputed transition performs exactly its releases. A
completion check returns the first possible finishing second. If the
predicted completion would equal an interruption time, it is blocked and
must be processed as an interruption, not returned. Empty prefixes and
consecutive interruptions need no special simulation loop.

### Complexity and bounds

Time `O(n+m)` and memory `O(n+m)` including stored input, on all five
languages. Auxiliary tables use `O(n)`. Prefix sums are at most `10^9`;
completion is at most `max(t)+n≤1000100000`. The simple C++, Go, Java and Rust files use 64-bit sums and times. Optimized C++ uses int for its running suffix sum and times and uint16_t for weights; optimized Java uses int prefixes with long times and limit. These choices are safe because 1000100000 is below the signed 32-bit maximum. Optimized Go and Rust keep 64-bit sums and times, and Python uses exact integers. A time gap is converted to an index only after checking
that it is smaller than the number of missing objects.

Release until the weight is strictly greater, not merely equal. The
interrupted second contributes no lift. Stop immediately once the whole
prefix is held and ignore later events. Do not simulate every second or
every fallen object: sparse times and repeated deep resets can represent
nearly a billion elementary actions. The release transition depends on
height, not on the number of interruptions already processed.

## Optimized solutions

`1998_two_pointers_optimized.java`. Keep the monotone two-pointer retreat table and the strict comparison with limit. Build prefix weights as the input arrives and consume interruption times one at a time; an early completion still ignores subsequent events. With at most 100000 weights of at most 10000, every prefix and prefix difference is at most 10^9, so int arrays suffice for prefixes and retreat indices. Times and limit remain long, and ordinary=event-time-1 is unchanged. A 4 KB byte parser replaces the generic reader; time O(N+M), storage O(N). The simple versions remain.

Compared with `1998_two_pointers.java`: time 0.125 s → 0.093 s; memory 3104 KB → 1152 KB.

The optimized C++ version keeps the two-pointer algorithm. While reading the weights, it maintains the weight of the current suffix and discards its first item whenever the remaining suffix still exceeds the threshold. The weights fit in 16 bits. Interruption times are processed as they arrive, and reading stops once the final lift is possible. The running time is O(n+m) and extra space is O(n). The Accepted run used 672 KB instead of 2740 KB, with the same 0.015 s runtime.

Python’s retained base #11292425 (0.156 s, 27000 KB) covers its fast set without a copy. Its four exact CPython 3.12 rivals select the third result #11168559 (0.453 s, 25680 KB), giving time and memory limits 0.52095 s and 29532.00 KB. Go uses optimized #11328615 (0.046 s, 8976 KB): against the single exact Go 1.14 rival #10858961, the limits are 0.062 s and 10253.40 KB. Rust uses optimized #11328961 (0.031 s, 2644 KB): its single exact Rust 1.75 rival #10853134 gives limits 0.078 s and 3174.00 KB. Both metrics are required for these three sources. Simple Go #11292424 (0.125 s) fails the time limit; simple Rust #11292427 (6272 KB) fails the memory limit. They remain correct teaching versions. C++ and Java use their distinct optimized sources above; all meaningful simple files remain.

### Accepted source update

The entries below use the shared [rating criteria](../../RATING_CRITERIA.md) and exact-source Accepted evidence. Earlier performance discussions describe historical runs and snapshots, not a separate current admission rule. Meaningful simple versions and earlier distinct implementations remain available.

`1998_two_pointers_optimized.go`. Keep the archived algorithm and its boundary rules. Replace fmt scanning and printing with decimal/token conversion and a reused output buffer. Input is read into a byte buffer, trading full-input storage for less general-purpose I/O overhead.

Accepted #11328615 (Go 1.14 x64): **0.046 s / 8976 KB**. Archived comparison: `1998_two_pointers.go` (Go 1.14 x64) — 0.125 s / 6872 KB (#11292424).

### Accepted source update

The entries below use the shared [rating criteria](../../RATING_CRITERIA.md) and exact-source Accepted evidence. Earlier performance discussions describe historical runs and snapshots, not a separate current admission rule. Meaningful simple versions and earlier distinct implementations remain available.

`1998_two_pointers_implementation_optimized.rs`. Store retreat-history indices in 32 bits within the operation bound instead of machine-sized integers. The sequence of simulation updates is unchanged. Read tokens through a bounded native byte buffer; short tokens stay inline and only long tokens allocate spill storage. Decimal conversion retains the signed bounds without keeping the full command input. The C entry calls the solver directly and flushes Rust output before returning; the archived ordinary-entry implementation remains available.

Accepted #11328961 (Rust 1.75 x64): **0.031 s / 2644 KB**. Archived comparison: `1998_two_pointers.rs` (Rust 1.75 x64) — 0.031 s / 6272 KB (#11292427).

## Language notes

Integer widths follow the bounds above, rather than a uniform porting rule. The optimized C++ suffix accumulator replaces a prefix-sum array, with weights stored in 16 bits. Optimized Java keeps 32-bit prefixes and retreat indices and reads events as they arrive. Optimized Rust stores retreat indices in u32 but retains i64 weight/event arrays and sums; its bounded token reader does not make those arrays disappear. The ordinary Rust file also retains the input String. Python reads and splits the whole input; optimized Go retains the entire input byte buffer as well as its weight, event, prefix and retreat arrays. Basic Go streams tokens through fmt but still stores the arrays. All versions use the same strict release condition and jump between interruptions.

Earlier discussions cited snapshots of 18 and 20 November 2026; their measurements remain historical observations. Exact-source Java Accepted #11326586 is 0.093 s / 1152 KB, with saved Java 1.8 ranks 1/40 in time and 2/40 in memory on 20 November 2026. Those ranks also pass the ordinary shared ranking rule.

Current admission follows the shared [rating criteria](../../RATING_CRITERIA.md) for all five families. Memory below 1024 KB is waived; otherwise both metrics are required. Exact-compiler cohorts of 1–10 rivals use the prescribed reference and tick-aware time allowance instead of rank. There is no separate first-place requirement or 30% improvement rule. Separate simple versions need correctness; a base covering the fast set must also pass the applicable rating criteria.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1998_two_pointers.cpp](1998_two_pointers.cpp) | G++ 13.2 x64 | two_pointers | O(n+m) | AC | 0.015 s | 2740 KB | 11292423 |
| [1998_two_pointers.go](1998_two_pointers.go) | Go 1.14 x64 | two_pointers | O(n+m) | AC | 0.125 s | 6872 KB | 11292424 |
| [1998_two_pointers.java](1998_two_pointers.java) | Java 1.8 | two_pointers | O(n+m) | AC | 0.125 s | 3104 KB | 11325563 |
| [1998_two_pointers.py](1998_two_pointers.py) | Python 3.12 x64 | two_pointers | O(n+m) | AC | 0.156 s | 27000 KB | 11292425 |
| [1998_two_pointers.rs](1998_two_pointers.rs) | Rust 1.75 x64 | two_pointers | O(n+m) | AC | 0.031 s | 6272 KB | 11292427 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1998_two_pointers_optimized.cpp](1998_two_pointers_optimized.cpp) | G++ 13.2 x64 | two_pointers | O(n+m) | AC | 0.015 s | 672 KB | 11310347 |
| [1998_two_pointers_optimized.java](1998_two_pointers_optimized.java) | Java 1.8 | two_pointers | O(N+M) | AC | 0.093 s | 1152 KB | 11326586 |
| [1998_two_pointers_optimized.go](1998_two_pointers_optimized.go) | Go 1.14 x64 | two_pointers | O(n+m) | AC | 0.046 s | 8976 KB | 11328615 |
| [1998_two_pointers_implementation_optimized.rs](1998_two_pointers_implementation_optimized.rs) | Rust 1.75 x64 | two_pointers, implementation | O(n+m) | AC | 0.031 s | 2644 KB | 11328961 |
