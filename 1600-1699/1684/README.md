# 1684. Jack's Last Word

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

The repository uses `judging: checker`. The runner supplies a stored expected output for static fixtures and output from the configured C++ reference for generated fixtures. The checker itself does not run an independent Accepted program or solve feasibility: it requires the first output token to equal the reference’s first token, with exact case. For Yes it accepts only that one token, trusting the reference verdict. For No it checks that every subsequent nonempty token is a prefix of the pattern and their concatenation is exactly the text; it does not require the reference’s pieces or a minimum piece count. Whitespace layout is ignored, including the stated two-line arrangement. Missing pieces, changed letters, wrong case in the verdict and extra output after Yes fail. The two own examples replace the former displayed examples retained as tests 08 and 09.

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

The checker trusts the supplied expected verdict and validates pieces for No; independent feasibility checks belong to separate local tests, not to checker.py.

## Optimized solutions

The new algorithm uses prefix-function matching and a backward longest-suffix greedy, rather than the simple Z-function and forward reachable cuts. The dictionary consists of prefixes: extending the final piece leftwards can only truncate an earlier valid prefix, so choosing the longest possible last piece is safe. Record the matched length at each text endpoint, reconstruct cuts backwards and emit selected slices (Python collects a bytearray; the other alternatives use buffered writes). Packed links and lengths replace the combined Z buffer and copied output pieces.

Output/storage details: the prefix-function matcher records the longest pattern-prefix suffix for each text endpoint. During backward reconstruction, matched[end] receives bit 31 to mark a selected cut; its positive length fits 17 bits (≤75000), so the flag is disjoint. The next endpoint is smaller and has not been marked yet. This packs cut flags into matched lengths, without a separate cut list. C++/Go/Java/Rust then write selected original slices through stdio or buffered output. Python specifically creates a bytearray, extends it with copied text slices and writes the complete answer once; it does not stream slices. If p is the number of pieces, this bytearray has n+p+3 bytes, at most 2 n+3. A temporary slice may also be present.

Go/Rust retain the full raw input and use 32-bit prefix[m] and matched[n+1], plus a 4096-byte output buffer. Python uses four-byte array("I") elements for these arrays and byte-string inputs, plus its O(n) output. C++ instead reserves fixed MAX_LENGTH=75000 arrays even for short inputs: two 75001-byte strings, 75000 prefix values and 75001 matched values, totaling 750006 payload bytes before stdio/scalars. Java reserves two 75000-byte word buffers, allocates actual-length int arrays, and uses 4096-byte input/output buffers. These fixed reservations differ from logical O(m+n) dynamic arrays. All optimized algorithms still take O(m+n) time; output may be assembled or buffered in chunks.

- `1684_greedy_strings.cpp`: 0.015 s / 836 KB; base `1684_strings.cpp`: 0.015 s / 6084 KB; relative change: time -0.0%, memory -86.3%.
- `1684_greedy_strings.go`: 0.015 s / 2068 KB; base `1684_strings.go`: 0.031 s / 7368 KB; relative change: time -51.6%, memory -71.9%.
- `1684_greedy_strings.java`: 0.109 s / 1248 KB; base `1684_strings.java`: 0.140 s / 8584 KB; relative change: time -22.1%, memory -85.5%.
- `1684_greedy_strings.py`: 0.156 s / 1692 KB; base `1684_strings.py`: 0.250 s / 7360 KB; relative change: time -37.6%, memory -77.0%.
- `1684_greedy_strings.rs`: 0.015 s / 1288 KB; base `1684_strings.rs`: 0.031 s / 4176 KB; relative change: time -51.6%, memory -69.2%.

## Language notes

Current coverage uses the shared [rating criteria](../../RATING_CRITERIA.md), without separate first-place or 30% improvement admission. Only optimized C++ is below 1024 KB and compares time alone; all other displayed runs compare both metrics. C++ uses its greedy alternative (time 1/68); the teaching file misses memory rank. Java uses its greedy alternative (1/31 in both), Python its greedy alternative (time 8/41, memory 1/41). The Java/Python teaching versions miss their time target and remain for correctness and clarity.

Go has no eligible current-version rival but two older Go 1.3 rivals after same-language fallback; Rust similarly has four older-version rivals. Ordinary ranks apply, not exact-version sparse references or empty-sample admission. Both teaching and greedy sources qualify in each of those two families, so bases may cover without identical copies; distinct memory-saving alternatives remain. No manual approvals are needed here. Historical language labels below preserve the old report only. All ten source files, meaningful comments, paired Accepted/compiler/time/memory fields and existing markers are unchanged.

### Historical snapshot: 1–2 November 2026

The bullets retain old measurements and then-named covering files. That report used first place outside C++, both metrics throughout and formal coverage for empty samples. Those obsolete rules/labels do not override the current mapping above.

- C++: preferred teaching base `1684_strings.cpp`; covering source `1684_greedy_strings.cpp`; time/memory places 1/1, other-author entries 67/67.

- Go: preferred teaching base `1684_strings.go`; covering source `1684_strings.go`; time/memory places 1/1, other-author entries 0/0.

- Java: preferred teaching base `1684_strings.java`; covering source `1684_greedy_strings.java`; time/memory places 1/1, other-author entries 6/6.

- Python/PyPy: preferred teaching base `1684_strings.py`; covering source `1684_greedy_strings.py`; time/memory places 6/1, other-author entries 30/30.

- Rust: preferred teaching base `1684_strings.rs`; covering source `1684_strings.rs`; time/memory places 1/1, other-author entries 0/0.

## Solutions

The simple table includes the preferred teaching sources and preserved Accepted alternatives. The language notes identify the preferred base for each family.

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1684_strings.cpp](1684_strings.cpp) | G++ 13.2 x64 | strings | O(m + n) | AC | 0.015 s | 6084 KB | 11308841 |
| [1684_strings.go](1684_strings.go) | Go 1.14 x64 | strings | O(m + n) | AC | 0.031 s | 7368 KB | 11288854 |
| [1684_strings.java](1684_strings.java) | Java 1.8 | strings | O(m + n) | AC | 0.140 s | 8584 KB | 11288857 |
| [1684_strings.py](1684_strings.py) | Python 3.12 x64 | strings | O(m + n) | AC | 0.250 s | 7360 KB | 11309202 |
| [1684_strings.rs](1684_strings.rs) | Rust 1.75 x64 | strings | O(m + n) | AC | 0.031 s | 4176 KB | 11309203 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1684_greedy_strings.cpp](1684_greedy_strings.cpp) | G++ 13.2 x64 | greedy, strings | O(pattern length + text length) | AC | 0.015 s | 836 KB | 11309270 |
| [1684_greedy_strings.go](1684_greedy_strings.go) | Go 1.14 x64 | greedy, strings | O(pattern length + text length) | AC | 0.015 s | 2068 KB | 11309272 |
| [1684_greedy_strings.java](1684_greedy_strings.java) | Java 1.8 | greedy, strings | O(pattern length + text length) | AC | 0.109 s | 1248 KB | 11309271 |
| [1684_greedy_strings.py](1684_greedy_strings.py) | Python 3.12 x64 | greedy, strings | O(pattern length + text length) | AC | 0.156 s | 1692 KB | 11309268 |
| [1684_greedy_strings.rs](1684_greedy_strings.rs) | Rust 1.75 x64 | greedy, strings | O(pattern length + text length) | AC | 0.015 s | 1288 KB | 11309273 |
