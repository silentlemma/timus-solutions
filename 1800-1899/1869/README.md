# 1869. New Year Cruise

[Timus 1869](https://acm.timus.ru/problem.aspx?space=1&num=1869) · difficulty 239 · prefix_sums, simulation

Original problem by Denis Dublennykh, from the Open Ural FU Championship, 2011.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

**Current source verification.** The current solution tables below now use source-verified Accepted receipts for the revised files. Earlier review notes mentioning pending submissions or historical table pairs describe the checkpoint before resubmission; those pending-Accepted statements are superseded by this verification. Time and memory in each current row come from its single listed submission. Separate simple versions are retained for clarity and are not optimization targets.

## Task

A train goes from Vladivostok (station 1) to Moscow (station n),
stopping at stations 1, …, n, and then back the same way. aᵢⱼ people
bought tickets from station i to station j: they ride the outbound
train when i < j and the return train when i > j. Every car has 36
seats. How many cars does the train need so that everybody gets a
seat?

Time limit: 1.0 second. Memory limit: 64 MB.

## Input

An integer n (2≤n≤100), then n rows of n integers a_ij (0≤a_ij≤1000, a_ii=0). Row i is the demand from station i to every destination; outward and return tickets are distinct.

## Output

The least number of cars.

## Checking

Repository tests compare exactly one integer token: ceil(peak/36). Surrounding whitespace may vary; decimal notation, a different integer, extra tokens or empty output fail. Local proofs and Accepted bindings are recorded separately; changing even comments still needs fresh exact-source Accepted.

## Examples

### Example 1

Input:

```
4
0 36 0 37
18 0 35 0
0 1 0 36
0 72 1 0
```

Output:

```
3
```

## Solution

Consider the cut between consecutive stations k and k+1. An outward ticket i → j crosses it exactly when i≤k<j; a return ticket crosses it when j≤k<i. For EACH direction, add demand at the LOWER endpoint and subtract at the HIGHER endpoint, then scan station indices upward. The prefix sum is that direction's load on the cut. For return journeys this ordering is opposite to physical boarding/alighting: passengers board at the larger station, but their interval still starts at its lower index for an ascending scan. Keep the two directions separate and take the larger maximum, not their sum. A maximum load P requires (P+35)//36 cars, including zero when P=0.

The five readable simulations add every matrix entry directly to each covered leg: O(n³+I) worst-case time for I input bytes. Their storage differs. C++ uses two fixed 100-entry int arrays, 800 explicit bytes on its recorded compiler, plus constant state: O(1) under that capacity. Go/Java allocate two O(n) leg arrays and stream entries. Python reads one row at a time and retains O(n+B) space for loads and the maximum line length B. Rust retains the complete input String as well as loads: O(n+I) peak space, not just O(n) working load arrays.

The ordinary difference-array sources perform O(n²+I) time and O(n) load storage. C++/Go/Java stream input, so their total auxiliary storage is O(n). Python retains the complete tokenized integer list of n² entries and a row slice: O(n²+I). Rust retains input text and loads: O(n+I). Bounded matrix values justify a fixed-word model; canonical row length is at most 5n+1 bytes, but full-input and per-row storage remain distinct.

In the own example outward leg loads are 73, 72, 73 and return loads 18, 73, 73. Peak 73 needs 3 cars, not the sum of both trips' peaks. With n≤100, a cut contains at most k(n-k) entries in either direction, so P≤1000floor(n²/4)≤2500000; each difference magnitude is at most 100000. Signed 32-bit totals already suffice; 64-bit implementations are safe, and adding 35 cannot overflow. All teaching versions and comments with useful content remain.

## Optimized solutions

Compact Go/Rust stream the matrix into two signed 64-bit difference arrays without retaining matrix or input text. Go uses fixed 4096-byte input/output buffers and complete writes; Rust uses C getchar/putchar, normal return and its retained safety comments. Both take O(n²+I) time/O(n) space. They preserve the same lower-endpoint convention as the ordinary difference implementations. Five ordinary prefix sources changed ONLY the explanatory two-line comment in this review: executable tokens are unchanged, but their existing table pairs are historical and new exact-source Accepted is pending. The unchanged compact candidates and simulation sources keep their own evidence.

Packed Python reads each row with a Struct for n little-endian unsigned 32-bit fields and treats them as a base b=2^32 integer. For station i using zero-based indices, R contains the row entries strictly right of i and L the entries strictly left. Multiplying floor(bR/(b-1)) by b^i contributes right suffix sums to outward legs. Indeed b^(t+1)/(b-1)=1+b+...+b^t+1/(b-1); the discarded fraction is the row-digit sum divided by b-1. It is below 1 because that sum≤1000n≤100000<b-1. No unwanted extra unit enters the lowest field.

The return expression ((b^i-1)L)//(b-1), truncated to its low i fields, equals L(1+b+...+b^(i-1)) there: field k<i is the row's sum over destinations≤k. These are return loads for the same ascending cuts. Each row coefficient≤100000 and each accumulated load≤1000n²≤10000000<b, so fields never carry into neighbours. The final unused field is zero. The source implements the repunit operation with shifts/subtraction and division by the fixed 32-bit b-1, not a general large-by-large multiplication. Integers and intermediates occupy O(n) fixed-size limbs, up to about 2n fields; shifts, addition, packing and fixed-size-divisor division cost O(n) per row. Thus time O(n²+I) in that word-work model, space O(n+B); big integers are not assumed unit-cost. The integer value as a whole need not fit 64 bits.

Historical pairs: Go prefix 0.031 s/1244 KB → compact 0.015 s/816 KB; Rust simulation 0.046 s/320 KB → compact 0.015 s/64 KB; Python simulation 0.093 s/396 KB → packed 0.062 s/468 KB. Python is larger in that pair. The retained ordinary Rust prefix already has the same O(n²) algorithm and 0.015 s/336 KB; compact Rust mainly reduces storage/runtime overhead, not a new asymptotic improvement over that prefix file. All measurements stay tied to their original Accepted bytes.

## Language notes

Use the common [rating criteria](../../RATING_CRITERIA.md): top ten OR top 15%, time alone below 1024 KB. At 1–10 eligible exact-compiler rivals use the prescribed first/second/third reference with 15% regression and at least one displayed time tick. Exclude foreign times below 0.015 s before selecting cohorts; historical compiler fallback is explicit. There is no separate first-place or 30% base-improvement admission rule.

Saved current C++ cohort has 45 rivals: simulation and ordinary prefix time 1/46 at 108/180 KB pass by time; the latter comment revision still needs new Accepted. Java has 42 rivals: simulation and ordinary prefix time 5/43 at 388/444 KB pass time. CPython has eight exact rivals; third 11122076 at 0.078 s/1144 KB gives 0.093 s cap and 1315.60 KB when memory counts. Simulation 0.093 s/396 KB and packed 0.062 s/468 KB pass time alone. Ordinary prefix 0.078 s/1324 KB fails its memory cap, so its preserved file is not the required fast representative.

Rust has no current foreign rival, but TWO historical ones, Rust 1.25 and 1.45 x64. Ordinary fallback time ranks are 3/3 for simulation and 1/3 for both prefix versions; all fit top ten and use less than 1024 KB. Compact Rust has a known numerical pass, not an absent-data or 30% exception. Its Accepted source bytes remain unchanged.

Go has no eligible foreign result in ANY compiler version. Numerical ranking stays unknown, not failed or first place. Its existing compact asterisk remains historical; a separate individual algorithm review against the unchanged Accepted C++ simulation provides qualitative coverage with current source/statement hashes. It is not an improvement-percentage waiver. Five ordinary-prefix alternatives now need fresh Accepted for comment changes; no old metrics are transferred. All simple versions remain, and unknown data never invents a numerical place.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1869_simulation.cpp](1869_simulation.cpp) | G++ 13.2 x64 | simulation | O(n³+I) time; O(1) space | AC | 0.015 s | 108 KB | 11308691 |
| [1869_simulation.go](1869_simulation.go) | Go 1.14 x64 | simulation | O(n³+I) time; O(n) space | AC | 0.015 s | 1228 KB | 11308696 |
| [1869_simulation.java](1869_simulation.java) | Java 1.8 | simulation | O(n³+I) time; O(n) space | AC | 0.093 s | 388 KB | 11308693 |
| [1869_simulation.py](1869_simulation.py) | Python 3.12 x64 | simulation | O(n³+I) time; O(n+B) space | AC | 0.093 s | 396 KB | 11308701 |
| [1869_simulation.rs](1869_simulation.rs) | Rust 1.75 x64 | simulation | O(n³+I) time; O(n+I) space | AC | 0.046 s | 320 KB | 11308699 |

### Other Accepted approaches

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1869_prefix_sums.cpp](1869_prefix_sums.cpp) | G++ 13.2 x64 | prefix_sums | O(n²+I) time; O(n) space | AC | 0.015 s | 184 KB | 11333862 |
| [1869_prefix_sums.go](1869_prefix_sums.go) | Go 1.14 x64 | prefix_sums | O(n²+I) time; O(n) space | AC | 0.015 s | 1232 KB | 11333037 |
| [1869_prefix_sums.java](1869_prefix_sums.java) | Java 1.8 | prefix_sums | O(n²+I) time; O(n) space | AC | 0.093 s | 456 KB | 11333865 |
| [1869_prefix_sums.py](1869_prefix_sums.py) | Python 3.12 x64 | prefix_sums | O(n²+I) time; O(n²+I) space | AC | 0.093 s | 1460 KB | 11333861 |
| [1869_prefix_sums.rs](1869_prefix_sums.rs) | Rust 1.75 x64 | prefix_sums | O(n²+I) time; O(n+I) space | AC | 0.046 s | 340 KB | 11333950 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1869_prefix_sums_optimized.py](1869_prefix_sums_optimized.py) | Python 3.12 x64 | prefix_sums | O(n²+I) time; O(n+B) space | AC | 0.062 s | 468 KB | 11310099 |
| [1869_prefix_sums_optimized.go](1869_prefix_sums_optimized.go) \* | Go 1.14 x64 | prefix_sums | O(n²+I) time; O(n) space | AC | 0.015 s | 816 KB | 11328315 |
| [1869_prefix_sums_optimized.rs](1869_prefix_sums_optimized.rs) | Rust 1.75 x64 | prefix_sums | O(n²+I) time; O(n) space | AC | 0.015 s | 64 KB | 11325130 |

\* Go has no eligible foreign results: numerical ranking is unknown. The historical marker remains; the unchanged Accepted compact source is covered by a separate source-bound qualitative review.
