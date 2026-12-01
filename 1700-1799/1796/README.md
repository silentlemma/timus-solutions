# 1796. Amusement Park

[Timus 1796](https://acm.timus.ru/problem.aspx?space=1&num=1796) · difficulty 111 · math

Original problem by Eugene Kurpilyansky (prepared by Egor Shchelkonogov), from the Ural Regional Team Programming Contest 2010.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

A teacher pays for some tickets with notes of 10, 50, 100, 500, 1000
and 5000 roubles. The money is enough for the tickets, but would no
longer be enough if any single note were taken away. Given the number
of notes of each kind and the ticket price, list every possible number
of tickets.

Time limit: 1.0 second. Memory limit: 64 MB.

## Input

The first line contains six nonnegative counts, in order for denominations10,50,100,500,1000,5000. Each count is at most1000. The second line is the ticket price, an integer in1..1000. There is at least one feasible positive ticket count, so the payment is nonempty.

## Output

On the first line print the number of possible ticket counts. On the second line print all of them in strictly increasing order, separated by spaces.

## Checking

The manifest uses token-by-token comparison: every count and ticket number must match, including order and number of tokens. Whitespace and line wrapping may differ; signs, leading zeroes or decimal notation are not numerically normalized by this comparator.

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

With bounded numeric widths, the table's O(A) time is constant work to read seven numbers plus writing A answers. More explicitly, physical parsing/output takes O(I+D), with I input bytes and D output characters. Space depends on the source: C++ base builds a string, Go builds strings and joins them, both Java sources use a StringBuilder, and Rust base builds a vector of strings plus the joined result, all O(A+D) output storage. Python keeps a constant-size range but print(*answers) materializes O(A) positional arguments. Python and both Rust sources also retain whole physical input, O(I). Streamed C++ uses bounded auxiliary buffers; compact Rust avoids answer collections through BufWriter but still needs O(I) for its input String. Excluding physical input, its extra output buffering is bounded. All eight programs remain unchanged.

Independent tests evaluate affordability after removing each present denomination, not just the minimum-note formula. Small cases enumerate every affordable ticket count; large cases use monotone binary search on those full conditions. They check exact boundaries, maximal sums, long whitespace and maximal output.

## Optimized solutions

C++ compact uses scanf/printf and emits answers immediately instead of constructing the base string; its output storage is bounded. Java compact reads decimal tokens directly from System.in instead of Scanner, and still accumulates a StringBuilder. Rust compact consumes seven values from an iterator and streams BufWriter output instead of collecting a vector of answer strings; its original read_to_string remains, so whole-input storage is not constant.

The preserved Accepted observations are: C++ base #11304050,0.015s/452KB, compact #11304279,0.015s/128KB (equal displayed time,71.68% less memory). Java base #11304051,0.109s/1980KB, compact #11304331,0.078s/732KB (28.44% less time,63.03% less memory). Rust base #11304053,0.015s/476KB, compact #11304332,0.031s/248KB (106.67% MORE displayed time,47.90% less memory). Rust compact is a lighter alternative, not a measured speedup. These comparisons are historical measurements, not a separate30% admission rule or proof that one timer tick is reproducible. Simple versions and substantive comments are preserved, and all measurements retain their own exact-source bindings.

## Language notes

Use shared [criteria](../../RATING_CRITERIA.md): top10 OR top15% for all families; memory below1024KB means compare time alone. With1–10 exact-compiler peers use the prescribed reference and max(relative,one-tick) time allowance; exclude foreign times below0.015s. Cached observations below do not claim a fresh network snapshot.

C++ has100 current peers: both time1/101 pass, memory ranks59/101 and2/101 are ignored below1024KB. Go has THREE exact peers; third #10246105,0.046s/1448KB gives caps0.062s/1665.20KB, admitting the single base0.031s/1288KB in BOTH metrics. No duplicate Go file is needed.

Java has72 peers: base time8/73 passes but memory31/73 fails; unchanged compact time1/73 passes alone at732KB and provides fast coverage. Python has32 current-family peers (16CPython,16PyPy), so ordinary rank applies rather than sparse exact comparison; its single CPython base time3/33 passes alone at720KB. No duplicate Python file is needed.

Rust has no current peer, but fallback includes TWO Rust1.25 results. Base time1/3 and compact3/3 both pass ordinary top10 with memory ignored below1024KB. The exact-compiler sparse rule does not apply to that older fallback. No star changes, invented empty ranks or qualitative reviews are needed; all sources retain Accepted evidence.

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
| [1796_math_optimized.java](1796_math_optimized.java) | Java 1.8 | math | O(answers) | AC | 0.078 s | 732 KB | 11304331 |
| [1796_math_optimized.rs](1796_math_optimized.rs) | Rust 1.75 x64 | math | O(answers) | AC | 0.031 s | 248 KB | 11304332 |
