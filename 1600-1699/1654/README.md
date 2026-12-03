# 1654. Removing Adjacent Equal Pairs

[Timus 1654](https://acm.timus.ru/problem.aspx?space=1&num=1654) · difficulty 60 · implementation

Original problem by Vladimir Yakovlev (idea by Alexander Klepinin), from the NEERC 2008 Eastern Subregional Quarterfinal.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

A text without two equal neighbouring letters was encrypted by inserting,
many times, a pair of equal letters anywhere. Remove all inserted pairs
and print the original text.

Time limit: 1 second. Memory limit: 64 MB.

## Input

One line of up to 200000 lowercase Latin letters.

## Output

The restored text (possibly empty).

## Examples

### Example 1

Input:

```
abccbadde
```

Output:

```
e
```

## Solution

Removing a pair of equal neighbours is like cancelling x · x = 1 in a
group where every letter is its own inverse, and such reductions always
end in the same text whatever order they take. The original text has no
equal neighbours, so it is exactly that reduced form.

A stack computes it in one pass: a letter equal to the top of the stack
cancels it, any other letter is pushed. `O(n)`.

Pitfalls:

- removing pairs can bring new equal letters together (`abba` vanishes
  completely, test 04), so a single left-to-right pass without a stack is
  not enough;
- three equal letters leave one (test 06);
- the answer may be an empty line (tests 02, 04).

The implementations are checked independently by exploring all adjacent-pair deletion orders on small inputs and by constructed maximum-length cases. These are local correctness checks, not new judge measurements.

The stack invariant gives an elementary uniqueness proof. After every prefix, the stack is irreducible and equals that prefix after valid pair deletions. Reading xx leaves any existing reduced stack unchanged: if its top is x, the first x pops it and the second restores it; otherwise the first pushes x and the second pops it. Thus inserting or deleting xx anywhere cannot change the final stack. The original irreducible word must equal this unique result. Each input letter causes one push or pop, so dynamic variants use O(n+1) work and O(n) worst-case auxiliary storage, not constant space. If h is the largest intermediate reduced-prefix length, at most h letters are live on the logical stack, even when the final answer is empty. Allocated capacity may be larger; fixed buffers and retained input are detailed below.

## Checking

The repository uses `judging: tokens`: the exact lowercase restored word, or zero tokens when it is empty. Whitespace layout is ignored; an empty result may therefore be an empty file or a blank line locally. Wrong case, wrong letters, extra tokens or one nonempty token for an empty result fail. This does not permit deleting arbitrary nonadjacent equal letters. An independent oracle explores every available adjacent equal-pair deletion and collects irreducible outcomes; it does not repeat the stack algorithm. The archive's own example is test 01; test 09 places a cancelling pair across the 4096-byte read boundary. gen4 uses seed 4, mode 1 (short base with balanced inserted blocks). This concrete seed produces odd runs of lengths 3, 5 and 3 before an alternating suffix, so the original pattern note is also correct; mode 1 does not force that pattern for every seed.

## Optimized solutions

C++ reads 4096-byte chunks into a static 200000-byte char stack. The explicit stack plus input payload is 204096 bytes before scalar/alignment/stdio storage, reserved even on a short input; output uses fwrite for the live prefix and a separate newline. Java uses a 200000-byte stack plus a 1024-byte input array, 201024 payload bytes before headers/runtime buffers; allocating the fixed byte array also initializes MAX_LENGTH elements. It writes the live prefix, newline and flushes. Both remove the separate whole-input string, but their explicit storage is O(MAX_LENGTH), not O(1). Java work includes O(MAX_LENGTH+n) initialization/processing.

Rust reserves a byte vector with capacity MAX_LENGTH+2, reads the complete input, and compacts it in place: the write position never passes the read position. It then truncates, appends newline and calls write_all. It avoids a separate stack and uses O(1) extra scalar state beyond its O(MAX_LENGTH) reserved input/output buffer; it is not streaming input. Python reads 4096-byte chunks into a dynamic bytearray stack and writes that bytearray plus newline directly. It avoids retaining the whole input and decoding an output string, but still needs O(h+4096) stack/chunk storage, worst-case O(n+4096). Filtering nonlowercase bytes in these alternatives consumes the line ending; valid input still consists of one lowercase line.

Paired Accepted measurements, teaching → optimized: C++ #11288568 (0.031 s / 988 KB) → #11303631 (0.015 s / 284 KB); Java #11288573 (0.093 s / 3828 KB) → #11303632 (0.078 s / 660 KB); Python #11288572 (0.109 s / 1424 KB) → #11303769 (0.093 s / 820 KB); Rust #11288574 (0.015 s / 936 KB) → #11303633 (0.015 s / 396 KB). The first three show lower displayed time, while Rust shows equal displayed time. These paired judge results are not a controlled proof of intrinsic speedup, and no best values from different runs are combined.

## Language notes

Teaching C++ retains two dynamic strings; Go retains the input string, a byte slice reserved to input length, and converts the final stack to a string for fmt.Println. Teaching Java retains its input String, a toCharArray copy and a StringBuilder stack with character storage. Teaching Python keeps input bytes, bytearray stack and a decoded output string; Rust keeps the input String and a separate Vec<u8>, later consumed by String::from_utf8 without needing a second output-stack copy. All have O(n) worst-case dynamic storage. Compact implementations keep meaningful differences and do not replace the teaching files.

The current cached audit confirms coverage in every family under the shared [rating criteria](../../RATING_CRITERIA.md): strictly under 1024 KB compares time only; at or above it, both metrics apply. Sparse exact-compiler/reference/tick rules remain applicable, without a first-place or relative-gain requirement. The C++ compact qualifies while its simpler file remains for clarity/correctness; the other bases and all four alternatives qualify. Identical fast copies are unnecessary. All nine source files, comments and paired Accepted/compiler/time/memory table entries remain unchanged.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|------------|
| [1654_implementation.cpp](1654_implementation.cpp) | G++ 13.2 x64 | implementation | O(n+1) time; O(n) worst-case auxiliary storage | AC | 0.031 s | 988 KB | 11288568 |
| [1654_implementation.go](1654_implementation.go) | Go 1.14 x64 | implementation | O(n+1) time; O(n) worst-case auxiliary storage | AC | 0.015 s | 3072 KB | 11288569 |
| [1654_implementation.java](1654_implementation.java) | Java 1.8 | implementation | O(n+1) time; O(n) worst-case auxiliary storage | AC | 0.093 s | 3828 KB | 11288573 |
| [1654_implementation.py](1654_implementation.py) | Python 3.12 x64 | implementation | O(n+1) time; O(n) worst-case auxiliary storage | AC | 0.109 s | 1424 KB | 11288572 |
| [1654_implementation.rs](1654_implementation.rs) | Rust 1.75 x64 | implementation | O(n+1) time; O(n) worst-case auxiliary storage | AC | 0.015 s | 936 KB | 11288574 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|------------|
| [1654_implementation_optimized.cpp](1654_implementation_optimized.cpp) | G++ 13.2 x64 | implementation | O(n+1) time; O(MAX_LENGTH+4096) reserved bytes | AC | 0.015 s | 284 KB | 11303631 |
| [1654_implementation_optimized.java](1654_implementation_optimized.java) | Java 1.8 | implementation | O(n+MAX_LENGTH) time; O(MAX_LENGTH+1024) byte arrays | AC | 0.078 s | 660 KB | 11303632 |
| [1654_implementation_optimized.py](1654_implementation_optimized.py) | Python 3.12 x64 | implementation | O(n+1) time; O(h+4096) stack/chunk bytes, h<=n | AC | 0.093 s | 820 KB | 11303769 |
| [1654_implementation_optimized.rs](1654_implementation_optimized.rs) | Rust 1.75 x64 | implementation | O(n+1) processing; O(MAX_LENGTH) reserved buffer, O(1) extra state | AC | 0.015 s | 396 KB | 11303633 |
