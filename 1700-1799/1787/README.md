# 1787. Queue After Service

[Timus 1787](https://acm.timus.ru/problem.aspx?space=1&num=1787) · difficulty 25 · simulation

Original problem by Bulat Zaynullin, from the Ural Regional Team Programming Contest 2010.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

A traffic light lets k cars turn each minute. During minute i, aᵢ new
cars arrive at the turn, which was empty at the start. How many cars
are waiting after n minutes?

Time limit: 1.0 second. Memory limit: 64 MB.

## Input

The first line contains k and n (1 ≤ k, n ≤ 100). The second line contains
n space-separated arrival counts a₁, …, aₙ (0 ≤ aᵢ ≤ 100).

## Output

The number of waiting cars.

## Checking

Exactly one canonical nonnegative integer token: the queue length after minute n. Token comparison ignores whitespace; different values/spellings, fractions and extra/missing tokens fail. The answer is unique; no numerical tolerance applies.

## Examples

### Example 1

Input:

```
4 5
1 8 2 0 10
```

Output:

```
6
```

### Example 2

Input:

```
3 4
9 0 0 5
```

Output:

```
2
```

## Solution

Start with q₀=0. During minute i there are qᵢ₋₁+aᵢ available cars, and min(k, qᵢ₋₁+aᵢ) leave. Therefore qᵢ=max(0, qᵢ₋₁+aᵢ−k). This is an exact conservation equation, so induction proves that the final counter is the required queue. Unused capacity disappears; it cannot be saved for later minutes. Reading every aᵢ is necessary, giving O(n) time and O(1) queue state.

Input storage differs.

Storage facts for the retained implementations, including input and output: C++/Go/Java (all retained): `O(1)`; Python (basic): `O(I+n)`; Rust (basic): `O(I)`. Here I denotes input bytes; N/n is the item count, D the digit or distinct-name count as defined above, L the relevant text/line length and B fixed I/O storage or a longest-token buffer. Bounded canonical fields can make these input terms constant. The mathematical algorithm and the time bounds in the solution tables are unchanged.

Since aᵢ≤100 and k≥1, 0≤qᵢ≤99 i≤9900. Before service qᵢ₋₁+aᵢ≤9901; ordinary signed int is sufficient and output is at most four digits plus newline. Our examples have queues 0, 4, 2, 0, 6 and 6, 3, 0, 2. In the first, sum(aᵢ)−nk=1, not 6; reversing its arrivals leaves 1, not 6. The published runner uses the manifest's C++ reference for generated cases and compares stored expected outputs for fixed cases. FIFO removal and the maximum suffix sum are alternative mathematical cross-checks, not additional published test oracles.

## Optimized solutions

Every optimized source preserves the same queue recurrence, and all five teaching sources remain. C++ switches iostream to scanf/printf. Java streams through a 256-byte input buffer, 128-byte output buffer and 20-byte digit scratch.

Go parses digits locally through a 256-byte refill buffer; a token can span refills. Its negative accumulator, optional signs and EOF handling preserve legal nonnegative inputs, with no reflection or whole-input retention. Decimal output uses 24-byte scratch/storage and complete writes; at most five output bytes are needed here. Go and Java therefore use O(1) auxiliary storage and O(n) numeric processing (O(I) if physical padding is included).

## Language notes

The readable basic implementations already provide source-verified qualifying coverage for Python; a separate fast file is not required for those families. The current solution tables retain each remaining implementation's own Accepted and paired measurements.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|------------|
| [1787_simulation.cpp](1787_simulation.cpp) | G++ 13.2 x64 | simulation | O(n) | AC | 0.015 s | 392 KB | 11303509 |
| [1787_simulation.go](1787_simulation.go) | Go 1.14 x64 | simulation | O(n) | AC | 0.031 s | 1076 KB | 11289817 |
| [1787_simulation.java](1787_simulation.java) | Java 1.8 | simulation | O(n) | AC | 0.125 s | 1680 KB | 11289820 |
| [1787_simulation.py](1787_simulation.py) | Python 3.12 x64 | simulation | O(n) | AC | 0.078 s | 420 KB | 11289819 |
| [1787_simulation.rs](1787_simulation.rs) | Rust 1.75 x64 | simulation | O(n) | AC | 0.046 s | 248 KB | 11303511 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|------------|
| [1787_simulation_optimized.cpp](1787_simulation_optimized.cpp) | G++ 13.2 x64 | simulation | O(n) | AC | 0.015 s | 124 KB | 11303637 |
| [1787_simulation_optimized.java](1787_simulation_optimized.java) | Java 1.8 | simulation | O(N) time; O(1) auxiliary space | AC | 0.093 s | 352 KB | 11334942 |
| [1787_parsing_optimized.go](1787_parsing_optimized.go) | Go 1.14 x64 | parsing | O(n) | AC | 0.031 s | 792 KB | 11334927 |
