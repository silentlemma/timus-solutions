# 1683. Halving a strip with integer folds

[Timus 1683](https://acm.timus.ru/problem.aspx?space=1&num=1683) · difficulty 137 · greedy

Original problem by Stanislav Vasilyev, from the Tenth Ural State University Open Personal Contest, February 28, 2009.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

A paper strip 1 cm wide and n cm long is folded into a 1 × 1 cm square
of n layers. Each fold measures a whole number of centimetres from the
left end and folds that part over to the right, so the left end moves
by that amount. Find the fewest folds and the lengths measured.

Time limit: 0.5 seconds. Memory limit: 64 MB.

## Input

n (1 ≤ n ≤ 10⁹).

## Output

The first line contains the minimum number of folds. The second line contains the measured lengths in order, separated by spaces. Any shortest
sequence is accepted.

## Checking

The repository uses `judging: checker`. It requires the fold count on the first line and the lengths on the second, parsing their integer tokens: the first token is the fold count, which must equal the first integer of the reference output; exactly that many length tokens must follow. The rest of the reference sequence is unused. For each length x it verifies 1≤x<current and sets current:=max(x,current−x); the result must be one. Thus any legal shortest sequence is accepted, with that two-line layout; plus signs and leading zeros are accepted by integer conversion. Missing/extra lengths, a fold outside the current strip, zero/negative lengths or a final length above one fail. For n=1, a lone 0 token is sufficient; an empty physical second line is optional. The shown n=11 sequence is a deliberate alternative to the program’s half-folds.

## Examples

### Example 1

Input:

```
11
```

Output:

```
4
4 3 2 1
```

## Solution

Folding at an integer distance x with 1 ≤ x < L reflects the left part onto the right. The occupied span becomes max(x, L − x), which is at least ⌈L / 2⌉; overhanging the stationary remainder is allowed. Choosing x = ⌊L / 2⌋ attains this lower bound without overhang. Therefore the minimum number of folds is the least m with 2ᵐ ≥ n, or ceil(log₂ n), and the unchanged half-fold construction takes O(log n) steps.

Auxiliary space: let m=ceil(log₂ n), at most 30, and B be the formatted answer size. The teaching C++ stores m long long lengths in a vector; Python keeps m integers and creates decimal strings for joining; Go and Rust keep m decimal strings, and Java StringJoiner retains its formatted components. These versions use O(m) entries and O(B) output characters, plus input/runtime buffers. Under n≤10⁹ every fold value has at most nine decimal digits, so B=O(m) and the usual auxiliary bound is O(log n). The n=1 case stores no lengths.

The C++ alternative reserves 30 long long elements, 240 payload bytes, besides stdio buffers. Java uses 64 input bytes and a 384-byte answer buffer; at most 30 nine-digit lengths, separators and count need 303 bytes, and int is safe for n<=10^9. Python retains all m formatted fold strings, O(m+B) for output bytes B. The Go parser retains full input I and fold strings, O(I+m+B). Rust uses its readable collected-answer implementation.

Pitfalls:

- n = 1 needs no folds: print 0 and an empty list;
- the example's 4 3 2 1 is one of many answers, so a checker compares
  the count and replays the folds.

The checker replays every fold and compares the count with the
greedy one.

## Optimized solutions

All variants use the same optimal half-fold construction. The separate C++ implementation stores at most thirty lengths in a fixed stack array of 30 long long values (240 payload bytes), replacing the growing vector. It avoids a dynamic fold container; stdio and the runtime can still allocate buffers. Its lower raw displayed time falls below the comparison floor: after flooring both times, the retained benefit is lower recorded memory.

Java computes the count as 32−numberOfLeadingZeros(n−1), including zero for n=1, and encodes the complete answer directly in a 384-byte array. At most thirty nine-digit lengths, separators and the count need 303 bytes. It writes and flushes once before System.exit(0), instead of retaining formatted component strings. Its current pair records lower time and memory than basic Java.

Python computes the count with (n−1).bit_length(), retains the formatted lengths and joins them, then flushes stdout before os._exit(0). Its output storage remains O(log n); skipping normal finalization does not improve asymptotic complexity or guarantee a portable timing benefit. The selected CPython pair is faster than basic Python but uses more recorded process memory. Earlier PyPy runs of this same optimized source are historical and do not supply the current table metrics.

The optimized Go parser specializes numeric conversion and output while retaining the input bytes and fold strings. Its selected time equals basic Go, with lower recorded memory. These are whole-program paired observations, not isolated measurements of a single implementation technique.

## Language notes

Rust already qualifies with its readable basic source; no duplicate is needed. The C++, Java, Python and Go optimized rows each have their own exact-source Accepted. All four optimized measurements use less than 1024 KB, so their numerical admission compares only time. Optimized-role selection remains separate: recorded time comes first, and equal comparison time requires lower memory. The Python memory increase is an explicit tradeoff. The C++ raw time is preserved in the table and floored only for policy comparisons. Meaningful basic versions remain available.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1683_greedy.cpp](1683_greedy.cpp) | G++ 13.2 x64 | greedy | O(log n) | AC | 0.015 s | 176 KB | 11340826 |
| [1683_greedy.go](1683_greedy.go) | Go 1.14 x64 | greedy | O(log n) | AC | 0.031 s | 1100 KB | 11340827 |
| [1683_greedy.java](1683_greedy.java) | Java 1.8 | greedy | O(log n) | AC | 0.125 s | 1616 KB | 11340828 |
| [1683_greedy.py](1683_greedy.py) | Python 3.12 x64 | greedy | O(log n) | AC | 0.093 s | 332 KB | 11340830 |
| [1683_greedy.rs](1683_greedy.rs) | Rust 1.75 x64 | greedy | O(log n) | AC | 0.015 s | 232 KB | 11340833 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1683_greedy_optimized.cpp](1683_greedy_optimized.cpp) | G++ 13.2 x64 | greedy | O(log n) | AC | 0.001 s | 112 KB | 11340835 |
| [1683_greedy_optimized.java](1683_greedy_optimized.java) | Java 1.8 | greedy | O(log N) time; bounded 384-byte answer | AC | 0.078 s | 448 KB | 11340282 |
| [1683_greedy_optimized.py](1683_greedy_optimized.py) | Python 3.12 x64 | greedy | O(log n) | AC | 0.062 s | 620 KB | 11327033 |
| [1683_greedy_parsing_optimized.go](1683_greedy_parsing_optimized.go) | Go 1.14 x64 | greedy, parsing | O(log n) | AC | 0.031 s | 916 KB | 11340836 |
