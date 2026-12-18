# 1602. Elevator

[Timus 1602](https://acm.timus.ru/problem.aspx?space=1&num=1602) · difficulty 457 · implementation

Original problem by Vladimir Yakovlev, from the Ninth Ural State University Open Personal Contest, March 1, 2008.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

A person starts at floor n and chooses a floor f to walk down to, then calls a lift there and rides to floor 1; walking all the way to floor 1 is also allowed. Initially the lift is at floor k moving down to floor 1. After reaching it, the lift must remain there for 15 seconds and can start upward only after both that stop and the chosen-floor call. No other request intervenes. The lift takes v seconds per floor, walking takes u seconds per floor, and boarding takes 5 seconds. Minimize arrival time at floor 1; among ties choose the higher floor, meaning less walking.

The bounds are 1 < k < n < 100 and 0.1 < v < u < 100. Both times have at most two decimal places.

Time limit: 0.5 seconds. Memory limit: 64 MB.

## Input

One line contains integers n,k and decimal times u,v: 3 ≤ n ≤ 99, 2 ≤ k ≤ n−1. The time bounds and decimal precision are as above. Read u before v.

## Output

Print the chosen floor f, 1 ≤ f ≤ n. Equal arrival times must be resolved in favor of the largest f.

## Checking

Repository `exact` mode compares the complete output after stripping trailing whitespace only. Print one decimal integer floor. Leading whitespace or extra tokens remain significant; the tie rule makes the required floor unique.

## Examples

### Example 1

Input:

```
10 3 5 1
```

Output:

```
7
```

The lift is ready at time (3−1)·1+15=17. Floor 7 takes 15 seconds to reach on foot, then the lift trip, boarding and return finish at 17+6+5+6=34 seconds. Floor 6 takes 35 seconds and walking to floor 1 takes 45. The former published example is retained as test 19.

## Solution

Convert u and v to exact integer hundredths, padding a missing fractional digit with zero. For f=1, time is (n−1)u and no boarding delay applies. For f≥2, walking/calling happens at (n−f)u, while the lift is ready at R=(k−1)v+1500. Upward departure is max((n−f)u,R), so total time is `max((n−f)u,R)+2(f−1)v+500`. Enumerate all floors and retain the largest floor on equal time. Every permitted choice has been evaluated with its actual call/departure time, proving the optimum. Integer hundredths make exact ties reliable.

The five teaching files use O(n) arithmetic work and O(1) live numeric state; no array of floors is needed. Add O(I) to read I input bytes. Python retains its input line and four split tokens, and both Rust files retain the whole input and token references, O(I) storage. Incremental C++/Go/Java parsers retain current tokens and library buffers; optimized C++ uses 8192 input bytes, Go 128, and Java 1024 plus the current token. No version allocates storage proportional to the number of tested floors. Table bounds describe arithmetic work, with the separate text-input costs made explicit here.

Pitfalls: compare f=1 without lift/boarding costs; a call does not make the lift skip its initial descent/stop; choose the higher floor on ties (test 09, floors 3 and 4, and test 10, walking versus floor 2); decimal values are hundredths, not binary floating approximations.

## Optimized solutions

The C++ and Go math files evaluate four candidates. For f≥2 the time is piecewise linear around f=n−R/u: slope 2 v−u on the left and 2 v>0 on the right. An integer minimum is therefore at an endpoint or at one of the two adjacent integers around the kink. Let q=n−floor(R/u); clamp 2,n,q−1,q to [2,n] and compare them with walking to floor 1. The flat-slope case still uses the largest optimal floor. Arithmetic work and numeric state are O(1); buffered input scanning remains O(I).

Optimized Java keeps the O(n) floor scan, constants, integer hundredths and tie comparison. Its 1024-byte `FastInput` replaces `Scanner`; n,k are parsed as integers, while u,v remain decimal strings passed to the same hundredths routine. Accepted #11324820 measures 0.109 s / 500 KB, versus teaching #11288121 at 0.125 s / 1680 KB. This is an input-cost improvement, not an O(1) floor algorithm.

Optimized Rust likewise keeps the O(n) scan and whole-input storage, replacing general integer parsing for n,k and the decimal substrings with its direct digit accumulator. Only the bounded valid positive input domain is needed here; the helper also supports signed accumulation. Accepted #11328574 is 0.015 s / 252 KB, versus teaching #11288123 at 0.062 s / 236 KB. These are separate paired observations; lower time does not imply lower memory.

## Language notes

The current cached audit confirms exact Accepted sources for all nine files. Teaching C++, Go and Python meet the applicable shared [rating criteria](../../RATING_CRITERIA.md); teaching Java and Rust do not currently provide numerical fast coverage. Java is covered by its optimized parser version, Rust by its optimized parser version, C++/Go additionally by their four-candidate math files, and Python by its sole teaching file. The Java/Rust teaching sources remain for clarity and correctness, with no requirement that separate teaching versions reach fast rankings. Memory is ignored only for a candidate below 1024 KB; the teaching Go row at 1096 KB still uses both applicable metrics. No identical Python copy is needed. All source bytes, meaningful comments and each source/compiler/Accepted time-memory pair remain unchanged.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1602_implementation.cpp](1602_implementation.cpp) | G++ 13.2 x64 | implementation | O(n) | AC | 0.015 s | 416 KB | 11288118 |
| [1602_implementation.go](1602_implementation.go) | Go 1.14 x64 | implementation | O(n) | AC | 0.015 s | 1096 KB | 11288119 |
| [1602_implementation.java](1602_implementation.java) | Java 1.8 | implementation | O(n) | AC | 0.125 s | 1680 KB | 11288121 |
| [1602_implementation.py](1602_implementation.py) | Python 3.12 x64 | implementation | O(n) | AC | 0.078 s | 464 KB | 11288120 |
| [1602_implementation.rs](1602_implementation.rs) | Rust 1.75 x64 | implementation | O(n) | AC | 0.062 s | 236 KB | 11288123 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1602_math.cpp](1602_math.cpp) | G++ 13.2 x64 | math | O(1) | AC | 0.015 s | 76 KB | 11315439 |
| [1602_math.go](1602_math.go) | Go 1.14 x64 | math | O(1) | AC | 0.015 s | 268 KB | 11315443 |
| [1602_implementation_optimized.java](1602_implementation_optimized.java) | Java 1.8 | implementation | O(n) | AC | 0.109 s | 500 KB | 11324820 |
| [1602_implementation_optimized.rs](1602_implementation_optimized.rs) | Rust 1.75 x64 | implementation | O(n) | AC | 0.015 s | 252 KB | 11328574 |
