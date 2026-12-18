# 1741. Communication Fiend

[Timus 1741](https://acm.timus.ru/problem.aspx?space=1&num=1741) · difficulty 289 · dp

Original problem by Alex Samsonov (prepared by Marina Mukhacheva), from the XIV Open USU Championship.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

Time limit: 1.0 second. Memory limit: 64 MB.

A licensed client of version 1 has to reach version n. Each update
takes version x to version y > x and has a size. A pirated update
makes the client pirated for good; a cracked update installs on any
client; a licensed update installs only on a client that is still
licensed. Find the least total size of updates, or report that version
n cannot be reached.

## Input

n and m (2 ≤ n ≤ 10⁴, 1 ≤ m ≤ 10⁴), then m updates `x y d s`
(1 ≤ x < y ≤ n, 1 ≤ d ≤ 10⁶), where s is `Pirated`, `Cracked` or
`Licensed`.

## Output

If reachable, print Online on the first line and the minimum integer traffic on the second; otherwise print the single line Offline.

## Checking

Tokens are compared exactly, ignoring whitespace. Online must be followed by exactly one decimal integer; Offline has no numeric token. Case, integer spelling and token counts matter. No floating tolerance or alternate path witness is used.

## Examples

### Example 1

Input:

```
4 5
1 4 15 Licensed
1 2 2 Pirated
2 4 1 Licensed
2 3 3 Cracked
3 4 4 Pirated
```

Output:

```
Online
9
```

### Example 2

Input:

```
4 2
1 2 3 Pirated
2 4 1 Licensed
```

Output:

```
Offline
```

## Solution

Updates only raise the version, so the versions can be handled in
increasing order, each after everything that leads to it. The state is
the version together with whether the client is still licensed or
already pirated. From each reached state, a pirated update leads to the
pirated state of its target, a cracked one keeps the state, and a
licensed one is allowed only from the licensed state. The answer is
the smaller of the two values at version n. `O(n + m)`.

The simple implementations store n+1 adjacency containers, m updates and two costs per version, giving O(n+m) auxiliary space as well as time. C++/Go/Rust use typed edge records, Java has per-edge long[] objects and per-vertex containers, and Python stores tuples, decoded kind strings and per-vertex lists: equal asymptotic bounds do not mean equal memory overhead. Simple Rust and the whole-input Python variants also retain/read I physical input bytes, for O(I+n+m) peak storage; the compact array Python parser processes lines instead. A legal path has at most n−1 updates and total size at most 9999·10⁶=9999000000, so costs need 64 bits while a single edge weight and all indices fit 32 bits. Python uses arbitrary-precision integers; its infinity sentinel does not convert finite costs to float.

Compact C++/Java and array Python retain flat head/to/link/weight/kind arrays and two cost arrays: still O(n+m), with fewer objects and compact cells. The dedicated Go compact source similarly flattens edges, uses int32 indices and int64 weights, but retains its loop over the two license states; it does not branch just once per edge like those three versions. The newer parsing Python source retains adjacency tuples and whole-input token peak storage, while flattening only the two DP lists and keeping kinds as bytes; it is distinct from the compact-array implementation. Fixed I/O buffers and runtime/allocator overhead are separate. One displayed timer tick is not reliable acceleration evidence. All meaningful simple and distinct versions remain.

In our first example, pirated 1→2, cracked 2→3 and pirated 3→4 cost 2+3+4=9, beating the direct licensed cost 15. The cheap licensed 2→4 cannot follow piracy. In the second, the only version path has that forbidden transition, so the answer is Offline.

Pitfalls:

- the total can reach about 10¹⁰, more than 32 bits hold;
- a cracked update keeps a licensed client licensed;
- it does not matter whether version n ends up licensed.

Stored and generated fixtures are checked independently by Dijkstra on the expanded graph of version/license states, including the 9999-edge maximum-size chain; this is local verification, separate from Accepted measurements.

## Optimized solutions

`1741_dp_optimized.go`. Keep the two-state DAG DP: state zero is still licensed, state one is pirated. Process versions in increasing order because every update goes to a larger version; P enters state one, C preserves state, and L is unavailable from state one. Store edges in flat forward-star arrays with int32 endpoints/links, byte kinds and int64 weights, replacing nested slices of padded structs. Keep costs in int64 because a path can exceed 32-bit total size. Parsing only the first letter distinguishes the three stated update words while consuming each complete token. Time and storage O(n+m), including initialization. Portable os.Stdin.Read/os.Stdout.Write and direct integer conversion use fixed 4096-byte input and output buffers. Partial writes are handled before reusing the output buffer. The original simple Accepted source is preserved.

Compared with `1741_dp.go`: time 0.046 s → 0.031 s; memory 3284 KB → 1 184 KB.

For C++, Java and compact-array Python: Keep the increasing-version DAG DP with clean and pirated license states. Flat edge arrays replace per-vertex containers and edge objects. A pirated update transfers the minimum of both states only to the pirated state; a cracked update preserves either state, and a licensed update accepts only the clean state. Branch once per update type. Path costs require 64-bit values, while vertex IDs and edge fields fit compact cells. No priority queue or Dijkstra traversal is needed.

- `1741_dp_optimized.cpp`: 0.015 s / 196 KB; base `1741_dp.cpp`: 0.031 s / 1068 KB; relative change: time -51.6%, memory -81.6%.
- `1741_dp_optimized.java`: 0.093 s / 748 KB; base `1741_dp.java`: 0.156 s / 5788 KB; relative change: time -40.4%, memory -87.1%.
- `1741_dp_optimized.py`: 0.109 s / 972 KB; base `1741_dp.py`: 0.109 s / 6872 KB; relative change: time -0.0%, memory -85.9%.

### Accepted source update

The entries below use the shared [rating criteria](../../RATING_CRITERIA.md) and exact-source Accepted evidence. Earlier performance discussions describe historical runs and snapshots, not a separate current admission rule. Meaningful simple versions and earlier distinct implementations remain available.

`1741_dp_parsing_optimized.py`. Flatten the two dynamic-programming states and store character kinds as bytes, removing the inner loop over two states while preserving both transitions. The standalone program flushes both output streams before os._exit(0), avoiding interpreter teardown after the complete answer has been written. This changes process shutdown, not the mathematical algorithm; the simple version remains available.

Accepted #11328660 (Python 3.12 x64): **0.093 s / 5352 KB**. Archived comparison: `1741_dp.py` (Python 3.12 x64) — 0.109 s / 6872 KB (#11308920).

## Language notes

Use the shared [criteria](../../RATING_CRITERIA.md) for all families: top 10 OR top 15% in applicable metrics, time alone below 1024 KB, and the sparse-reference override when the exact compiler has 1–10 rivals. Exclude foreign times below 0.015 s; take the larger relative or one-tick time allowance. No first-place-only or 30%-improvement admission rule applies. Historical paired changes above remain observations.

In the cached current cohorts, C++ has 56 rivals: base time 26/57 and memory 13/57 fail, compact 196 KB passes time alone at 1/57. Java has 19 rivals: base time 6/20 and memory 5/20 both pass top 10; compact 748 KB passes time at 1/20. Go has no current-compiler rivals, but two Go 1.3 results after same-family fallback: base time 1/3 and memory 2/3 pass, compact time/memory 1/3 pass. This is a numerical pass, not peerless qualitative admission.

CPython has six exact rivals, not all ten current Python/PyPy entries. Third #11147770 (0.093 s/6632 KB) gives limits 0.109 s/7626.80 KB. Base 0.109 s/6872 KB and parsing 0.093 s/5352 KB pass both; compact-array 0.109 s/972 KB passes time alone. Rust has one exact Rust 1.75 rival, #11239456 (0.031 s/2568 KB), giving 0.046 s/2953.20 KB limits: the simple 0.015 s/2164 KB passes both and covers Rust without a duplicate. All source bytes, Accepted IDs and paired time/memory are unchanged; no new submission is needed.

## Solutions

The simple table includes the preferred teaching sources and preserved Accepted alternatives. The language notes identify the preferred base for each family.

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1741_dp.cpp](1741_dp.cpp) | G++ 13.2 x64 | dp | O(n + m) | AC | 0.031 s | 1068 KB | 11308918 |
| [1741_dp.go](1741_dp.go) | Go 1.14 x64 | dp | O(n + m) | AC | 0.046 s | 3284 KB | 11289495 |
| [1741_dp.java](1741_dp.java) | Java 1.8 | dp | O(n + m) | AC | 0.156 s | 5788 KB | 11308919 |
| [1741_dp.py](1741_dp.py) | Python 3.12 x64 | dp | O(n + m) | AC | 0.109 s | 6872 KB | 11308920 |
| [1741_dp.rs](1741_dp.rs) | Rust 1.75 x64 | dp | O(n + m) | AC | 0.015 s | 2164 KB | 11289501 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1741_dp_optimized.cpp](1741_dp_optimized.cpp) | G++ 13.2 x64 | dp | O(N+M) | AC | 0.015 s | 196 KB | 11309342 |
| [1741_dp_optimized.java](1741_dp_optimized.java) | Java 1.8 | dp | O(N+M) | AC | 0.093 s | 748 KB | 11309343 |
| [1741_dp_optimized.py](1741_dp_optimized.py) | Python 3.12 x64 | dp | O(N+M) | AC | 0.109 s | 972 KB | 11309341 |
| [1741_dp_optimized.go](1741_dp_optimized.go) | Go 1.14 x64 | dp | O(n+m) | AC | 0.031 s | 1184 KB | 11325051 |
| [1741_dp_parsing_optimized.py](1741_dp_parsing_optimized.py) | Python 3.12 x64 | dp, parsing | O(n + m) | AC | 0.093 s | 5352 KB | 11328660 |
