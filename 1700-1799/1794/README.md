# 1794. Masterpieces of World Architecture

[Timus 1794](https://acm.timus.ru/problem.aspx?space=1&num=1794) · difficulty 197 · implementation

Original problem by Vladislav Isenbaev (prepared by Oleg Dolgorukov), from the Ural Regional Team Programming Contest 2010.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

n students sit in a circle, numbered 1 to n clockwise, and will speak
one after another clockwise. Student i would like to speak aᵢ-th.
Choose who speaks first so that as many students as possible speak
exactly at the turn they want. Any best choice is accepted.

Time limit: 1.0 second. Memory limit: 64 MB.

## Input

n (2 ≤ n ≤ 10⁵), then a₁, …, aₙ (1 ≤ aᵢ ≤ n).

## Output

The number of the student who starts.

## Checking

The actual constructive checker requires one digit-only nonnegative integer token in 1..n. It recomputes every start score and accepts the chosen start exactly when its score is maximum. Any tied optimum passes, including a larger label; leading zeroes and whitespace are allowed, signs/fractions/extra or missing tokens fail. The expected-output file is ignored. Inputs contain exactly n wishes; a unique smallest label is not required.

## Examples

### Example 1

Input:

```
5
3 4 3 4 2
```

Output:

```
4
```

### Example 2

Input:

```
6
6 1 2 6 1 2
```

Output:

```
5
```

## Solution

If student k starts, student i speaks at turn ((i−k) mod n)+1. Solving for the start that gives the desired turn aᵢ yields exactly one vote, k=((i−aᵢ) mod n)+1. Each satisfied wish corresponds to exactly one such vote and conversely, so counting votes and selecting a maximum is optimal. Reading n wishes is necessary: O(n) time and O(n) counters, without sorting starts or trying every rotation.

The bases use n+1 counters indexed 1..n. C++/Go/Java normalize a possibly negative remainder twice; Rust uses rem_euclid on signed differences; Python's modulo is already nonnegative. C++ vector<int> and Java int[] are signed counters, Go []int uses native integers, Python uses a list of integer objects, and Rust base infers signed counters from vec![0; …]. Python and Rust additionally retain whole physical input, O(L), with Python tokens and a preference-token slice; the other bases read wishes incrementally. Go Scanner uses ScanWords, so its token bound applies to each at-most-six-digit number, not the full long line.

All counters are at most n≤100000, so signed 32 or unsigned 32 is sufficient; 16-bit counters are not. Indices need only values up to 2 n−1 before wrapping, safely within ordinary integer types. Output is one label of at most six digits plus newline. In our unique-winner example start 4 gets three votes and start 1 gets two. In the second, starts 2 and 5 get three each; output 5 is valid although all stored implementations select the smallest tied label 2.

Independent tests explicitly walk the speaking order for every possible start on small classes. Larger fixtures use a doubled-circle predecessor lookup followed by sorting/grouping, cross-checked against the direct oracle on small inputs. The maximum fixture gives all 100000 votes to start 100000, checking counter width, negative index correction and the final label.

## Optimized solutions

Distinguish the three compact implementations. C++ keeps n SIGNED int counters, reads through a 4096-byte fread buffer, and computes zero-based start=i−(want−1). Since 1−n≤start≤n−1, adding n only when negative normalizes it without modulo. #11308385 is 0.015 s /520 KB versus base #11308931 at 0.078 s /568 KB (displayed changes −80.8% time, −8.5% memory).

Python also applies one conditional addition but stores counters in array('I'), packed unsigned C integers (four bytes on the judge platform), not a list or C++ vector<int>. Its generator reads 8192-byte blocks, carrying a number across block boundaries and yielding the final number at EOF; preferences are not retained. It then chooses the first maximum. #11309462 is 0.187 s /912 KB versus base #11308935 at 0.125 s /8004 KB: slower with much lower memory (+49.6% time, −88.6% memory). It remains an Accepted alternative with a rating star; the simple Python supplies fast coverage.

Rust uses n explicit `u32` counters and C getchar/putchar, but DOES use modulo: (index+n+1−want)% n, whose unsigned numerator lies in 1..2 n−1, so no underflow. It scans using strict improvement to retain the smallest tied start. No whole input String or preference list is retained. #11325113 is 0.062 s /452 KB versus base #11308936 at 0.031 s /2124 KB: slower with less memory. All variants take O(n) time and O(n) counters; fixed I/O storage differs. All teaching files and substantive comments remain.

## Language notes

Use shared [criteria](../../RATING_CRITERIA.md): top 10 OR top 15% for every family, time alone below 1024 KB; 1–10 exact-compiler peers use the prescribed sparse reference and larger relative/one-tick time allowance. Foreign times below 0.015 s are excluded. Empty samples alone prove neither a rank nor fast coverage, and there is no separate first-place/30% improvement rule.

Cached C++ has 96 peers: optimized time 1/97 passes, teaching base 42/97 fails, with memories ignored. Java has 40 peers and its single teaching source time 2/41 passes (792 KB); no duplicate optimized file is needed. Go has TWO exact peers, second #9273559 at 0.078 s /3224 KB: limits 0.093 s /3707.60 KB admit the single teaching source 0.031 s /2400 KB in BOTH metrics. This is sparse numeric evidence, not an empty 1/1 sample.

CPython has TEN exact peers, not all 18 current-family entries (10 CPython, 8 PyPy). Third reference #11168575 at 0.14 s /12656 KB gives time cap max(relative 0.1610, tick 0.156)=0.1610 s and memory cap 14554.40 KB. The base 0.125 s /8004 KB passes BOTH and supplies fast Python coverage. The packed alternative 0.187 s /912 KB fails its time cap and keeps its star even though memory is ignored below 1024 KB; it is not the covering source.

Rust has no current peer, but same-language fallback contains three entries: Rust 1.25, 1.45, 1.58. Base time 1/4 and memory 3/4 pass both rank metrics; compact time 4/4 passes time alone at 452 KB. Sparse exact-compiler comparison does not apply to that older-compiler fallback. These cached numeric observations replace the old empty-sample assertions, without changing any Accepted pair.

## Solutions

The simple table includes the preferred teaching sources and preserved Accepted alternatives. The language notes identify the preferred base for each family.

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1794_implementation.cpp](1794_implementation.cpp) | G++ 13.2 x64 | implementation | O(n) | AC | 0.078 s | 568 KB | 11308931 |
| [1794_implementation.go](1794_implementation.go) | Go 1.14 x64 | implementation | O(n) | AC | 0.031 s | 2400 KB | 11289873 |
| [1794_implementation.java](1794_implementation.java) | Java 1.8 | implementation | O(n) | AC | 0.093 s | 792 KB | 11308933 |
| [1794_implementation.py](1794_implementation.py) | Python 3.12 x64 | implementation | O(n) | AC | 0.125 s | 8004 KB | 11308935 |
| [1794_implementation.rs](1794_implementation.rs) | Rust 1.75 x64 | implementation | O(n) | AC | 0.031 s | 2124 KB | 11308936 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1794_implementation_optimized.cpp](1794_implementation_optimized.cpp) | G++ 13.2 x64 | implementation | O(N) | AC | 0.015 s | 520 KB | 11308385 |
| [1794_implementation_optimized.py](1794_implementation_optimized.py) \* | Python 3.12 x64 | implementation | O(N) | AC | 0.187 s | 912 KB | 11309462 |
| [1794_implementation_optimized.rs](1794_implementation_optimized.rs) | Rust 1.75 x64 | implementation | O(N) | AC | 0.062 s | 452 KB | 11325113 |

\* Accepted; the rating target is not yet met. This version may be optimized further.
