# 1796. Possible ticket counts

[Timus 1796](https://acm.timus.ru/problem.aspx?space=1&num=1796) · difficulty 111 · math

Original problem by Eugene Kurpilyansky (prepared by Egor Shchelkonogov), from the Ural Regional Team Programming Contest 2010.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

A payment uses notes of 10, 50, 100, 500, 1000 and 5000 roubles. It pays for some tickets, but becomes insufficient if any single note is removed. Given the count of each denomination and the ticket price, list all possible positive ticket counts.

Time limit: 1.0 second. Memory limit: 64 MB.

## Input

The first line contains six nonnegative counts, in order for denominations10,50,100,500,1000,5000. Each count is at most1000. The second line is the ticket price, an integer in1..1000. There is at least one feasible positive ticket count, so the payment is nonempty.

## Output

On the first line print the number of possible ticket counts. On the second line print all of them in strictly increasing order, separated by spaces.

## Checking

The runner compares ordered output tokens. Stored cases exercise exact payment boundaries, absent denominations, large sums and the maximum output size. Generated cases use the readable C++ solution as their reference. The manifest does not run exhaustive denomination-removal checks or an independent binary-search oracle.

## Examples

### Example 1

Input:

```
0 0 2 0 0 0
30
```

Output:

```
3
4 5 6
```

### Example 2

Input:

```
3 1 0 0 0 0
11
```

Output:

```
1
7
```

## Solution

Let T be the total money and s the smallest denomination actually present. Affordability requires k·price≤T. Removing any banknote must make it insufficient; removing the smallest leaves the largest remaining total. Therefore the necessary and sufficient condition is T−s<k·price≤T, giving every integer from floor((T−s)/price)+1 through floor(T/price), in order. Strictness matters when T−s is divisible by price. Denominations with zero count cannot be chosen as s.

The first own example has T=200,s=100,price30: prices120,150,180 work, so k=4,5,6. In the second T=80,s=10,price11; only k=7 works. The guarantee excludes an empty payment and any empty answer interval.

T≤1000·(10+50+100+500+1000+5000)=6660000. Each ticket count is at most6660000, so signed32 arithmetic suffices even though several sources deliberately use64-bit. If A is the number of answers, A≤ceil(s/price)≤5000. The output has at most seven digits per answer; the new fixture with1000 largest notes and price1 prints4995001..5000000, all5000 seven-digit answers,40005 bytes including the header and newline.

The seven retained programs output A answers. C++ basic, Go, both Java sources and Rust basic collect formatted output, O(A+D) for D output bytes. Python print(*range) materializes O(A) arguments despite the range itself being constant-size. Python temporarily uses O(I) input text and tokens while parsing, then releases them after conversion; Rust retains its input String. The C++ streaming alternative has bounded output buffers. Byte-aware work is O(I+D); table O(A) uses bounded integer widths.

## Optimized solutions

The C++ alternative uses scanf/printf and emits answers immediately instead of building the base string, so output storage is bounded. Java parses decimal tokens directly instead of Scanner but still accumulates a StringBuilder. The readable Rust implementation retains its input String and collected answer strings.

## Language notes

Use shared [criteria](../../RATING_CRITERIA.md): top10 OR top15% for all families; memory below1024KB means compare time alone. With1–10 exact-compiler peers use the prescribed reference and max(relative,one-tick) time allowance; exclude foreign times below0.015s. Cached observations below do not claim a fresh network snapshot.

Current table roles follow the [implementation policy](../../IMPLEMENTATION_POLICY.md). The basic table preserves readable solutions and useful different algorithms; a qualifying basic already closes its language. Separate optimized rows are selected by recorded time first and lower memory at equal time. Historical tuning names do not override the table roles.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1796_math.cpp](1796_math.cpp) | G++ 13.2 x64 | math | O(answers) | AC | 0.015 s | 452 KB | 11304050 |
| [1796_math.go](1796_math.go) | Go 1.14 x64 | math | O(answers) | AC | 0.031 s | 1288 KB | 11289894 |
| [1796_math.java](1796_math.java) | Java 1.8 | math | O(answers) | AC | 0.109 s | 1980 KB | 11304051 |
| [1796_math.py](1796_math.py) | Python 3.12 x64 | math | O(answers) | AC | 0.078 s | 720 KB | 11304052 |
| [1796_math.rs](1796_math.rs) | Rust 1.75 x64 | math | O(answers) | AC | 0.015 s | 476 KB | 11304053 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1796_math_optimized.cpp](1796_math_optimized.cpp) | G++ 13.2 x64 | math | O(answers) | AC | 0.015 s | 128 KB | 11304279 |
| [1796_math_optimized.java](1796_math_optimized.java) | Java 1.8 | math | O(answers) | AC | 0.093 s | 756 KB | 11338283 |
