# 1880. Numbers in All Three Lists

[Timus 1880](https://acm.timus.ru/problem.aspx?space=1&num=1880) · difficulty 30 · two_pointers, hashing

Original problem by Denis Mukhametianov, from the Ural Regional Team Programming Contest 2011.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

**Current source-matched Accepted.** `1880_hashing_optimized.py` — #11335167, 0.078 s / 1376 KB. Every listed receipt matches the current source bytes. Tables use each submission’s paired time and memory. Historical comparisons below describe their own earlier sources; readable teaching versions remain.

**Current rating check (saved cohorts).** All five available families have source-verified qualifying coverage: C++, Go, Java, Python and Rust. Memory below 1024 KB is ignored; at or above 1024 KB both time and memory are checked. Meaningful simple versions remain even where another implementation supplies fast coverage. Historical comparisons describe their own sources and paired measurements.

## Task

Each of the three players of a team has a list of "own" numbers. A
number is the team's own if it is in all three lists. How many such
numbers are there?

Time limit: 0.5 seconds. Memory limit: 64 MB.

## Input

Three blocks, each occupying two lines: an integer length n (1 ≤ n ≤ 4000), followed by exactly n distinct positive integers no greater than 10⁹ in strictly increasing order. The three lengths may differ.

## Output

The number of numbers in all three lists.

## Checking

The manifest uses tokens: the runner compares whitespace-separated token
sequences literally. Output one integer count; surrounding whitespace is
allowed, but extra tokens or a different spelling of the expected token are
rejected. Fixed cases use the stored `.out` files; generated cases obtain
their expected output from `1880_two_pointers.cpp`, which advances the
smallest heads of the three sorted lists. The independent binary-search
checks described below are separate validation, not the manifest reference.

## Examples

### Example 1

Input:

```
5
2 5 8 17 30
5
1 2 8 20 30
5
2 3 8 17 25
```

Output:

```
2
```

## Solution

The basic C++, Go, Java and Rust programs store all three sorted lists and walk them with three pointers. If the current values are equal, count one. Advance every pointer at the minimum current value; stop when any list ends. A smaller current value cannot occur later in a list already beyond it, while an equal triple must be counted once. Every iteration advances at least one pointer, so the total pointer work is linear in the sum of the lengths.

Let N = n₁ + n₂ + n₃ and I be the input byte count. The pointer programs take O(I + N) time. Their three arrays use O(N) space; basic Rust also retains the whole input String, giving O(I + N) space. C++/Go/Java use library input readers; O(I + N) is a conservative total storage bound including input/token buffers.

Basic Python reads and splits the whole input, builds each of the three sets, and intersects them. Its time is expected O(I + N), not a worst-case hash-table guarantee; storage is O(I + N) for all split tokens and live sets. It still reads all three lists when an earlier intersection is empty.

In our example only 2 and 8 occur in all three lists. The numbers 17 and 30 each occur in two lists and must not count. After a match all three pointers advance; otherwise all pointers at the minimum advance. Unequal lengths and an immediately exhausted singleton are valid.

Independent checks enumerate every ordered triple of nonempty subsets of {1,2,3,4,5}, then cover random lists, maximum lengths, 10⁹, EOF/CRLF and input-buffer boundaries. Expected counts come from binary searches rather than another intersection implementation.

## Optimized solutions

C++ and Rust keep the first list and intersect its live prefix with each following list while reading that list. A scan pointer skips stored values smaller than the next input value; a match is copied into the retained prefix. The write position never exceeds the scan position, so it cannot overwrite unread candidates. Both programs consume both remaining lists completely, even when the intersection is empty.

C++ uses getchar and a fixed array of 4000 int values: its allocation is always 16000 bytes, not an allocation that shrinks with the intersection. Rust allocates n₁ u32 values and uses a 1024-byte input buffer. Its allocation remains n₁ even when the live prefix shrinks. Both take O(I + N) time; storage is O(4000) for the fixed C++ capacity and O(n₁ + 1024) for Rust.

Optimized Python builds the first set and calls intersection_update with islice iterators. The intersection with the second list may stop after finding all candidates: the explicit drain of the second iterator is necessary before reading the third length. If no candidate remains, the third list is not logically parsed; the 8192-byte reader may already have prefetched some of its bytes. The intersection with the third list may also finish early because no later input field is needed. Direct os.write outputs the count before os._exit(0), so no buffered print needs flushing.

For ordinary bounded decimal tokens, Python's expected time is O(I + N) as an upper bound, with O(n₁ + B + T) storage, B = 8192 and T the maximum token length carried between reads. This is not a worst-case hashing guarantee. Arbitrarily extended numeric spellings can make repeated tail concatenation cost more than linear; the linear bound assumes bounded token length. The buffer, carried token and first set remain live independently of how few values are finally retained.

Recorded exact-source pairs stay separate: C++ basic 0.015 s / 240 KB and compact 0.015 s / 108 KB; Rust basic 0.046 s / 500 KB and compact 0.031 s / 228 KB. Thus only C++ has equal displayed times. A one-tick difference is a recorded result, not proof of a stable causal speedup.

**Historical measurements.** Python #11327481 is 0.078 s / 1164 KB, versus basic #11291026 at 0.078 s / 1860 KB. Earlier optimized #11301859 at 0.093 s / 1400 KB is a separate historical pair, not this source's measurement.

## Language notes

C++/Go/Java/Rust basic versions use sorted pointers; Python uses sets. Go uses bufio with fmt.Fscan; Java uses BufferedReader with StreamTokenizer, not Scanner. Values through 10⁹ fit the stored 32-bit integers and are exactly represented by StreamTokenizer's numeric double before conversion. The answer is at most 4000. Readable versions remain alongside distinct compact implementations; no duplicate optimized files are needed for basic ports that already qualify.

The [shared policy](../../RATING_CRITERIA.md) applies to every family, without a separate first-place target. Strictly below 1024 KB only time counts; at or above it both metrics count. It excludes rivals faster than 0.015 s, uses the exact-compiler sparse override with at least one displayed tick where applicable, and records any old-compiler fallback explicitly.

**Historical measurements.** In the saved snapshots, C++ has 442 previous rivals: both versions have time rank 1/443 and qualify below 1024 KB. Java has 577 rivals and time rank 2/578 at 536 KB. Go has five exact-version rivals: third reference #9064507 at 0.109 s / 2892 KB gives limits 0.12535 s / 3325.80 KB; our 0.046 s / 1364 KB meets both. Rust has three exact-version rivals: third #11255298 at 0.031 s / 860 KB permits 0.046 s, so both Rust versions pass on time alone.

**Historical measurements.** Python has 444 exact CPython rivals among 498 previous-family rivals. Compact Python has time rank 4/499 and memory rank 3/499, meeting both requirements at 1164 KB. Basic Python has the same time rank but memory rank 250/499 and remains a teaching version. The unstarred compact row is correct. These are cached comparisons, not freshly downloaded rankings; every Accepted ID retains its own time/memory pair.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|------------|
| [1880_hashing.py](1880_hashing.py) | Python 3.12 x64 | hashing | O(I + N) expected time; O(I + N) space | AC | 0.078 s | 1860 KB | 11291026 |
| [1880_two_pointers.cpp](1880_two_pointers.cpp) | G++ 13.2 x64 | two_pointers | O(I + N) time; O(I + N) total space | AC | 0.015 s | 240 KB | 11303522 |
| [1880_two_pointers.go](1880_two_pointers.go) | Go 1.14 x64 | two_pointers | O(I + N) time; O(I + N) total space | AC | 0.046 s | 1364 KB | 11291024 |
| [1880_two_pointers.java](1880_two_pointers.java) | Java 1.8 | two_pointers | O(I + N) time; O(I + N) total space | AC | 0.093 s | 536 KB | 11303524 |
| [1880_two_pointers.rs](1880_two_pointers.rs) | Rust 1.75 x64 | two_pointers | O(I + N) time; O(I + N) total space | AC | 0.046 s | 500 KB | 11303525 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|------------|
| [1880_two_pointers_optimized.cpp](1880_two_pointers_optimized.cpp) | G++ 13.2 x64 | two_pointers | O(I + N) time; O(4000) space | AC | 0.015 s | 108 KB | 11303644 |
| [1880_two_pointers_optimized.rs](1880_two_pointers_optimized.rs) | Rust 1.75 x64 | two_pointers | O(I + N) time; O(n1 + 1024) space | AC | 0.031 s | 228 KB | 11303645 |
| [1880_hashing_optimized.py](1880_hashing_optimized.py) | Python 3.12 x64 | hashing | O(I + N) expected time for bounded tokens; O(n1 + B + T) space | AC | 0.078 s | 1376 KB | 11335167 |
