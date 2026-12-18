# 1404. Decoding Cumulative Letter Shifts

[Timus 1404](https://acm.timus.ru/problem.aspx?space=1&num=1404) · difficulty 80 · implementation

Original problem by Vladimir Yakovlev, from the Twelfth Team Programming Championship for Schoolchildren of the Sverdlovsk Region, October 15, 2005.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

A word of at most 100 lowercase letters is encrypted like this: the
letters become numbers 0 to 25, 5 is added to the first number, each
following number gets the new value of the one before it added, and all
values are taken modulo 26 and turned back into letters. Given the
encrypted word, print the original one.

Time limit: 1 second. Memory limit: 64 MB.

## Input

The encrypted word.

## Output

The original word.

## Checking

The exact-text runner normalizes CRLF and CR to LF when reading expected and actual output, applies rstrip() to each whole text and compares the remainder. Leading/internal whitespace, letter case and all decoded characters remain significant; this is not token comparison.

## Examples

### Example 1

Input:

```
mqbma
```

Output:

```
hello
```

## Solution

The k-th encrypted value is the (k − 1)-th one plus the k-th letter,
and taking everything modulo 26 changes nothing in that relation. So
each letter is the difference of its code and the code before it,
modulo 26, with 5 standing before the first code. `O(n)`.

Pitfalls:

- the difference can be negative, so it is brought back into 0 … 25
  (test 03, where z turns into e and back);
- the sums of the encryption grow past 25 before the modulo, but the
  codes in the input are already reduced, which is all that is needed.

Plaintext-based cases are constructed by encryption. Generated case 13 instead samples ciphertext runs directly; its expected plaintext comes from the declared C++ reference decoder. The runner compares the resulting full outputs exactly after trailing-whitespace removal.

## Optimized solutions

optimized Python implementation. Python keeps reverse in-place first differences. Work from the last encrypted byte toward the first so the preceding encrypted value is still intact; reduce each difference modulo 26, then undo the initial shift of five on the first letter. Binary input and a bytearray replace Unicode decoding and re-encoding; append a newline, write the bytes once and exit inside main without TextIO printing or flushing. Time O(N), storage O(N). No zip-created integer lists or answer lookup are used; the teaching version remains.

The C++ and Java alternatives decode letters as getchar and System.in.read deliver them, without storing the encrypted word. C++ emits each letter with putchar; Java collects the result in a101-byte array and writes it once. The adjusted modulo-26 difference is nonnegative, so the first-difference algorithm is unchanged.

The entries below use the shared [rating criteria](../../RATING_CRITERIA.md) and exact-source Accepted evidence. Earlier performance discussions describe historical runs and snapshots, not a separate current admission rule. Meaningful simple versions and earlier distinct implementations remain available.

optimized Go implementation. Read a string token and write the decoded string through string-only fastScan/fastPrint branches, removing unused generic conversions. The decoder still takes modulo-26 first differences; no numeric output is used.

## Language notes

Decoding takes O(n) time. Simple versions retain the word and/or answer in O(n) storage; read-all Rust and optimized Go additionally keep I input bytes. Streaming optimized C++ keeps O(1) state, Java uses its bounded 101-byte output array, and optimized Python keeps an O(n) bytearray and writes it once with os.write before os._exit(0). Go fast I/O supports only strings here, not decimal fields.

The shared [criteria](../../RATING_CRITERIA.md) apply. Both C++ sources qualify, while Java and Python use their distinct alternatives for qualifying coverage and retain readable bases. Rust and both Go sources qualify under their sparse-cohort comparisons; basic Go requires both metrics, while its compact alternative is below the memory-waiver threshold. Exact paired measurements remain in the tables.

The paired table receipts record lower time at higher memory for optimized Python. A single favorable observation does not establish a general speedup.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|------------|
| [1404_implementation.cpp](1404_implementation.cpp) | G++ 13.2 x64 | implementation | O(n) | AC | 0.015 s | 360 KB | 11286038 |
| [1404_implementation.go](1404_implementation.go) | Go 1.14 x64 | implementation | O(n) | AC | 0.031 s | 1068 KB | 11286039 |
| [1404_implementation.java](1404_implementation.java) | Java 1.8 | implementation | O(n) | AC | 0.093 s | 1612 KB | 11286041 |
| [1404_implementation.py](1404_implementation.py) | Python 3.12 x64 | implementation | O(n) | AC | 0.078 s | 352 KB | 11286040 |
| [1404_implementation.rs](1404_implementation.rs) | Rust 1.75 x64 | implementation | O(n) | AC | 0.015 s | 208 KB | 11286042 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|------------|
| [1404_implementation_optimized.cpp](1404_implementation_optimized.cpp) | G++ 13.2 x64 | implementation | O(n) | AC | 0.015 s | 84 KB | 11303604 |
| [1404_implementation_optimized.java](1404_implementation_optimized.java) | Java 1.8 | implementation | O(n) | AC | 0.093 s | 328 KB | 11303464 |
| [1404_implementation_optimized.py](1404_implementation_optimized.py) | Python 3.12 x64 | implementation | O(N) time; O(N) storage | AC | 0.062 s | 624 KB | 11335767 |
| [1404_implementation_parsing_optimized.go](1404_implementation_parsing_optimized.go) | Go 1.14 x64 | implementation, parsing | O(n) | AC | 0.015 s | 912 KB | 11330992 |
