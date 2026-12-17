# 1795. Counting visits before a queue marker

[Timus 1795](https://acm.timus.ru/problem.aspx?space=1&num=1795) · difficulty 253 · simulation

Original problem by Andrew Gein, from the Ural Regional Team Programming Contest 2010.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

A queue contains n customers followed by a marker. The shop stocks m products. Each counter visit takes one minute. A customer buys the requested amount and leaves if enough is available, or leaves empty-handed if none remains. When stock is positive but insufficient, the customer notes the remaining stock, lets exactly one queue entry pass and calls to confirm the new amount. On returning, the customer buys the entire remainder if it is unchanged, leaves if it is zero, or repeats the call and swap if it has decreased but is positive. How many minutes pass before the marker reaches the front?

Time limit: 1 second. Memory limit: 64 MB. A half-minute call overlaps the next visit. If the marker moves to the front, counting stops immediately.

## Input

The first line contains m (1 ≤ m ≤ 1000), followed by m lines `amount of name` describing the initial stock. The next line contains n (1 ≤ n ≤ 1000), followed by n descriptions in the same format, in queue order before the marker. Each amount is an integer in 1..1000. Names are nonempty lowercase Latin strings of length at most 20; initial shop names are pairwise distinct. A customer may request an absent product.

## Output

The number of minutes.

## Checking

Compare output tokens; extra whitespace does not matter.

## Examples

### Example 1

Input:

```
2
4 of pears
2 of plums
4
6 of pears
1 of pears
5 of plums
1 of dates
```

Output:

```
7
```

## Solution

Keep each customer's original request and the positive stock amount quoted at their last call, initially -1. On every visit, increment the answer. If stock covers the original request, sell that amount; if stock equals the remembered amount, sell all of it; if stock is zero, the customer leaves. Otherwise remember the new amount and let exactly one person ahead. If no other customer remains, the marker moves first and counting stops. Stock never increases, so after a call it cannot later cover the larger original request; the conditions implement the stated rules exactly. Queue order and stock are preserved after every transition, proving the simulation correct.

There are at most 2n visits. Group transitions at a calling customer A. If the next customer B leaves, one call is charged to one departure. If B also calls, neither call changes stock: A now buys all their quoted stock and leaves, then B also leaves (their product is either unchanged or emptied by A). Thus two calls can be charged to two departures. Noncalling visits are departures; the only final unpaired call lets the marker pass. In particular there cannot be quadratically many calls. The simple Go source still copies the remaining queue on a call, costing O(n²) total copying in the worst case; this is not cubic. The other simple queues insert at position 1 in constant time, so their counter simulation takes O(n) operations, excluding map lookup.

Write P=m, C=n, K=P+C and I for physical input bytes; names have bounded length 20. Simple C++ uses an ordered map, including zero entries for absent products, and takes O(K log(K+2)+I). Simple Go has expected O(C²+P+I) time; the other hash-map bases have expected O(K+I). A conservative collision worst-case bound is O(K²+I) for those hash-map bases. Live queue/map storage is O(K); Python tokens and both Rust whole-input readers additionally require O(I) input storage. Go may allocate O(C²) queue-copy elements cumulatively; this is allocation volume, not a claim that all copies remain live.

## Optimized solutions

All five compact versions use a hash table to assign product IDs while reading. Zero represents missing products. C++ uses a 4096-byte fread buffer. Java stores the order separately from customer records. A front index and adjacent swaps make each visit constant time. With bounded names this takes expected O(I+K) time including parsing, or O(I+KP) if hash collisions force linear searches. Storage is O(K) plus input buffers. Rust retains the full I-byte input to borrow its keys.

## Language notes

C++, Go and Rust reduced memory at equal time. Java and Python reduced both measurements. In the example A calls about four pears, B buys one, A calls about three, C calls about two plums, A buys three pears, C buys two plums and D leaves without dates. These are seven visits.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1795_simulation.cpp](1795_simulation.cpp) | G++ 13.2 x64 | simulation | O(K log(K+2)+I) | AC | 0.015 s | 556 KB | 11333869 |
| [1795_simulation.go](1795_simulation.go) | Go 1.14 x64 | simulation | Expected O(C²+P+I); worst O(K²+I) | AC | 0.031 s | 6256 KB | 11333234 |
| [1795_simulation.java](1795_simulation.java) | Java 1.8 | simulation | Expected O(K+I); worst O(K²+I) | AC | 0.125 s | 4616 KB | 11333871 |
| [1795_simulation.py](1795_simulation.py) | Python 3.12 x64 | simulation | Expected O(K+I); worst O(K²+I) | AC | 0.093 s | 1016 KB | 11333866 |
| [1795_simulation.rs](1795_simulation.rs) | Rust 1.75 x64 | simulation | Expected O(K+I); worst O(K²+I) | AC | 0.031 s | 632 KB | 11333951 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1795_hashing_simulation_optimized.cpp](1795_hashing_simulation_optimized.cpp) | G++ 13.2 x64 | hashing, simulation | Expected O(K+I); worst O(KP+I) | AC | 0.015 s | 264 KB | 11326987 |
| [1795_simulation_optimized.go](1795_simulation_optimized.go) | Go 1.14 x64 | simulation | Expected O(K+I); worst O(KP+I) | AC | 0.031 s | 1132 KB | 11308817 |
| [1795_simulation_optimized.java](1795_simulation_optimized.java) | Java 1.8 | simulation | Expected O(K+I); worst O(KP+I) | AC | 0.093 s | 1076 KB | 11308818 |
| [1795_simulation_optimized.py](1795_simulation_optimized.py) | Python 3.12 x64 | simulation | Expected O(K+I); worst O(KP+I) | AC | 0.078 s | 612 KB | 11308814 |
| [1795_simulation_optimized.rs](1795_simulation_optimized.rs) | Rust 1.75 x64 | simulation | Expected O(K+I); worst O(KP+I) | AC | 0.031 s | 508 KB | 11308820 |
