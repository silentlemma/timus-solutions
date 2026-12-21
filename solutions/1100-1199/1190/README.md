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

C++ and Go count consecutive unknown shares. Java computes the same count from the gap between printed indices, starting with previous index −1. At each printed share, the current value bounds the run below and the previous value bounds it above. The initial upper bound is 10000 and the final lower bound is 1, even if no share is printed. Go can stop when the accumulated lower bound exceeds 10000. All three use constant auxiliary space under the stated token bounds.

Compared with the basic versions in the tables, the recorded runs show these differences. A single timing tick does not establish a repeatable speedup.

- **C++** — less time, less memory.
- **Java** — less time, less memory.
- **Go** — same time, less memory.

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
| [1190_greedy_optimized.cpp](1190_greedy_optimized.cpp) | G++ 13.2 x64 | greedy | O(N) | AC | 0.015 s | 112 KB | 11344137 |
| [1190_greedy_optimized.java](1190_greedy_optimized.java) | Java 1.8 | greedy | O(N) time; O(1) auxiliary space | AC | 0.109 s | 500 KB | 11344167 |
| [1190_greedy_parsing_optimized.go](1190_greedy_parsing_optimized.go) | Go 1.14 x64 | greedy, parsing | O(n) time; O(1) state + bounded I/O | AC | 0.031 s | 304 KB | 11344146 |
