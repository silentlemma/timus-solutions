# 1889. Airport Announcements

[Timus 1889](https://acm.timus.ru/problem.aspx?space=1&num=1889) · difficulty 308 · bruteforce

Original problem by Denis Dublennykh, from the NEERC 2011 Eastern Subregional Contest.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

**Current source verification.** The current solution tables below now use source-verified Accepted receipts for the revised files. Earlier review notes mentioning pending submissions or historical table pairs describe the checkpoint before resubmission; those pending-Accepted statements are superseded by this verification. Time and memory in each current row come from its single listed submission. Separate simple versions are retained for clarity and are not optimization targets.

## Task

Igor heard n phrases of an announcement and knows the language of some
of them; the others are "unknown". The announcement was read in several
languages, each at most once and with the same number of phrases in
each. In how many languages could it have been read? List every
possibility in increasing order, or print "Igor is wrong." if there is
none.

Time limit: 1 second. Memory limit: 64 MB. The phrases are in chronological order; each language occupies one consecutive block, and all blocks have the same positive length.

## Input

The first line contains integer n (2 ≤ n ≤ 1000). Each of the next n lines contains a language name of 4–20 lowercase Latin letters, or the reserved token "unknown". At least one phrase has a known language.

## Output

All possible numbers of languages in increasing order, or
"Igor is wrong.".

## Checking

Repository tests compare the output tokens exactly; whitespace between tokens is insignificant.

## Examples

### Example 1

Input:

```
8
unknown
unknown
sami
unknown
unknown
unknown
unknown
unknown
```

Output:

```
1 2 4 8
```

### Example 2

Input:

```
6
sami
unknown
tamil
unknown
sami
unknown
```

Output:

```
Igor is wrong.
```

### Example 3

Input:

```
4
tamil
unknown
tamil
tamil
```

Output:

```
1
```

## Solution

For a candidate language count k, k must divide n. Consecutive blocks then have length n/k. Every block must contain at most one distinct known language, and one known language must not occur in two blocks. These conditions are necessary. They are sufficient because a block without known phrases can receive a fresh language unused by every other block. There are more than 1000 possible four-letter names, so the name constraints leave enough choices. Test divisors in increasing order.

In the first own example there is only one known phrase, so every divisor of 8 works: 1, 2, 4, 8. In the second, one known language reappears after a different one, which no consecutive block assignment permits. In the third, the repeated name spans the announcement, forcing one language. Keep the exact failure sentence and its period.

Let I be the input byte count and d(n) the divisor count; name length is bounded by 20. The basic implementations test all k from 1 to n and scan the phrases for divisors only. C++ uses an ordered set: O(I + n d(n) log n) time. Go, Java, Python and Rust use hash sets/maps: expected O(I + n d(n)), with no constant-time worst-case hashing claim. All store O(n) phrases and working sets. Python additionally retains full text tokens and slices; Rust retains the full input String. Their total space is O(I+n). A conservative total bound including library input/token buffers for C++/Go/Java is also O(I+n); their algorithmic data alone is O(n).

Verification uses an independent pairwise condition: equal known names must have equal block indices, unequal names must have different block indices. For every small announcement over two known names and unknowns, a separate exhaustive assignment of the unknown languages validates this oracle by inspecting maximal equal-language runs. Boundary tests cover 20-letter names, maximum n, repeated languages separated by unknowns, colliding hashes, input-buffer boundaries and decimal leading zeros.

## Optimized solutions

Java interns each known name to a positive integer ID, reserving zero for unknown. The same divisor/block test uses a generation-stamped array instead of constructing string sets for every divisor. IDs and generations are at most n, so int is sufficient. The input buffer is 256 bytes; valid names fit the initial 32-byte word buffer. Expected time O(I + n d(n)), space O(n) for bounded names and output. Accepted #11325437 is 0.109 s / 708 KB versus the unchanged simple #11291124 at 0.125 s / 684 KB: a lower observed time with slightly more memory, not proof of a stable causal speedup from one run.

Go ignores unknown phrases when forming consecutive known-language groups and records each name's first/last original index. A name recurring after another known name is impossible for every k. Otherwise each group must fit one block and consecutive distinct groups must occupy different blocks; block indices are nondecreasing, so adjacent inequality suffices. Unknown-only gaps may receive fresh names. With G groups, expected construction is O(I+n), divisor checks O(n+G d(n)); linear probing can make construction O(n²) in the worst case. The exact 20-byte zero-padded names distinguish collisions and prefixes. Fixed storage holds 1000 groups and 2048 table slots, so probing always finds an empty slot. Indices and IDs fit uint16. Input uses 64 bytes, output starts with 128 bytes and uses append; checking every n ≤ 1000 bounds the complete divisor-list output, including newline, by 96 bytes. Four decimal digits suffice. The accepted compact #11311147 is 0.031 s / 792 KB; the former basic #11291120 is 0.031 s / 1236 KB: tied displayed time, lower memory.

Rust's distinct tree version interns borrowed names in BTreeMap, enumerates divisor pairs up to sqrt(n), sorts them, and validates blocks with integer epoch marks. Time O(I + n log n + n d(n)); divisor enumeration/sorting is absorbed by this bound. It retains the complete input plus O(n) IDs/tree/marks and divisors, giving O(I+n) total space. Native I/O uses a 4096-byte read block and an 8192-byte write buffer; reading in blocks does not make the retained input constant-space. The no_main entry flushes output before returning through the C runtime. Accepted #11329230 is 0.015 s / 136 KB versus simple #11325666 at 0.046 s / 448 KB; both metrics come from their respective single Accepted runs.

Only the existing C++ and Python basic sources already cover the fast requirement. Basic Java and Rust fail the current time criterion and remain as teaching versions beside their qualifying optimized sources. Go's compact source qualifies; the modified basic parser separately awaits fresh Accepted. Do not duplicate basic files just to add an optimized suffix.

## Language notes

The [shared rating policy](../../RATING_CRITERIA.md) applies to all families. With our memory strictly below 1024 KB, compare time only; otherwise compare both metrics. Exclude foreign times below 0.015 s before counting rivals. Exact-compiler groups of 1–10 use the selected rival and the larger of 15% time allowance or one displayed clock tick; an old-version fallback is explicit when needed. There is no separate first-place requirement or 30% improvement waiver.

The saved caches have 31 eligible current C++ rivals after excluding 33 sub-0.015 s records: our time place is 1/32. Java has 21: compact time 6/22 passes top ten, basic 11/22 fails. Python has 11 current-family rivals, including three exact CPython 3.12: the third, #11167434 at 0.078 s / 924 KB, permits 0.093 s; our 0.078 s / 528 KB passes time only. This exact small-group comparison replaces ordinary rank. Rust has one exact rival #10836299 at 0.015 s / 404 KB: the allowed time is 0.031 s, so compact 0.015 passes and basic 0.046 fails. Both use less than 1024 KB, so memory is not tested.

Go has one exact rival #10234375 at 0.031 s / 1524 KB: time limit 0.046 s and, when applicable, memory limit 1752.60 KB. The compact source passes time only; the old basic metrics also met both limits. The basic Go parser now reads the count as text and uses strconv.Atoi for decimal conversion. The table's #11291120, 0.031 s / 1236 KB, is historical evidence for the previous bytes, not Accepted evidence for this revision. Its simple block algorithm and comments are preserved; the new bytes need their own Accepted. All other listed sources remain unchanged.

These are saved comparison snapshots, not newly fetched live positions; the C++/Go/Python/Rust caches were fetched on 4 November 2026 and Java on 18 November. Ties share a place. There is no submission-ID or date cutoff. Unstarred teaching Java/Rust rows do not claim fast qualification.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1889_bruteforce.cpp](1889_bruteforce.cpp) | G++ 13.2 x64 | bruteforce | O(I + n d(n) log n) time; O(I + n) total space | AC | 0.001 s | 512 KB | 11325660 |
| [1889_bruteforce.go](1889_bruteforce.go) | Go 1.14 x64 | bruteforce | O(I + n d(n)) expected time; O(I + n) total space | AC | 0.015 s | 1228 KB | 11333287 |
| [1889_bruteforce.java](1889_bruteforce.java) | Java 1.8 | bruteforce | O(I + n d(n)) expected time; O(I + n) total space | AC | 0.125 s | 684 KB | 11291124 |
| [1889_bruteforce.py](1889_bruteforce.py) | Python 3.12 x64 | bruteforce | O(I + n d(n)) expected time; O(I + n) total space | AC | 0.078 s | 528 KB | 11325663 |
| [1889_bruteforce.rs](1889_bruteforce.rs) | Rust 1.75 x64 | bruteforce | O(I + n d(n)) expected time; O(I + n) total space | AC | 0.046 s | 448 KB | 11325666 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1889_bruteforce_optimized.go](1889_bruteforce_optimized.go) | Go 1.14 x64 | bruteforce | O(I + n^2 + G d(n)) worst time; O(maxPhrases + tableSize) words | AC | 0.031 s | 792 KB | 11311147 |
| [1889_bruteforce_optimized.java](1889_bruteforce_optimized.java) | Java 1.8 | bruteforce | O(I + n d(n)) expected time; O(n) space | AC | 0.109 s | 708 KB | 11325437 |
| [1889_trees_parsing_optimized.rs](1889_trees_parsing_optimized.rs) | Rust 1.75 x64 | trees, parsing | O(I + n log n + n d(n)) time; O(I + n) total space | AC | 0.015 s | 136 KB | 11329230 |
