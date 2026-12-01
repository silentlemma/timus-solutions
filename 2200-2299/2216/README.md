# 2216. Fewest watched elevators that every route from bottom to top must use

[Timus 2216](https://acm.timus.ru/problem.aspx?space=1&num=2216) · difficulty 662 · prefix_sums

Original problem by Matvey Dmitriev, from the ICPC Ural Regional Contest qualifier 2025.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

A building has floors 1 … N and K elevators, elevator i moving between
any floors of [lᵢ, rᵢ]. Put cameras into as few elevators as possible
so that everyone who goes from floor 1 to floor N rides at least one
watched elevator, or print −1. Floors can only be reached using elevators,
and every floor is reachable from every other floor. The limits are
1 second and 256 MB.

## Input

First line: N and K, 1 ≤ N,K ≤ 100000. The next K lines contain lᵢ,rᵢ, with 1 ≤ lᵢ ≤ rᵢ ≤ N. Elevators are distinct even when their intervals coincide; lᵢ=rᵢ is allowed. Every pair of floors is mutually reachable using the supplied elevators. Transfers may use a single common endpoint floor; overlapping gaps are not required. No sorting order is promised.

## Output

The fewest cameras, or −1.

## Checking

The manifest selects exact comparison. run_tests.py compares complete output strings after rstrip() on both sides. Only trailing whitespace is ignored; leading whitespace, leading zeroes, a plus sign, decimal notation and extra tokens are not normalized. Output the unique minimum number of cameras, or -1 when N=1.

## Examples

### Example 1

Input:

```
7 3
1 3
3 5
5 7
```

Output:

```
1
```

### Example 2

Input:

```
4 4
1 2
1 2
2 4
2 4
```

Output:

```
2
```

## Solution

Watching an elevator is equivalent to removing it from routes that evade every camera. If every gap still has an unwatched elevator crossing it, all floors are reachable without cameras: start with the reachable prefix ending at floor t; an elevator crossing gap (t,t+1) starts at a reachable floor and extends that prefix. Repeat until N. Hence any camera set preventing an unwatched route must remove every crossing elevator at some gap. Conversely, removing all elevators at one gap disconnects the endpoints. This proves the minimum-gap formula, not merely an upper bound. Closed intervals meeting at one floor permit transfers. For N=1 the empty route uses no elevator, so it cannot be caught. Stationary intervals contribute +1 and -1 at the same index and cancel.

In the basic one-based array, difference[f] contributes to gap (f,f+1), with +1 at l and -1 at r. Compact indexing uses +1 at l-1 and -1 at r-1: entry i represents gap (i+1,i+2). The final entry is beyond the last real gap, so Python removes it with pop() and Go/Rust scan N-1 entries. The explanatory source comment follows this exact mapping.

All differences, prefixes and answers have magnitude at most K ≤ 100000, so signed32-bit storage is safe; unsigned difference storage would be inappropriate. Complete time is O(I+N+K), where I counts input bytes. Difference storage is O(N), not O(1). Basic Go retains ioutil.ReadAll plus a machine-int array (64-bit on accepted x64), basic Python retains the read().split() token list even through its map iterator plus an integer list, and basic Rust retains a full String plus i32 array: these require O(I+N). C++ streams into an int vector and Java into an int array using its actual65536-byte FastInput buffer, O(N) plus bounded readers.

Own example1 is a chain [1,3],[3,5],[5,7]; one camera on any link catches all routes, so answer1. Own example2 has two copies each of [1,2] and [2,4]; every gap has two elevators, and one camera always leaves a complete route, so answer2. Both inputs differ from the original examples while retaining stored outputs.

## Optimized solutions

All nine files use the same difference-array/minimum-prefix algorithm. The optimized versions change parsing, integer representation and process cleanup, not the cut proof. Go replaces full ReadAll and machine ints with a default4096-byte bufio.Reader, ReadByte parser and N int32 entries; strconv prints the one integer. Rust replaces full read_to_string with locked BufRead fill_buf/consume parsing and N i32 entries. Both use O(N) storage plus bounded input buffers. They return early at N=1 because the remaining elevators cannot affect -1.

The renewed earlier optimized Python reads 4096-byte blocks, carries a split token, stores N signed array("i") entries, removes the final non-gap entry and lazily computes min(accumulate(...)) without a prefix list. It flushes both output streams before os._exit(0). This reduces peak input storage and avoids interpreter teardown after the complete answer is written. The distinct parsing-optimized Python retains its os.read-based reader, N+1 entries and explicit prefix loop. Both use O(N) storage plus bounded block/token memory.

All paired historical observations are preserved: earlier optimized Python#11317733 0.156s/1560KB versus basic#11322090 0.14s/14948KB; optimized Go#11317737 0.031s/1312KB versus basic#11322089 0.015s/5784KB; optimized Rust#11317747 0.015s/596KB versus basic#11322092 0.062s/3156KB. Current unchanged parsing-Python#11328766 is0.14s/972KB. A memory saving or one timer tick does not prove a portable speedup. The renewed Python source has its own Accepted #11334131: 0.14 s / 908 KB. Earlier time/memory pairs remain historical observations; they do not describe the changed bytes. All five simple versions and meaningful comments are preserved.

## Language notes

Shared [rating criteria](../../RATING_CRITERIA.md) apply: ordinary top10 OR top15%, shared ties and rounded-up percentages; with1–10 eligible rivals on the EXACT compiler, first/second/third reference REPLACES ranks, allowing15% with at least one displayed time tick. Our memory below1024KB is excluded; otherwise BOTH metrics apply. Exclude our author and foreign times below0.015s before selecting cohorts; floor only our faster times. No first-place,30%-gain or absent-rival shortcut.

C++800KB qualifies by TIME9/37. Java has TWO exact1.8 rivals, SECOND#11173536: time limit0.32315s; our0.125s/960KB qualifies by TIME only. Go has ONE exact1.14 reference#11235396: limits0.062s/3468.40KB; basic0.015s/5784KB fails memory, optimized0.031s/1312KB passes BOTH. Rust has TWO exact1.75 references, SECOND#11247051: limits0.062s/717.60KB; basic0.062s/3156KB fails memory, optimized0.015s/596KB passes TIME only. Python's saved exact-compiler reference gives limits 0.35880 s / 1398.40 KB. The renewed optimized source uses 908 KB, so memory is waived and 0.14 s passes time. The unchanged parsing-optimized source also qualifies at 0.14 s / 972 KB. The old asterisk no longer applies to the renewed source; distinct accepted alternatives and teaching files remain.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|---|
| [2216_prefix_sums.cpp](2216_prefix_sums.cpp) | G++ 13.2 x64 | prefix_sums | O(I+N+K) | AC | 0.046 s | 800 KB | 11321723 |
| [2216_prefix_sums.go](2216_prefix_sums.go) | Go 1.14 x64 | prefix_sums | O(I+N+K) | AC | 0.015 s | 5784 KB | 11322089 |
| [2216_prefix_sums.java](2216_prefix_sums.java) | Java 1.8 | prefix_sums | O(I+N+K) | AC | 0.125 s | 960 KB | 11321729 |
| [2216_prefix_sums.py](2216_prefix_sums.py) | Python 3.12 x64 | prefix_sums | O(I+N+K) | AC | 0.14 s | 14948 KB | 11322090 |
| [2216_prefix_sums.rs](2216_prefix_sums.rs) | Rust 1.75 x64 | prefix_sums | O(I+N+K) | AC | 0.062 s | 3156 KB | 11322092 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|---|
| [2216_prefix_sums_optimized.py](2216_prefix_sums_optimized.py) | Python 3.12 x64 | prefix_sums | O(I+N+K) | AC | 0.14 s | 908 KB | 11334131 |
| [2216_prefix_sums_optimized.go](2216_prefix_sums_optimized.go) | Go 1.14 x64 | prefix_sums | O(I+N+K) | AC | 0.031 s | 1312 KB | 11317737 |
| [2216_prefix_sums_optimized.rs](2216_prefix_sums_optimized.rs) | Rust 1.75 x64 | prefix_sums | O(I+N+K) | AC | 0.015 s | 596 KB | 11317747 |
| [2216_prefix_sums_parsing_optimized.py](2216_prefix_sums_parsing_optimized.py) | Python 3.12 x64 | prefix_sums, parsing | O(I+N+K) | AC | 0.14 s | 972 KB | 11328766 |
