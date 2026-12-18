# 2066. The smallest value of three numbers

[Timus 2066](https://acm.timus.ru/problem.aspx?space=1&num=2066) · difficulty 28 · bruteforce

Original problem by Kirill Borozdin, from the Ural Regional Team Programming Contest 2015.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

Three non-negative integers may be written in any order with one of the
signs +, − or × between each two neighbours; multiplication goes first,
and there are no brackets or unary minus. Find the smallest value such
an expression can have. The limits are 1 second and 64 MB.

## Input

The numbers a ≤ b ≤ c, 0 ≤ a, each on its own line, c ≤ 100.

## Output

The smallest value.

## Checking

Outputs are compared token by token.

## Examples

### Example 1

Input:

```
2
4
7
```

Output:

```
-26
```

## Solution

There are at most 6 orders and 9 pairs of signs, so the programs try up to
54 expressions. Evaluate x op₁ y op₂ z with the usual precedence: if
only the second sign is ×, compute y × z first; otherwise go from left
to right.

The search always ends with the same shape: the smallest number minus
the larger of b + c and b × c, that is a − max(b + c, b × c). Subtracting
as much as possible from the smallest number is clearly best, and b + c
beats b × c only when one of them is 0 or 1. Checking all 176 851
inputs confirms the formula, but the plain search needs no argument.

In the own example,2-4*7=-26, whereas 2-4-7=-9; the product candidate is smaller.

**Python formula alternative.** Replace enumeration of permutations and operator pairs by two expressions. For sorted nonnegative a<=b<=c, the minimum among additive expressions is a-b-c. If a product is subtracted, put the two larger operands in it to get a-b*c; positive products and other mixed placements cannot improve both candidates. Return their minimum. Time and storage O(1). The standalone judge program explicitly flushes stdout before os._exit(0), skipping normal interpreter finalization. The exit change alone does not improve asymptotic complexity, and its runtime benefit is not a portable guarantee. The simple version remains unchanged. This is a basic mathematical alternative. Its recorded PyPy run uses less memory but more time than the CPython enumeration; different interpreters prevent attributing that tradeoff solely to the algorithm.

## Optimized solutions

The optimized Java solution parses the numbers byte by byte from `System.in` instead of using `Scanner`. Its operator loops also reuse a static character array instead of repeatedly converting a String with toCharArray.

Earlier performance discussions describe historical runs and snapshots, not a separate current admission rule.

**Rust.** Unlike simple Rust, this file does not enumerate six orders and nine operator pairs: it returns min(a-b-c,a-b*c) using the guaranteed sorted nonnegative input. With no product, subtracting both larger values is minimal. A subtracted product is minimized by a-b*c, because replacing the first operand a by b increases the result by (b-a)(1+c), and similarly for c. A nonnegative product minus one operand is at least -c, while a-b-c<=-c; expressions with only nonnegative terms cannot improve either candidate. Thus the two expressions cover every operator placement. Input switches from the basic read_to_string to read_to_end and still retains all I bytes; borrowed token slices are converted directly from decimal digits, replacing the simple String/token parsing and numeric Vec. Output formats its one signed answer into a 64-byte stack buffer and uses locked write_all rather than generic println. With #![no_main], the C entry invokes the solver, explicitly flushes Rust stdout and returns 0. Arithmetic is O(1); reading and retaining arbitrary input text take O(I), although canonical three-number input is bounded. A one-tick change does not isolate the effects of the formula, I/O or entry point and is not a causal speedup proof.

Recorded comparisons: Java: lower time and memory; Rust: lower time and memory. These are paired judge observations, not a portable speed guarantee.

## Language notes

The Python and Rust formula versions are distinct from the readable enumeration: they use the sorted nonnegative input to reduce the answer to two expressions. Java changes its numeric parser while retaining enumeration. Input storage is separate from the constant-size arithmetic state.

Current table roles follow the [implementation policy](../../IMPLEMENTATION_POLICY.md). The basic table preserves readable solutions and useful different algorithms; a qualifying basic already closes its language. Separate optimized rows are selected by recorded time first and lower memory at equal time. Historical tuning names do not override the table roles.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [2066_bruteforce.cpp](2066_bruteforce.cpp) | G++ 13.2 x64 | bruteforce | O(1) | AC | 0.015 s | 176 KB | 11303806 |
| [2066_bruteforce.go](2066_bruteforce.go) | Go 1.14 x64 | bruteforce | O(1) | AC | 0.031 s | 1080 KB | 11294375 |
| [2066_bruteforce.java](2066_bruteforce.java) | Java 1.8 | bruteforce | O(1) | AC | 0.140 s | 1584 KB | 11303807 |
| [2066_bruteforce.py](2066_bruteforce.py) | Python 3.12 x64 | bruteforce | O(1) | AC | 0.078 s | 532 KB | 11294380 |
| [2066_bruteforce.rs](2066_bruteforce.rs) | Rust 1.75 x64 | bruteforce | O(1) | AC | 0.046 s | 224 KB | 11303808 |
| [2066_math.py](2066_math.py) | PyPy 3.10 x64 | math | O(1) | AC | 0.125 s | 212 KB | 11334957 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [2066_bruteforce_optimized.java](2066_bruteforce_optimized.java) | Java 1.8 | bruteforce | O(1) | AC | 0.093 s | 400 KB | 11303798 |
| [2066_math_optimized.rs](2066_math_optimized.rs) | Rust 1.75 x64 | math | O(1) | AC | 0.031 s | 156 KB | 11334939 |
