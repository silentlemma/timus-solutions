# 1219. A million letters with no letter, pair or triple too common

[Timus 1219](https://acm.timus.ru/problem.aspx?space=1&num=1219) · difficulty 121 · constructive

Original problem by Pavel Atnashev and Leonid Volkov, from the Seventh Ural State University Collegiate Programming Contest.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

Print 1,000,000 lowercase Latin letters such that every letter occurs at
most 40,000 times, every two consecutive letters at most 2,000 times and
every three consecutive letters at most 100 times.

Time limit: 1 second. Memory limit: 64 MB.

## Input

There is no input.

## Output

One line with the letters.

## Checking

Any sequence that meets the three limits is accepted.

## Examples

There is no input, and the statement gives no example output.

## Solution

Spread the million letters as evenly as possible. There are 26 letters,
`26² = 676` pairs and `26³ = 17,576` triples, so a perfectly even spread
gives about 38,462, 1,479 and 57 occurrences, all under the limits.

A de Bruijn cycle of order 3 over 26 letters has C=26³=17576 positions and contains each triple once at cyclic starting positions. Repeat it and take the first L=1000000 letters. Every linear window start lies within the first 57 complete periods of the infinite repetition. Thus any triple occurs at most 57 times, any pair at most 57×26=1482 times, and any letter at most 57×676=38532 times, below all limits. Exact pair/letter ratios hold for complete cyclic periods, not necessarily for the final partial period. The cycle is built at runtime by concatenating lexicographically ordered Lyndon words whose lengths divide 3, not loaded as a pregenerated answer.

Let C=26³=17576 be the cycle length and L=1000000 the required letters. Generating the cycle and writing the answer costs `O(C + L)` time in all versions. Simple C++/Go/Python/Rust retain a full output allocation plus the cycle, `O(L + C)` live space; Python may also hold repeated/sliced strings temporarily. Simple Java reserves an int array of L entries for its cycle despite using only C entries, plus L+1 output bytes, also `O(L + C)` with a larger constant. Optimized C++/Java/Python retain one byte-valued cycle; optimized Go/Rust retain both their integer cycle and a byte block. Each streams the output using `O(C + B)` space with library buffer B, never allocating the million-letter answer. Recursion depth is at most ORDER+1=4; small generation arrays and final partial blocks are included in these bounds.

Pitfalls:

- the windows that cross from one copy to the next are cyclic windows of
  the sequence, so they do not break the balance;
- a random sequence would probably pass too, but its largest triple count
  would only be about 90, close to the limit.

The output was checked against all three limits, and the counts above are
its actual maxima.

## Optimized solutions

The optimized C++ solution builds the cycle directly as 17,576 bytes,
one per letter, and writes it 56 times with `fwrite`, followed by its
first 15,744 letters, instead of filling a string of a million letters;
the output is the same: {optimized C++ implementation}.

The optimized Go solution turns the cycle into a block of 17,576 bytes,
one per letter, and writes it 56 times through `bufio`, followed by its
first 15,744 letters, instead of filling a slice of a million bytes; the
output is the same: {optimized Go implementation}.

The optimized Java solution builds the cycle directly as 17,576 bytes,
one per letter, and writes it 56 times, followed by its first
15,744 letters, instead of keeping an `int` array and a byte array of a
million entries each; the output is the same:
{optimized Java implementation}.

The optimized Python solution builds the cycle directly in a `bytearray`
of 17,576 letters and writes it 56 times, followed by its first
15,744 letters, instead of creating a list of numbers and a string of a
million letters; the output is the same:
{optimized Python implementation}.

The optimized Rust solution turns the cycle into a block of
17,576 bytes, one per letter, and writes it 56 times through a
`BufWriter`, followed by its first 15,744 letters, instead of collecting
a vector of a million bytes; the output is the same:
{optimized Rust implementation}.

## Language notes

All versions use the same recursive cycle construction and append a final newline. Simple versions materialize the million-letter answer and pass it to one high-level output call. Optimized versions make repeated block writes: 56 complete cycles of 17576 bytes and a prefix of 15744 bytes, then newline. Buffered or high-level writes are not necessarily single operating-system writes. Both forms produce the same letter sequence.

The cached exact-source audit and shared [rating criteria](../../RATING_CRITERIA.md) qualify optimized C++/Java and both Go/Python sources. Simple C++/Java remain unstarred teaching versions. Below 1024 KB compare only time; qualifying Go and base Python above that boundary require both metrics, using applicable exact-compiler reference comparisons. Rust has no rivals in any compiler version, so no numerical rank is established. Its base source has a separately saved statement/source-bound model-assisted review with manual batch-exception adjudication, not independent individual proof or admission from memory gains. These notes leave its candidate/reference bytes and statement binding unchanged.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1219_constructive.cpp](1219_constructive.cpp) | G++ 13.2 x64 | constructive | O(C + L) time; O(C + L) space | AC | 0.001 s | 1184 KB | 11283683 |
| [1219_constructive.go](1219_constructive.go) | Go 1.14 x64 | constructive | O(C + L) time; O(C + L) space | AC | 0.015 s | 2624 KB | 11283684 |
| [1219_constructive.java](1219_constructive.java) | Java 1.8 | constructive | O(C + L) time; O(C + L) space | AC | 0.062 s | 8868 KB | 11283687 |
| [1219_constructive.py](1219_constructive.py) | Python 3.12 x64 | constructive | O(C + L) time; O(C + L) space | AC | 0.078 s | 3224 KB | 11283686 |
| [1219_constructive.rs](1219_constructive.rs) | Rust 1.75 x64 | constructive | O(C + L) time; O(C + L) space | AC | 0.001 s | 2404 KB | 11283688 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1219_constructive_optimized.cpp](1219_constructive_optimized.cpp) | G++ 13.2 x64 | constructive | O(C + L) time; O(C + B) space | AC | 0.001 s | 96 KB | 11304363 |
| [1219_constructive_optimized.go](1219_constructive_optimized.go) | Go 1.14 x64 | constructive | O(C + L) time; O(C + B) space | AC | 0.001 s | 1624 KB | 11304367 |
| [1219_constructive_optimized.java](1219_constructive_optimized.java) | Java 1.8 | constructive | O(C + L) time; O(C + B) space | AC | 0.001 s | 392 KB | 11304365 |
| [1219_constructive_optimized.py](1219_constructive_optimized.py) | Python 3.12 x64 | constructive | O(C + L) time; O(C + B) space | AC | 0.031 s | 420 KB | 11304366 |
| [1219_constructive_optimized.rs](1219_constructive_optimized.rs) | Rust 1.75 x64 | constructive | O(C + L) time; O(C + B) space | AC | 0.015 s | 468 KB | 11304368 |
