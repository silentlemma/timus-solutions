# 2209. The M-th fraction on level N of the Stern–Brocot tree

[Timus 2209](https://acm.timus.ru/problem.aspx?space=1&num=2209) · difficulty 651 · math

Original problem by Vadim Barinov, from the University-Academic Informatics Olympiad 2023.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

The Stern–Brocot tree has 1/1 at its root and bounds 0/1 and 1/0, and
each node is the mediant of its nearest left and right ancestors. Find
the M-th fraction from the left on depth N. The limits are 0.5 seconds
and 256 MB.

## Input

One line contains integers N and M,1≤N≤10⁹ and1≤M≤min(2^(N−1),10⁹). The root1/1 has depth1, not0; depth N means fractions FIRST inserted at iteration N, not all earlier levels together. Return numerator then denominator separated by one space.

## Output

The numerator and the denominator.

## Checking

The manifest uses exact: run_tests.py compares complete strings after rstrip() on both sides. Only trailing whitespace is ignored; leading whitespace, additional internal spaces, leading zeroes, plus signs, fractions written with a slash and extra tokens are not normalized. The reduced numerator/denominator pair is unique.

## Examples

### Example 1

Input:

```
4 3
```

Output:

```
3 5
```

### Example 2

Input:

```
4 7
```

Output:

```
5 2
```

### Example 3

Input:

```
6 12
```

Output:

```
7 11
```

## Solution

Depth N has 2^(N−1) nodes, and the path from the root to the M-th of
them is M − 1 written with N − 1 binary digits, 0 for a step left and 1
for a step right. Walking down keeps the two bounds a/b and c/d of the
current node, the node itself being (a + c)/(b + d): a left step makes
the node the new right bound, a right step makes it the new left bound.

Let x=M−1, k=bit_length(x), z=N−1−k≥0. At M=1, k=0 and the answer is1/N without any path loop. Crucially, the entire nonzero binary suffix has length at most30, not merely at most30 one-bits: this bounds the loop even with intervening zeroes. Fold the z leading left steps into initial bounds0/1 and1/z, interpreting1/0 as infinity when z=0. Process the k remaining bits from most significant to least; each step replaces exactly one bound by the mediant. Adjacent bounds retain determinant1, so the final mediant is reduced.

A safe bound must include z=0. Initially each stored numerator/denominator is at most B=max(z,1). Each of k additions at most doubles the largest stored value; summing the final two bounds gives at most2^(k+1)B≤2^31·10⁹=2147483648000000000<2^63. This deliberately loose bound covers EVERY intermediate and final value in all signed/unsigned64-bit implementations, including root N=M=1. For the reverse variant coefficients start1,1 and are at most2^k; both the product z·right and left+z·right are at most(z+1)2^k≤10⁹·2^30<2^63. Thus multiplication is safe before the final addition, not only the final answer.

With I input bytes, complete time O(I+1+log M), including M=1. Numeric state is O(1) machine words. Basic Python materializes the full input and Rust reads it into a String, so their actual input storage is O(I); optimized Python and Rust retain the one input line, also O(I). C++/Go/Java use bounded library readers; their total auxiliary storage is O(1) plus those fixed buffers. Under the stated two bounded integers and ordinary spacing, I itself is bounded. This is fixed64-bit arithmetic, not a claim of constant bit complexity under arbitrary larger constraints.

Own examples are paths010 at depth4 (3/5),110 at depth4 (5/2), and01011 at depth6 (7/11). They are newly derived by literal mediant insertion, not copied statement examples.

## Optimized solutions

All four optimized sources process x=M−1 from least significant bit, which is the REVERSE of the root-to-leaf path. Write the final mediant as α times the initial left bound plus β times the initial right bound, componentwise. Startα=β=1 at the final mediant. Undoing a left step changesα←α+β; undoing a right step changesβ←α+β. Thus code left=α,right=β. With initial bounds0/1 and1/z the answer is β/(α+zβ), not a walk in the wrong direction. C++/Go/Rust decrement leadingLeft from N−1 once per suffix bit; Python subtracts bit_length before its loop. Both obtain z≥0.

The arithmetic still needs O(1+log M) work and O(1) numeric state. C++ additionally replaces iostream with scanf/printf. Go replaces bufio/fmt scanning with a64-byte refill buffer and two uint64 values; output uses strconv.AppendUint into48 bytes, sufficient even for two20-digit uint64 values plus separator/newline. Python input().split() and Rust read_line consume exactly the single contract line, not arbitrary multi-line records. All five basic versions and comments remain.

Paired observations are unchanged: Python#11322446 0.093s/456KB versus#11317193 0.093s/428KB; C++#11321834 0.015s/424KB versus#11322447 0.015s/112KB; Go#11321835 0.031s/1112KB versus#11322448 0.031s/796KB; Rust#11321837 0.062s/224KB versus#11322449 0.046s/212KB. These are observed representation/I/O tradeoffs, not proof of portable speedups from one timer tick.

## Language notes

Java uses a custom nonnegative nextLong reader over BufferedInputStream (default8192 bytes), not Scanner; println concatenates the two long results with one space. Basic Go uses a default4096-byte bufio.Reader with fmt.Fscan. C++/Go/Java use signed64-bit values, Rust unsigned64-bit values; Python integers grow dynamically, but the proven bound fits signed64 bits. All parse only positive contract integers. Java already qualifies as the readable basic source and needs no duplicate optimized file.

Use shared [rating criteria](../../RATING_CRITERIA.md): ordinary top10 OR top15%, shared ties/rounded-up percent; EXACT-compiler1–10 rivals replace ranks by first/second/third reference,15% with at least one displayed time tick. Our memory<1024KB is waived; otherwise BOTH apply. Exclude our author and foreign times<0.015s before cohorts; floor only our faster times. No first-place or30%-gain shortcut.

All nine current Accepted sources qualify. C++ both memory<1024KB, so TIME1/23 suffices. Python has21 exactCPython3.12 and3 currentPyPy rivals: ordinary TIME10/25 for both CPython sources suffices, memory456/428KB waived. Go has ONE exact1.14 reference#11235405:limits0.046s/1255.80KB; base0.031s/1112KB passes BOTH, optimized0.031s/796KB uses TIMEonly. Java ONE exact1.8 reference#11175774:time limit0.14375s, ours0.109s/368KB passes TIMEonly. Rust ONE exact1.75 reference#11246646 at0.046s:effective one-tick limit0.062s, so basic0.062s/224KB and optimized0.046s/212KB both pass TIMEonly. No duplicate source is required when a basic version already covers its family; distinct accepted versions remain. This is a cached comparison, not a new live rank.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|---|
| [2209_math.cpp](2209_math.cpp) | G++ 13.2 x64 | math | O(I+1+log M) | AC | 0.015 s | 424 KB | 11321834 |
| [2209_math.go](2209_math.go) | Go 1.14 x64 | math | O(I+1+log M) | AC | 0.031 s | 1112 KB | 11321835 |
| [2209_math.java](2209_math.java) | Java 1.8 | math | O(I+1+log M) | AC | 0.109 s | 368 KB | 11322409 |
| [2209_math.py](2209_math.py) | Python 3.12 x64 | math | O(I+1+log M) | AC | 0.093 s | 456 KB | 11322446 |
| [2209_math.rs](2209_math.rs) | Rust 1.75 x64 | math | O(I+1+log M) | AC | 0.062 s | 224 KB | 11321837 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|---|
| [2209_math_optimized.py](2209_math_optimized.py) | Python 3.12 x64 | math | O(I+1+log M) | AC | 0.093 s | 428 KB | 11317193 |
| [2209_math_optimized.cpp](2209_math_optimized.cpp) | G++ 13.2 x64 | math | O(I+1+log M) | AC | 0.015 s | 112 KB | 11322447 |
| [2209_math_optimized.go](2209_math_optimized.go) | Go 1.14 x64 | math | O(I+1+log M) | AC | 0.031 s | 796 KB | 11322448 |
| [2209_math_optimized.rs](2209_math_optimized.rs) | Rust 1.75 x64 | math | O(I+1+log M) | AC | 0.046 s | 212 KB | 11322449 |
