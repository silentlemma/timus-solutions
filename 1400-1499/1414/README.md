# 1414. Astronomical Database

[Timus 1414](https://acm.timus.ru/problem.aspx?space=1&num=1414) · difficulty 430 · sorting, binary_search

Original problem by Pavel Egorov, from the Ural State University Championship, October 29, 2005.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

A database of star names starts with the single name "sun". Up to 10 000
operations follow, one per line: "+name" adds a name (it may be added
again later), "?prefix" asks for the names that start with the prefix.
Arguments are 1 to 20 lowercase Latin letters or digits. For each query
print the prefix and then the matching names in dictionary order,
without repeats, each indented by two spaces, at most the first 20.

Time limit: 2 seconds. Memory limit: 64 MB.

## Input

The operations.

## Output

The answers to the queries.

## Checking

Tests use exact comparison after removing only trailing whitespace from the complete output. Prefix lines, lexicographic order, two literal indentation spaces and all interior line breaks remain significant; extra answers or tokens fail.

## Examples

### Example 1

Input:

```
?e
+earth
+egg
?e
+eagle
+earth
?ea
```

Output:

```
e
e
  earth
  egg
ea
  eagle
  earth
```

## Solution

Keep the names in an ordered set. The names with a given prefix form a
contiguous run in dictionary order that starts where the prefix itself
would be inserted, so each query finds that place by binary search and
walks forward until a name no longer has the prefix or 20 names are
printed. C++, Java and Rust use their tree sets; Go and Python keep a
sorted array and insert into it, which moves at most 10 000 references
per addition. `O(Q log Q)` with tree sets.

Pitfalls:

- "sun" is in the base from the start (test 02);
- repeated additions must not repeat in the answer (test 03);
- only the first 20 names are printed (test 04);
- names contain digits, which sort before letters (test 12);
- use two literal indentation spaces, as in the repository examples; dots were only original-statement notation.

## Optimized solutions

The C++ revision keeps std::set, lower_bound and the twenty-name cap. It reads tokens and emits query text through fixed 16 KB buffers instead of calling C stdio for each name. Query indentation and lexicographic order are unchanged; no cumulative output string is retained.

Exact-source Accepted (G++ 13.2 x64, #11326651: 0.015 s / 900 KB); teaching base `1414_sorting.cpp`: 0.031 s / 5748 KB. The previous optimized measurement was 0.125 s / 924 KB. In the saved 20 November 2026 comparison, time place is 1/58, memory place 2/58; below 1 MiB the policy evaluates the time rank only.

The new C++ and Rust versions retain ordered sets and lower-bound prefix queries; the output cap stays twenty distinct names in dictionary order. They emit bounded output rather than retaining all query answers. Current C++ accumulates bounded 16 KiB chunks and flushes them with fwrite, rather than issuing C stdio calls per line. Rust pads each name to twenty bytes with zeros and stores these fixed arrays directly in BTreeSet: zero sorts before every valid digit or letter, preserving ordinary string order and proper-prefix order. Prefix matching compares only the given prefix length. One complete answer occupies at most 21+20·23=481 bytes, within its 512-byte buffer. Thus storage depends on the names, not cumulative output. The original String/set versions remain; Go/Python reuse qualifying bases and Java uses its separate buffered-output source.

The accepted Rust 1.75 x64 run takes 0.062 s versus 0.031 s for the base and uses 292 KB versus 6144 KB.

The current fast set reuses simple Go and Python and selects optimized C++ and Java. Simple Java remains a teaching version rather than a separate optimization target: it fails memory rank 13/21, while optimized Java passes time 1/21 and memory 2/21. Python passes both sparse limits and its stale simple-row star is removed. Rust has no eligible peer ranking; its optimized star indicates unknown numeric qualification, not measured failure. Paired historical measurements stay in their tables.

Write each prefix query and its matches as they arrive through a buffered writer, instead of keeping the full output in memory. Accepted submission 11324233 took 0.125 s and used 2 896 KB. The simple version took 0.156 s and used 24264 KB.

## Language notes

Let U be distinct stored names, M≤20 their maximum length, I input bytes and B cumulative output bytes. Simple C++/Java retain O(U·M+B); simple Go streams buffered output and uses O(U·M); Python/simple Rust retain input plus answers, O(I+U·M+B). Optimized C++/Rust/Java bound input/output buffering, retaining O(U·M) names. Rust uses twenty-byte zero-padded names and at most 481 bytes per query in its 512-byte answer buffer. C++ uses separate fixed 16 KiB fread/fwrite buffers, not per-line stdio. With bounded M and twenty results, ordered sets take O(Q log(U+1)+B) total time; Go/Python array insertions can take O(Q·U+B), hence O(Q²+B) worst case.

Under shared [criteria](../../RATING_CRITERIA.md), memory is ignored only strictly below 1024 KB. Cached C++ optimized time 1/58 passes. Go has two exact rivals with limits 0.39445 s / 7429 KB; Python has seven with third-reference limits 0.79005 s / 51938.60 KB; both simple sources pass. Java optimized passes both ranks 1/21 and 2/21. Exclude rival times below 0.015 s and floor only our time; an older comparison is not current qualification.

Rust numeric ranking is unknown. The earlier model-assisted batch review covers simple `1414_sorting.rs`, not `1414_sorting_optimized.rs`.

## Solutions

The earlier qualitative approval of `1414_sorting.rs` has been individually revalidated against `1414_sorting_optimized.cpp` under the current documented constraints and checking rule. Both Accepted source hashes are unchanged, and the current repository suites passed for the candidate and reference. The renewed statement binding is recorded in the private review ledger. This is qualitative evidence for that source, not a numerical rank or approval of every distinct implementation.

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1414_sorting.cpp](1414_sorting.cpp) | G++ 13.2 x64 | sorting | O(Q log Q) | AC | 0.031 s | 5748 KB | 11286098 |
| [1414_sorting.go](1414_sorting.go) | Go 1.14 x64 | sorting | O(Q^2) | AC | 0.031 s | 1868 KB | 11286100 |
| [1414_sorting.java](1414_sorting.java) | Java 1.8 | sorting | O(Q log Q) | AC | 0.156 s | 24264 KB | 11286104 |
| [1414_sorting.py](1414_sorting.py) | Python 3.12 x64 | sorting | O(Q^2) | AC | 0.156 s | 19372 KB | 11286103 |
| [1414_sorting.rs](1414_sorting.rs) | Rust 1.75 x64 | sorting | O(Q log Q) | AC | 0.031 s | 6144 KB | 11286105 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1414_sorting_optimized.cpp](1414_sorting_optimized.cpp) | G++ 13.2 x64 | sorting | O(Q log Q + output) | AC | 0.015 s | 900 KB | 11326651 |
| [1414_sorting_optimized.rs](1414_sorting_optimized.rs) \* | Rust 1.75 x64 | sorting | O(Q log Q + output) | AC | 0.062 s | 292 KB | 11314990 |
| [1414_sorting_optimized.java](1414_sorting_optimized.java) | Java 1.8 | sorting | O(Q log Q) | AC | 0.125 s | 2 896 KB | 11324233 |

\* Accepted; optimized Rust has no eligible peer ranking.
