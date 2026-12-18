# 1190. Can a chocolate label with a few percentages be honest?

[Timus 1190](https://acm.timus.ru/problem.aspx?space=1&num=1190) · difficulty 338 · greedy

Original problem by Leonid Volkov, from the Fifth Team Programming Championship for Schoolchildren, March 2, 2002.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

A label lists `N ≤ 5000` ingredients in non-increasing order of their
shares; some shares are printed, in hundredths of a percent. Every real
share is a whole number from 1 to 10000 hundredths, and all of them add up
to exactly 100%. Decide whether real shares exist that agree with the
order and with every printed value.

Time limit: 1 second. Memory limit: 64 MB.

## Input

`N`, then for each ingredient its name, `0`, or `1` and its share.

`1 ≤ N ≤ 5000`. Names are distinct, contain 1 to 16 English letters,
hyphens or underscores, and contain no other characters. Printed shares
are integers from 1 to 10000 and are guaranteed to be non-increasing
in their order on the label, even across ingredients with unknown shares.

## Output

`YES` or `NO`.

## Checking

Repository tests compare the output tokens exactly; whitespace between tokens is insignificant.

## Examples

### Example 1

Input:

```
3
Alpha 1 6000
Beta_mix 0
Gamma 1 1000
```

Output:

```
YES
```

## Acceptance update

Refreshed files: [1190_greedy_parsing_optimized.go](1190_greedy_parsing_optimized.go). Their new exact-source Accepted results are listed in the solution tables. Earlier comparison measurements and rankings for these files refer to preceding source snapshots and are retained as historical evidence. The cached audit confirms qualifying coverage in every available language. Teaching versions are retained for clarity; a source that also serves as the fast version must meet the performance criterion.

## Solution

The input guarantees that the printed shares are already non-increasing;
the two passes below rely on this precondition.

Because shares never grow down the list, an ingredient without a printed
value is at least the next printed value below it (or 1 if there is none)
and at most the last printed value above it (or 10000). Printed values
are fixed. Taking every share at its lowest gives a valid non-increasing
list with the smallest total, and at its highest the largest total.

Every total in between is reachable too: starting from the lowest list,
raise the first share one by one up to its highest value, then the second,
and so on; the list stays non-increasing all the way, and the total grows
by one at each step. So the answer is `YES` exactly when the lowest total
is at most 10000 and the highest total at least 10000. `O(N)`.

Every simple version stores N given/unknown shares, so auxiliary
algorithm storage is O(N), not constant. Python additionally keeps
N-entry low/high arrays and split input tokens; Rust retains the
full input string. With I input bytes their space is O(N+I). C++/
Go/Java bases discard names after reading, keeping only a bounded
current name beside the N shares. Streaming C++/Go/Java variants
need O(1) run state and bounded I/O buffers: Java 1024 bytes,
Go parser 32768 bytes. All have O(N) worst-case arithmetic work,
or O(I+N) including parsing; names have at most 16 characters.
Early NO can reduce actual input work, not the worst-case bound.

Pitfalls:

- an unknown share is still at least 1, which can push the lowest total
  over 100% (test `06`);
- increasing printed shares violate the input guarantee and must not be
  used as a counterexample to the two-pass method;
- with no printed values above, an unknown share can be as large as
  100%, not only as large as the first printed value;
- a label with no printed values at all is always honest, since
  `N ≤ 5000` shares of at least 1 fit into 10000.

The answers were compared with an exact dynamic-programming oracle on
2000 random labels and all six stored tests; generated cases were also
checked.

## Optimized solutions

`1190_greedy_optimized.java`. Java keeps the same minimum/maximum feasible-sum test, but closes each unknown block when the next printed share arrives. That value supplies the lower bound; the previous printed share supplies the upper bound, initially 10000. The trailing unknown block has lower bound one. Every integer total between the two bounds is attainable by a non-increasing assignment, so low<=10000<=high is exact. Skip ingredient names without allocating strings; retain only the last printed position/share and two long totals, instead of an N-element share array. Time O(N) for the bounded names, auxiliary space O(1) with a fixed 1024-byte input buffer.

Java 1.8 exact-source Accepted #11327329 is 0.109 s / 476 KB; saved
cohort time 5/28, memory 1/28. Below 1024 KB only time matters, so
top-10 already qualifies this source. There is no separate first-
place language target and no failure star is required. Earlier
optimized #11324799 at 0.14 s / 1308 KB is retained as a distinct
historical run, not a replacement for the selected Accepted pair. The
teaching Java source remains unchanged.

- `1190_greedy_optimized.java`: 0.109 s / 476 KB; retained teaching base `1190_greedy.java`: 0.171 s / 6296 KB.

C++ and Go process each run of unknown ingredient shares as soon as its next printed share is read. That share is the run's lower bound and the preceding printed share is its upper bound. The trailing run has lower bound one. Only the run length, preceding share and two total bounds are retained, so auxiliary space is constant.

Use the shared [rating criteria](../../RATING_CRITERIA.md) and
the source-bound cache. Python base 1372 KB qualifies on both
metrics; Rust base 448 KB qualifies by time under its one-rival
exact-version reference comparison. Java base 0.171 s / 6296 KB does
not qualify; its distinct 0.109 s / 476 KB streamed version covers
the language. C++ base misses time and its streamed version
qualifies. Go base passes both required metrics, while both Go
optimized sources use time only below 1024 KB and pass their
one-rival comparison. Meaningful simple sources remain unstarred;
qualifying bases are reused without copies. No first-place or
separate 30% gain requirement applies.


`1190_greedy_parsing_optimized.go`. Specialize decimal conversion to nonnegative tokens and process input in 32 KiB blocks. Keep the same lower and upper totals for runs of unknown shares; return NO as soon as the accumulated lower bound exceeds 10000. Complete output before explicit process exit.

This exact source has its own Accepted and meets the shared [rating criteria](../../RATING_CRITERIA.md). Time and memory below come from the same run; repeated runs can differ because of judge timing. Existing simple and distinct optimized implementations are preserved.

Current exact-source Accepted #11330225 (Go 1.14 x64):
**0.031 s / 308 KB**, matching the table and saved source hash.
Previously documented #11329530 at 0.015 s / 392 KB belongs to a
historical run. Its exact-source binding is not established here,
so the table uses the verified #11330225 pair. Older measurements
are retained as history.

## Language notes

These notes describe the simple implementations.

- All languages make two passes, one from each end, keeping the nearest
  printed value.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1190_greedy.cpp](1190_greedy.cpp) | G++ 13.2 x64 | greedy | O(N) | AC | 0.031 s | 432 KB | 11283432 |
| [1190_greedy.go](1190_greedy.go) | Go 1.14 x64 | greedy | O(N) | AC | 0.031 s | 1336 KB | 11283435 |
| [1190_greedy.java](1190_greedy.java) | Java 1.8 | greedy | O(N) | AC | 0.171 s | 6296 KB | 11283438 |
| [1190_greedy.py](1190_greedy.py) | Python 3.12 x64 | greedy | O(N) | AC | 0.062 s | 1372 KB | 11283437 |
| [1190_greedy.rs](1190_greedy.rs) | Rust 1.75 x64 | greedy | O(N) | AC | 0.015 s | 448 KB | 11283442 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1190_greedy_optimized.cpp](1190_greedy_optimized.cpp) | G++ 13.2 x64 | greedy | O(N) | AC | 0.015 s | 108 KB | 11310618 |
| [1190_greedy_optimized.go](1190_greedy_optimized.go) | Go 1.14 x64 | greedy | O(N) | AC | 0.031 s | 908 KB | 11310591 |
| [1190_greedy_optimized.java](1190_greedy_optimized.java) | Java 1.8 | greedy | O(N) time; O(1) auxiliary space | AC | 0.109 s | 476 KB | 11327329 |
| [1190_greedy_parsing_optimized.go](1190_greedy_parsing_optimized.go) | Go 1.14 x64 | greedy, parsing | O(n) time; O(1) state + bounded I/O | AC | 0.031 s | 308 KB | 11330225 |
