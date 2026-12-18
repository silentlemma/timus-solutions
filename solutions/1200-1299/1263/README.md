# 1263. Candidate Vote Shares

[Timus 1263](https://acm.timus.ru/problem.aspx?space=1&num=1263) · difficulty 42 · implementation

Original problem by Den Raskovalov, from the Open Team Programming Contest for Schoolchildren of the Sverdlovsk Region, October 11, 2003.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

N candidates (1 ≤ N ≤ 10 000) and M voters (1 ≤ M ≤ 10 000); each
voter names one candidate. For every candidate, print the share of the
votes as a percentage with two digits after the point and a `%` sign.

Time limit: 1 second. Memory limit: 64 MB.

## Input

The first line contains N and M. Each of the next M lines contains one candidate number from 1 to N.

## Output

Print exactly N lines in candidate-number order: line i is 100·votes[i]/M for candidate i, i=1..N, rounded to two fractional digits and followed immediately by `%`. Candidates with no votes still have `0.00%`. Round each share independently; printed values need not sum to exactly 100%.

## Checking

`tests/tests.json` uses `exact`: the runner normalizes CRLF and CR to LF when reading both outputs, strips trailing whitespace from each whole text and compares the remainder verbatim. Internal line breaks, candidate order, two fractional digits and `%` matter; it is not a float-tolerance checker. Programs round the exact binary64 value of 100·count/M to two decimals with ties to even, including the documented halfway tests.

The `binary64_above_half` fixture gives one vote out of 4000. Its exact
percentage is 0.025%, but binary64 represents that value slightly above the
halfway point and the reference prints 0.03%. This is formatting the stored
floating value, not ties-to-even applied directly to an exact rational.

## Examples

### Example 1

Input:

```
4 7
1
3
3
4
3
1
3
```

Output:

```
28.57%
0.00%
57.14%
14.29%
```

## Solution

Count the votes of each candidate and print 100 · votes / M with two
decimals. `O(N + M)`.

Pitfalls:

- candidates without votes still get a line, `0.00%` (test 03);
- a share can end exactly in a half of the last printed digit, such as
  1/32 = 3.125% (tests 04, 05). These solutions round such ties to even,
  as `printf` in C does: 3.12%;
- Use buffered output at N=10000. Simple C++ uses stdio and Go a buffered writer; Java/Python/Rust collect the output. The fast Python and Rust versions stream through buffering, so building the whole output string is not required.

Let I be input bytes, L output characters and D distinct vote counts among candidates. Simple C++/Go store N+1 counters and bounded I/O buffers B: O(N+B). Simple Java stores counters and its StringBuilder, O(N+L+B); Python stores split whole input, counters and joined output, O(I+M+N+L); Rust stores input, counters and output String, O(I+N+L). Fast Python keeps counters plus D cached formatted lines and only the current input line of J bytes: O(N+D+J+B), no full input/output string. Fast Rust has N+1 u16 counters plus bounded locked input and 1024-byte output buffer, O(N+B). Fast C++ reserves full arrays for W=10000 regardless of N:10001 u16 counters,10001×9 formatted bytes and 10001 lengths, plus two 16384-byte I/O buffers, O(W+B). Static initialization also adds O(W) there; the common O(N+M) table summarizes counting/output work. All outputs have bounded length per candidate, L=O(N); parsing adds linear consumed-byte work.

## Optimized solutions

The optimized Python solution reads the votes line by line through a generator instead of splitting the whole input at once, and formats the percentage of each distinct vote count only once: candidates with the same count share the formatted line. The lines go out one by one through buffered `sys.stdout.write` instead of being joined into one output string.

The C++ version uses 16 KB input/output buffers and fixed 16-bit vote counters. It formats each distinct count only once with `snprintf`, preserving the original floating-point rounding. This version uses more memory than the earlier optimized run; its exact current measurements remain in the solution table.

The optimized Rust solution parses numbers manually from the bytes of locked standard input instead of reading the complete input into a string, counts votes in 16-bit counters and writes through a 1 KB buffered writer.

## Language notes

- C++, Go, Python and Rust format the double directly; all four round
  the exact value of the double half to even.
- Java's `String.format` rounds half up, so Java takes `BigDecimal` of
  the same double and rounds it with `HALF_EVEN`.

Current paired comparisons with the shared time floor: C++: lower recorded time and memory; Python: equal comparison time with lower recorded memory; Rust: equal comparison time with lower recorded memory. These are whole-process observations, separate from the asymptotic storage bounds above; they do not establish causal or repeatable general speedups.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|------------|
| [1263_implementation.cpp](1263_implementation.cpp) | G++ 13.2 x64 | implementation | O(N + M) | AC | 0.031 s | 252 KB | 11284152 |
| [1263_implementation.go](1263_implementation.go) | Go 1.14 x64 | implementation | O(N + M) | AC | 0.031 s | 1456 KB | 11284153 |
| [1263_implementation.java](1263_implementation.java) | Java 1.8 | implementation | O(N + M) | AC | 0.156 s | 5696 KB | 11284158 |
| [1263_implementation.py](1263_implementation.py) | Python 3.12 x64 | implementation | O(N + M) | AC | 0.078 s | 1948 KB | 11284154 |
| [1263_implementation.rs](1263_implementation.rs) | Rust 1.75 x64 | implementation | O(N + M) | AC | 0.015 s | 468 KB | 11284161 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|------------|
| [1263_implementation_optimized.cpp](1263_implementation_optimized.cpp) | G++ 13.2 x64 | implementation | O(N + M) | AC | 0.015 s | 160 KB | 11326634 |
| [1263_implementation_optimized.py](1263_implementation_optimized.py) | Python 3.12 x64 | implementation | O(N + M) | AC | 0.078 s | 856 KB | 11303586 |
| [1263_implementation_optimized.rs](1263_implementation_optimized.rs) | Rust 1.75 x64 | implementation | O(N + M) | AC | 0.015 s | 252 KB | 11303731 |
