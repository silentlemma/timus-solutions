# 1684. Splitting a word into prefixes of another

[Timus 1684](https://acm.timus.ru/problem.aspx?space=1&num=1684) · difficulty 266 · strings

Original problem by Dmitry Ivankov, from the Tenth Ural State University Open Personal Contest, February 28, 2009.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

Given a word and a second word, split the second word into pieces that
are each a nonempty prefix of the first, or report that it cannot be
done.

Time limit: 0.5 seconds. Memory limit: 64 MB.

## Input

The two words, one per line, nonempty, lowercase Latin letters, each at
most 75000 long.

## Output

No and, on the next line, the pieces separated by spaces, if a split
exists; otherwise Yes. Any valid split is accepted.

## Checking

The repository uses `judging: checker`. The runner supplies a stored expected output for static fixtures and output from the configured C++ reference for generated fixtures. The checker itself does not run an independent Accepted program or solve feasibility: it requires the first output token to equal the reference’s first token, with exact case. For Yes it accepts only that one token, trusting the reference verdict. For No it checks that every subsequent nonempty token is a prefix of the pattern and their concatenation is exactly the text; it does not require the reference’s pieces or a minimum piece count. Whitespace layout is ignored, including the stated two-line arrangement. Missing pieces, changed letters, wrong case in the verdict and extra output after Yes fail.

## Examples

### Example 1

Input:

```
bba
bbba
```

Output:

```
No
b bba
```

### Example 2

Input:

```
cab
caba
```

Output:

```
Yes
```

## Solution

Let z[p] be the length of the longest prefix of the first word that
starts at position p of the second one: the Z-function of
word + "#" + last gives all of them in linear time. From a cut at p the
next piece may end at any of p + 1, …, p + z[p], since every shorter
prefix also fits. So the reachable cuts always form a whole range
0, …, reach: sweep p from 0 while p ≤ reach and extend reach to
p + z[p]. Each newly covered cut q remembers the p that covered it,
and walking these links back from the end gives the pieces.

Auxiliary space: the teaching Z algorithm keeps m+n+1 Z entries and n+1 predecessor cuts, so O(m+n) integer entries, plus the input, combined string and output. At most n pieces contain exactly n text characters; their headers and the space-separated answer also cost O(n). C++/Java/Python copy piece contents; Go string slices and Rust &str pieces borrow the retained text instead. Java also retains its read-all text/StringBuilder; Python retains split input strings and boxed integer lists; Go uses native int slices and Rust usize vectors. All remain O(m+n) under the stated alphabet and bounds, with different constants. Every cut gets its predecessor once, so the inner range loop does not make the simple algorithm quadratic.

If the sweep stops before the end of the second word, the answer is
Yes. `O(m + n)` for words of lengths m and n.

Pitfalls:

- taking the longest prefix every time can fail: for aab and aaab the
  greedy aa leaves ab, while a + aab works (test 06);
- the answer words are inverted: No means a split exists;
- the answer can contain 75000 pieces: assemble it once or use buffered slice output, rather than assuming every implementation stores it whole.

Here z[p] is indexed within the text. In the combined Z array its entry is at m + 1 + p, after the m pattern letters and the separator.

## Optimized solutions

The new algorithm uses prefix-function matching and a backward longest-suffix greedy, rather than the simple Z-function and forward reachable cuts. The dictionary consists of prefixes: extending the final piece leftwards can only truncate an earlier valid prefix, so choosing the longest possible last piece is safe. Record the matched length at each text endpoint, reconstruct cuts backwards and emit selected slices (Python collects a bytearray; the other alternatives use buffered writes). Packed links and lengths replace the combined Z buffer and copied output pieces.

Output/storage details: the prefix-function matcher records the longest pattern-prefix suffix for each text endpoint. During backward reconstruction, matched[end] receives bit 31 to mark a selected cut; its positive length fits 17 bits (≤75000), so the flag is disjoint. The next endpoint is smaller and has not been marked yet. This packs cut flags into matched lengths, without a separate cut list. C++/Go/Java/Rust then write selected original slices through stdio or buffered output. Python specifically creates a bytearray, extends it with copied text slices and writes the complete answer once; it does not stream slices. If p is the number of pieces, this bytearray has n+p+3 bytes, at most 2 n+3. A temporary slice may also be present.

Go/Rust retain the full raw input and use 32-bit prefix[m] and matched[n+1], plus a 4096-byte output buffer. Python uses four-byte array("I") elements for these arrays and byte-string inputs, plus its O(n) output. C++ instead reserves fixed MAX_LENGTH=75000 arrays even for short inputs: two 75001-byte strings, 75000 prefix values and 75001 matched values, totaling 750006 payload bytes before stdio/scalars. Java reserves two 75000-byte word buffers, allocates actual-length int arrays, and uses 4096-byte input/output buffers. These fixed reservations differ from logical O(m+n) dynamic arrays. All optimized algorithms still take O(m+n) time; output may be assembled or buffered in chunks.

## Language notes

In the recorded runs the optimized versions compared with their basic counterparts as follows.

- C++, Java, Python — lower time and memory.
- Go, Rust — lower memory at the same time.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1684_strings.cpp](1684_strings.cpp) | G++ 13.2 x64 | strings | O(m + n) | AC | 0.031 s | 6088 KB | 11342512 |
| [1684_strings.go](1684_strings.go) | Go 1.14 x64 | strings | O(m + n) | AC | 0.031 s | 7016 KB | 11342513 |
| [1684_strings.java](1684_strings.java) | Java 1.8 | strings | O(m + n) | AC | 0.14 s | 8564 KB | 11342515 |
| [1684_strings.py](1684_strings.py) | Python 3.12 x64 | strings | O(m + n) | AC | 0.25 s | 7060 KB | 11342517 |
| [1684_strings.rs](1684_strings.rs) | Rust 1.75 x64 | strings | O(m + n) | AC | 0.015 s | 4176 KB | 11342519 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1684_greedy_strings_optimized.cpp](1684_greedy_strings_optimized.cpp) | G++ 13.2 x64 | greedy, strings | O(pattern length + text length) | AC | 0.015 s | 840 KB | 11342600 |
| [1684_greedy_strings_optimized.go](1684_greedy_strings_optimized.go) | Go 1.14 x64 | greedy, strings | O(pattern length + text length) | AC | 0.031 s | 2080 KB | 11342601 |
| [1684_greedy_strings_optimized.java](1684_greedy_strings_optimized.java) | Java 1.8 | greedy, strings | O(pattern length + text length) | AC | 0.109 s | 1260 KB | 11342663 |
| [1684_greedy_strings_optimized.py](1684_greedy_strings_optimized.py) | Python 3.12 x64 | greedy, strings | O(pattern length + text length) | AC | 0.14 s | 1432 KB | 11342605 |
| [1684_greedy_strings_optimized.rs](1684_greedy_strings_optimized.rs) | Rust 1.75 x64 | greedy, strings | O(pattern length + text length) | AC | 0.015 s | 1300 KB | 11342650 |
