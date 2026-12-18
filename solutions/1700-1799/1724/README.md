# 1724. Origin of Man Clarified

[Timus 1724](https://acm.timus.ru/problem.aspx?space=1&num=1724) · difficulty 658 · strings

Original problem by Alex Samsonov (prepared by Ivan Burmistrov), from the Ural Regional Team Programming Contest 2009.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

Time limit: 0.5 seconds. Memory limit: 64 MB.

DNA strings use the nucleotides `A`, `C`, `G`, `T` and their
antinucleotides `a`, `c`, `g`, `t`. A human string is empty, two human
strings one after the other, or a human string with a nucleotide added
in front and its antinucleotide at the end. Answer whether given
substrings of a string are human.

## Input

A string of length L (1 ≤ L ≤ 100 000) over `ACGTacgt`, then q
(1 ≤ q ≤ 50 000) and q pairs l and r (1 ≤ l ≤ r ≤ L), the first and
last positions of a substring.

## Output

A line of q characters: `1` if the substring is human and `0`
otherwise.

## Checking

The manifest uses token comparison: exactly one token containing q bits in query order. It must equal the expected string byte for byte; surrounding whitespace and a final newline are ignored, but splitting the bit string into multiple tokens or appending a token fails. No numerical tolerance, alternative bit strings or output plans are allowed. Independent short-string checks derive answers from the grammar, not from prefix-state identity.

## Examples

### Example 1

Input:

```
gACcaTtAa
7
2 5
1 9
2 9
3 4
5 6
6 7
8 9
```

Output:

```
1011011
```

## Solution

Human strings are bracket sequences with four kinds of brackets: a
nucleotide opens and its antinucleotide closes. A substring is human
exactly when a stack, fed its letters, never meets a close that does
not fit the top and ends empty.

Feed the whole string to one stack and give the stack after each prefix
a name, a node of a tree. A push makes a new child of the current node,
a close that fits goes back to the parent, and a close that does not
fit, or meets the bottom, starts a new lone node. A substring from l to
r is human exactly when the node after r is the node after l − 1: a
human piece pushes only what it pops again, and any piece that dips
below its start, or meets a wrong close, can never come back, since
every later push makes a new node. So each query is one comparison.
`O(L + q)`.

Our example starts with an invalid `g`. The intervals 2–5 (`ACca`), 2–9 (`ACcaTtAa`), 3–4 (`Cc`), 6–7 (`Tt`) and 8–9 (`Aa`) are balanced. The full interval starts with a close and 5–6 is `aT`, so those two answers are zero.

Pitfalls:

- `cC` and `GTgt` are not human: the order and the nesting both
  matter;
- a close that fits the global stack may belong to an opener before l,
  which is why equal stack contents are not enough and the nodes must
  be the same;
- with 50 000 queries and a limit of 0.5 s, each query must be answered
  without walking through its substring.

Every push must allocate a fresh identity even when its letter and parent match an earlier node. Otherwise `AaAa` would recreate the same apparent `A` stack at prefixes 1 and 3, falsely accepting substring 2–3 (`aA`). Invalid closes create fresh roots with a nonletter sentinel; a later close cannot pop such a root. At most L new nodes are created, and every query compares two stored integers, without recursion.

All teaching versions use O(L+q) algorithmic storage: O(L) prefix states, parent links, letters and DNA, plus an O(q) accumulated answer. Go's output string conversion and Java's output builder/final string may add another O(q) temporary. Python reads/splits the entire input, also copies token references in data[2:], decodes DNA, and stores integer objects and references in lists. Rust retains the complete physical input String. With I physical input bytes, these whole-input implementations use O(I+L+q) total space and O(I+L+q) time, including parsing. Table O(L+q) treats bounded six-digit coordinates as constant-size input fields. This distinguishes algorithmic payload from allocator/runtime RSS.

Independent interval-DP uses the grammar rules empty/concatenation/wrapping to validate all short substrings; direct per-query typed stacks agree. Maximal long inputs are checked by closed-form answers for all-open/all-close, deeply nested and adjacent-pair strings. No claim of a new judge comparison is made.

## Optimized solutions

The compact ID is the 1-based position of the character creating it, including a fresh barrier for a wrong close, not just opener positions. On a matching close, the parent is state[current−1]; otherwise the ID becomes the current position. A barrier was created by a lowercase character, so its original byte cannot equal an uppercase opener and it cannot be popped. Distinct occurrence IDs preserve the same forest semantics as the teaching programs. IDs are at most 100000, safely below 2^17, hence u32/uint32 suffice; array('I') uses four bytes on the supported CPython environment.

Go uses a 32-bit prefix state that also stores each stack link, and streams query answers. Submission 11317325 used 2360 KB compared with 6968 KB for the simple version.

Rust uses a 32-bit prefix state that also stores each stack link, and streams query answers. Submission 11317330 used 888 KB compared with 3416 KB for the simple version.

Python stores prefix states and stack links in one 32-bit array, reads queries line by line, and accumulates the answers in a byte array. Submission 11317334 used 1120 KB compared with 13616 KB for the simple version.

**Timus submissions for the simple versions**

G++ 13.2 x64 №11321922 · Java 1.8 №11321749 · Rust 1.75 x64 №11321912 · Go 1.14 x64 №11322069 · Python 3.12 x64 №11322070.

Compact Go streams queries/answers and retains the scanner buffer plus O(L) 32-bit states, O(L) total. Scanner maximum token capacity is 100001, enough for the legal 100000-letter DNA and its delimiter; Scanner.Bytes is consumed by states before the scanner advances. Compact Rust streams numbers/output but still retains its DNA String and states, O(L) plus fixed buffers. Compact Python releases the temporary DNA after preprocessing, retains O(L) packed states and q+1 output bytes, and tokenizes one query line at a time: O(L+q), not O(L) total. A legal query line is bounded; it does not retain all query tokens.

Paired Accepted times: Go 0.078→0.031 s, Rust 0.046→0.062 s, Python 0.14→0.171 s. Memory falls by 4608, 2528 and 12496 KB respectively using the submissions above. Compact Rust and Python trade slower measured time for less memory; a memory optimization is not a universal speedup. All teaching versions and same-run metric pairs remain.

## Language notes

C++/Go/Java teaching use ordinary buffered input and explicit parent/letter arrays; Python lists hold objects/references, Rust usize arrays use native word widths. Compact ports reuse prefix links and bounded 32-bit indices; Go/Rust stream output, Python accumulates bytes. Under the shared [criteria](../../RATING_CRITERIA.md), C++ passes both ranks 2/29 time and 5/29 memory. Go one exact rival #9894591 (0.046 s /15292 KB) gives limits 0.062 s and 17585.80 KB: the teaching 0.078 s misses time but remains for clarity, compact 0.031 s /2360 KB passes both. Java nine exact rivals select third #8879587 (0.218 s /15648 KB), limits 0.25070 s /17995.20 KB, our 0.125 s /5816 KB passes. CPython has two exact rivals despite nine modern family rivals; second #11150425 (0.375 s /33756 KB) gives 0.43125 s /38819.40 KB, both versions pass both. Rust has no current rival, falls back to one Rust 1.45 entry and both versions pass ordinary top-10 ranks; compact 888 KB compares time alone. Existing C++/Java bases suffice without identical copies. All markers and measurements remain unchanged.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|---|
| [1724_strings.cpp](1724_strings.cpp) | G++ 13.2 x64 | strings | O(L + q) | AC | 0.031 s | 1592 KB | 11321922 |
| [1724_strings.go](1724_strings.go) | Go 1.14 x64 | strings | O(L + q) | AC | 0.078 s | 6968 KB | 11322069 |
| [1724_strings.java](1724_strings.java) | Java 1.8 | strings | O(L + q) | AC | 0.125 s | 5816 KB | 11321749 |
| [1724_strings.py](1724_strings.py) | Python 3.12 x64 | strings | O(L + q) | AC | 0.14 s | 13616 KB | 11322070 |
| [1724_strings.rs](1724_strings.rs) | Rust 1.75 x64 | strings | O(L + q) | AC | 0.046 s | 3416 KB | 11321912 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|---|
| [1724_strings_optimized.go](1724_strings_optimized.go) | Go 1.14 x64 | strings | O(L + q) | AC | 0.031 s | 2360 KB | 11317325 |
| [1724_strings_optimized.rs](1724_strings_optimized.rs) | Rust 1.75 x64 | strings | O(L + q) | AC | 0.062 s | 888 KB | 11317330 |
| [1724_strings_optimized.py](1724_strings_optimized.py) | Python 3.12 x64 | strings | O(L + q) | AC | 0.171 s | 1120 KB | 11317334 |
