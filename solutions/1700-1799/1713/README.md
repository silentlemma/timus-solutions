# 1713. Key Substrings

[Timus 1713](https://acm.timus.ru/problem.aspx?space=1&num=1713) · difficulty 633 · strings

Original problem by Dmitry Ivankov (idea by Alexander Mironenko), from the NEERC 2009 Eastern Subregional Contest.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

**Current source verification.** The current solution tables below now use source-verified Accepted receipts for the revised files. Earlier review notes mentioning pending submissions or historical table pairs describe the checkpoint before resubmission; those pending-Accepted statements are superseded by this verification. Time and memory in each current row come from its single listed submission. Separate simple versions are retained for clarity and are not optimization targets.

## Task

Time limit: 2 seconds. Memory limit: 64 MB.

A key of a command is a substring of it that is not a substring of any
other command. For each of n commands find a shortest key.

## Input

n (2 ≤ n ≤ 1000), then n commands: lowercase Latin letters, 1 to 100
of them. No command is a substring of another.

## Output

A shortest key of each command, in the input order. Any shortest key
is accepted.

## Checking

The manifest uses `judging: checker`. It requires exactly n whitespace-separated key tokens, in command order. Each key must be a substring of its own command and of no other command. Its length must equal the length of the corresponding reference token: the checker trusts those lengths and does not independently derive the optimum. It accepts different shortest keys of the same length, ignores line breaks and allows repeated occurrences within the same command. Separate local checks enumerate sets of distinct substrings per command, recording command ownership rather than occurrence counts; large cases use exact fixed-length substring dictionaries and monotone length search. Our example has a repeated unique key within its own command; the former example remains test 14.

## Examples

### Example 1

Input:

```
3
ababa
cacab
bcabc
```

Output:

```
ba
ac
bc
```

## Solution

A substring that starts at position p of a command lies in another
command exactly when it is a prefix of some suffix of that other
command. So at p the shortest key is one letter longer than the
longest common prefix with any suffix of another command, if it fits
before the end of the command.

Sort all suffixes of all commands, at most 10⁵ of them. In sorted
order the common prefix of two suffixes is the minimum of the common
prefixes of neighbours between them. So the largest common prefix with
another command's suffix is reached at the nearest such suffix above
or below. Two sweeps find it. Going down, the running value restarts
at the neighbour's common prefix when the neighbour belongs to another
command, and otherwise takes the minimum with it. Going up works the
same way. The best start of each command then gives its key.
`O(L log L · ℓ)` for L letters in all and commands of length ℓ.

Pitfalls:

- the whole command is always a key, as no command is inside
  another, so every command gets an answer;
- a substring that repeats within its own command can still be a key:
  only other commands count;
- any shortest key is accepted, so the tests use a checker.

Let L≤100000 be total input letters, ℓ≤100 the maximum command length, I the physical input size and O the formatted output size. There are L suffixes and sorting takes O(L log L) comparisons of at most ℓ characters. The teaching Python LCP routine binary-searches slice equality, costing O(ℓ log ℓ) per neighbor in the worst case; its O(Lℓ log ℓ) total is still bounded by the stated O(L log L · ℓ) because ℓ≤L.

Teaching C++ stores (owner,start) integer pairs and two int arrays, without copying suffix text: O(L+n) auxiliary entries, plus the original words, chosen key strings and sort stack. Go stores suffix string headers borrowing original word storage plus owners and two native-int arrays. On x64 those three main payloads use about 24 L+8 L+8 L=40 L bytes before capacities, headers and other storage. Rust similarly uses borrowed byte slices and owners, two usize arrays and stable-sort scratch O(L); it retains the whole input and joins the final answers. These versions use O(L+I+O) overall where the physical text is retained.

Teaching Java 8 substring copies suffix character arrays; teaching Python slicing copies suffix string contents. Their aggregate suffix lengths T=sum(m(m+1)/2)≤L(ℓ+1)/2≤5050000 characters give O(Lℓ+I+O) space, plus O(L) objects/references and sorting scratch. Java also has boxed Integer order entries and owner/adjacent/shared int arrays. Python has suffix tuples, reference lists and selected strings; this is not the O(L) payload of a position-only implementation.

## Optimized solutions

Go packs each suffix position into 32 bits and stores common-prefix lengths in byte arrays. Submission 11317316 used 1728 KB compared with 10568 KB for the simple version.

Rust packs each suffix position into 32 bits and stores common-prefix lengths in byte arrays. Submission 11317319 used 800 KB compared with 5644 KB for the simple version.

Java packs each suffix position into 32 bits and stores common-prefix lengths in byte arrays. Submission 11317320 used 2000 KB compared with 20308 KB for the simple version.

Python packs each suffix and its position into one integer. Each lowercase letter takes five bits. Zero padding puts a shorter suffix first when it is a prefix of another. After discarding the position bits, the highest differing bit identifies the first unequal letter. Python 3.12 x64, submission 11319668. Time 0.546 → 0.328 s, memory 20160 → 12324 KB.

**Timus submissions for the simple versions**

G++ 13.2 x64 №11321951 · Python 3.12 x64 №11321948 · Rust 1.75 x64 №11321950 · Go 1.14 x64 №11322285 · Java 1.8 №11322286.

C++ stores suffix positions in 32-bit integers and prefix lengths in bytes. G++ 13.2 x64, submission 11322344. Time 0.062 → 0.062 s, memory 1908 → 676 KB.

Packed C++/Go/Rust store (owner<<7)|start in u32: owner≤999 and start≤99 give at most 127971<2¹⁷. Adjacent and left LCP arrays each use L bytes; lengths≤100 fit unsigned bytes and Java signed byte too. C++/Go/Rust main suffix/LCP payload is 4 L+L+L=6 L bytes, in addition to words, answers, I/O and sorting storage. Java uses primitive merge sort with two int[L] arrays (one shared scratch array), then two byte[L] LCP arrays and int[n] key starts/lengths; it avoids per-suffix strings and boxed order objects. Whole-input Rust also keeps I bytes; Go Scanner reads bounded word tokens of at most 100 bytes.

Packed Python encodes letters 1..26 in 5-bit digits, zero-pads to ℓ characters and appends 17 position bits. Zero is smaller than every letter, so proper prefixes sort first; the low position bits only break identical-text ties. XOR after discarding those bits identifies the first differing letter; equal encodings use the actual remaining suffix length. Each integer has at most 5ℓ+17≤517 bits. With q big-integer limbs, encoding/comparing costs O(q), giving O(Lq log L) time and O(Lq+I+O) space rather than unit-cost unbounded integers. Under the fixed ℓ≤100 limit q is bounded. The final positions array uses unsigned ints, with two bytearrays for LCP. Peak memory includes both the sorted integer list and these arrays until the list is deleted; deletion does not guarantee immediate RSS reduction.

## Language notes

Apply [RATING_CRITERIA.md](../../RATING_CRITERIA.md). Both C++ sources qualify: teaching 1908 KB passes both ranks 4/28 time and 1/28 memory; optimized 676 KB uses time only,4/28. Java has 9 exact-version rival submissions; third #10561262 (0.546 s /19308 KB) gives limits 0.62790 s /22204.20 KB. Both Java sources pass both limits, not merely a top 10 shortcut.

Rust has zero current-version rivals but two eligible older same-family submissions (Rust 1.45 and 1.58). Recorded compiler fallback gives ordinary ranks 1/3; teaching 5644 KB passes both metrics, optimized 800 KB compares time alone. Rust is numerically qualified and is not a pending star target.

Go and Python have no eligible rival even after same-family compiler fallback, so their numerical ratings remain unknown. Go’s unchanged optimized source and Python’s unchanged teaching source are individually reviewed against the exact Accepted teaching C++ reference in the private ledger. The teaching Python source uses the same suffix-order algorithm within the stated limits; its valid Accepted is not replaced by the changed packed revision. This is qualitative coverage, not an invented numerical first place. The existing Go/Python asterisks are retained under the unknown-rating rule.

Two additional style fixes add only English comments to optimized C++ and Python, explaining packed indices, LCP sweeps, zero padding and differing-bit extraction. The non-comment C++ tokens and Python AST are unchanged, but the final bytes still need their own Accepted. Their table pairs #11322344 (0.062 s /676 KB) and #11319668 (0.328 s /12324 KB) belong to the preceding comment-free source snapshots and remain historical. The eight other sources and all paired table measurements are unchanged; no new performance measurement is claimed.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|---|
| [1713_strings.cpp](1713_strings.cpp) | G++ 13.2 x64 | strings | O(L log L · ℓ) | AC | 0.062 s | 1908 KB | 11321951 |
| [1713_strings.go](1713_strings.go) | Go 1.14 x64 | strings | O(L log L · ℓ) | AC | 0.14 s | 10568 KB | 11322285 |
| [1713_strings.java](1713_strings.java) | Java 1.8 | strings | O(L log L · ℓ) | AC | 0.296 s | 20308 KB | 11322286 |
| [1713_strings.py](1713_strings.py) | Python 3.12 x64 | strings | O(L log L · ℓ) | AC | 0.546 s | 20160 KB | 11321948 |
| [1713_strings.rs](1713_strings.rs) | Rust 1.75 x64 | strings | O(L log L · ℓ) | AC | 0.078 s | 5644 KB | 11321950 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|---|
| [1713_strings_optimized.go](1713_strings_optimized.go) \* | Go 1.14 x64 | strings | O(L log L · ℓ) | AC | 0.078 s | 1728 KB | 11317316 |
| [1713_strings_optimized.rs](1713_strings_optimized.rs) | Rust 1.75 x64 | strings | O(L log L · ℓ) | AC | 0.046 s | 800 KB | 11317319 |
| [1713_strings_optimized.java](1713_strings_optimized.java) | Java 1.8 | strings | O(L log L · ℓ) | AC | 0.281 s | 2000 KB | 11317320 |
| [1713_strings_optimized.py](1713_strings_optimized.py) \* | Python 3.12 x64 | strings | O(L log L · ℓ) | AC | 0.359 s | 12368 KB | 11333528 |
| [1713_strings_optimized.cpp](1713_strings_optimized.cpp) | G++ 13.2 x64 | strings | O(L log L · ℓ) | AC | 0.062 s | 680 KB | 11333985 |

\* Accepted; Go and Python have no eligible rival submissions to establish a numerical target. Their source-bound qualitative approvals are recorded separately; the existing markers are retained.
