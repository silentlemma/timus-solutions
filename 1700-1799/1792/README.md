# 1792. Correcting a Seven-Bit Parity Word

[Timus 1792](https://acm.timus.ru/problem.aspx?space=1&num=1792) · difficulty 84 · implementation

Original problem by Sofia Tekhazheva (prepared by Olga Soboleva), from the Ural Regional Team Programming Contest 2010.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

A valid seven-bit word is d₁, d₂, d₃, d₄, p₁, p₂, p₃, with p₁=d₂⊕d₃⊕d₄, p₂=d₁⊕d₃⊕d₄ and p₃=d₁⊕d₂⊕d₄. Every value is 0 or 1 and ⊕ is XOR. At most one position was changed from a valid word; restore the valid word at Hamming distance at most one. These equations specify the ordering from the original figure without requiring the figure.

Time limit: 1.0 second. Memory limit: 64 MB.

## Input

One line contains seven space-separated binary integers (0 or 1): the four data bits followed by the three parity bits in the specified order.

## Output

The seven bits of a valid code that differs from the input in at most
one place.

## Checking

Exactly seven canonical 0/1 tokens in the original order. The recovered valid word is unique, so exact token comparison is appropriate. Whitespace is ignored; extra/missing tokens, wrong bits, explicit signs or leading zeroes fail if they differ from the expected spelling. No numerical tolerance applies.

## Examples

### Example 1

Input:

```
1 0 1 0 1 1 1
```

Output:

```
1 0 1 0 1 0 1
```

### Example 2

Input:

```
0 1 1 0 0 1 1
```

Output:

```
0 1 1 0 0 1 1
```

## Solution

The teaching implementations try the received word unchanged, then each of its seven single-bit flips. A candidate is valid exactly when all three equations hold. Python and Rust construct eight candidate lists/vectors; C++/Go/Java mutate and undo one bit. The fixed seven-bit domain gives O(1) logical work/state in either representation.

Number the parity checks by syndrome bits 0, 1, 2. The columns for d₁, d₂, d₃, d₄, p₁, p₂, p₃ are 6, 5, 3, 7, 1, 2, 4: all seven distinct nonzero patterns. Thus neither one nor two changed positions can preserve every check, so two valid codewords differ in at least three places. There are 16 valid data assignments; their disjoint radius-one neighbourhoods each have 8 words, covering all 128 possible inputs. Every received word therefore has exactly one answer at distance≤1. An independent nearest-codeword enumeration verifies this without using the syndrome decoder.

In our first example only p₂ changes from 1 to 0; all four data bits stay intact. The second nonuniform valid word stays unchanged. The input and output orders must not be rearranged into another conventional Hamming-code layout.

Let L be physical input length, including whitespace. Whole-input Python teaching/bitmask sources, Rust teaching and optimized Go require O(L) input time/storage despite O(1) word logic. Python candidate copies contain only eight seven-element words; Rust similarly clones fixed words. C++/Java/Go teaching parsers and native character/syndrome implementations consume input incrementally with bounded storage, though reading L bytes still takes O(L) time. The answer contains seven ASCII digits, six spaces and a line ending: 14 bytes with LF or 15 with CRLF. The explicit Java and Python byte-array answers use LF.

## Optimized solutions

All five readable files and meaningful comments remain. Character-input C++ and Java retain trial flips. Java writes one14-byte answer array; compact C++ emits characters directly. These change I/O and storage, not the correction rule.

Rust uses a fixed seven-byte word and the three-bit syndrome, comparing it with each affected-check column. C-runtime getchar/putchar avoid retaining the whole input String and constructing formatted output.

The PyPy alternative computes syndrome from seven integer values, locates its affected-check column, flushes stdout and calls os._exit(0). The distinct packed CPython alternative stores the seven bits in one integer, counts parity through masks and flips the same column. Its restore function returns a14-byte template, written as raw bytes before direct exit, with no TextIO buffer to flush. The masks and seven-column decoder are derived from parity equations, not an answer table for128 inputs. Process finalization gives no portable performance guarantee.

The Go alternative retains trial flips and reads all bytes with ioutil.ReadAll, intentionally using O(L) input storage. Typed token conversion and64-byte output capacity replace fmt; fastWord temporarily formats the fixed seven-element word. Logical state is constant, while physical input storage is not.

## Language notes

Apply the shared [criteria](../../RATING_CRITERIA.md): top 10 OR top 15% in every family, time alone below 1024 KB; 1–10 exact-compiler peers use the prescribed sparse reference and larger relative/one-tick time allowance. Exclude foreign times below 0.015 s. No separate first-place or 30% improvement rule remains.

Basic C++ supplies qualifying C++ coverage; its distinct character-input alternative remains Accepted but starred. Java and Python use their qualifying alternatives, preserving readable bases; the separate PyPy decoder remains starred. Memory below the shared threshold does not waive time. Exact metrics and receipt identities are kept in the tables.

The Go alternative qualifies by time with memory below the waiver threshold; its basic source misses the mandatory memory comparison. Rust has no current-compiler rival, so both versions qualify by ordinary numerical ranking against the explicit same-family historical fallback. The exact-compiler sparse-reference rule is not applied to that fallback. These are saved audit observations, not live ranks or admission for memory savings.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|------------|
| [1792_implementation.cpp](1792_implementation.cpp) | G++ 13.2 x64 | implementation | O(1) | AC | 0.015 s | 396 KB | 11303512 |
| [1792_implementation.go](1792_implementation.go) | Go 1.14 x64 | implementation | O(1) | AC | 0.031 s | 1168 KB | 11289857 |
| [1792_implementation.java](1792_implementation.java) | Java 1.8 | implementation | O(1) | AC | 0.156 s | 1604 KB | 11303513 |
| [1792_implementation.py](1792_implementation.py) | Python 3.12 x64 | implementation | O(1) logical work; O(L) input time/storage | AC | 0.093 s | 464 KB | 11303514 |
| [1792_implementation.rs](1792_implementation.rs) | Rust 1.75 x64 | implementation | O(1) logical work; O(L) input time/storage | AC | 0.046 s | 228 KB | 11303515 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|------------|
| [1792_implementation_optimized.cpp](1792_implementation_optimized.cpp) \* | G++ 13.2 x64 | implementation | O(1) | AC | 0.031 s | 84 KB | 11303639 |
| [1792_implementation_optimized.java](1792_implementation_optimized.java) | Java 1.8 | implementation | O(1) | AC | 0.109 s | 380 KB | 11303516 |
| [1792_bitmask.rs](1792_bitmask.rs) | Rust 1.75 x64 | bitmask | O(1) | AC | 0.046 s | 60 KB | 11324860 |
| [1792_bitmask.py](1792_bitmask.py) \* | PyPy 3.10 x64 | bitmask | O(1) logical work; O(L) input time/storage | AC | 0.171 s | 264 KB | 11338193 |
| [1792_bitmask_optimized.py](1792_bitmask_optimized.py) | Python 3.12 x64 | bitmask | O(1) logical work; O(L) input time/storage | AC | 0.078 s | 780 KB | 11335771 |
| [1792_implementation_optimized.go](1792_implementation_optimized.go) | Go 1.14 x64 | implementation | O(1) logical work; O(L) input time/storage | AC | 0.031 s | 988 KB | 11328650 |

\* Accepted; the rating target under [RATING_CRITERIA.md](../../RATING_CRITERIA.md) is not yet met. This version may be optimized further.
