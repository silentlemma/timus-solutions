# 1922. Teams That Block Every Single Addition

[Timus 1922](https://acm.timus.ru/problem.aspx?space=1&num=1922) · difficulty 322 · sorting

Original problem by Grigoriy Nazarov, from Ural Regional Team Programming Contest 2012.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

**Current source verification.** The current solution tables below now use source-verified Accepted receipts for the revised files. Earlier review notes mentioning pending submissions or historical table pairs describe the checkpoint before resubmission; those pending-Accepted statements are superseded by this verification. Time and memory in each current row come from its single listed submission. Separate simple versions are retained for clarity and are not optimization targets.

## Task

There are n participants. Participant i accepts a team only if its total
size is at least aᵢ, including that participant. A nonempty team is
effective when every member accepts its size. An effective team is reliable
when adding any one outsider makes it ineffective. An effective team
containing everyone is also reliable. Enumerate all distinct reliable teams.
An empty team is never an answer. Limits: 1 second, 64 MB.

## Input

The first line contains n, 1≤n≤1000. The next n lines contain aᵢ,
1≤aᵢ≤1000. A threshold may exceed n. Original indices are 1 through n.
n and all thresholds are integers.

## Output

Print the number k of reliable teams. In each of the following k lines,
print a team size followed by the original indices of its members.
Teams and members may appear in any order. If none exist, print `0`
without a team description.

## Checking

A custom checker verifies nonempty distinct members, index bounds,
effectiveness, failure of every one-member addition, no repeated teams,
and completeness of the collection. Team order and member order are ignored;
the output need not match one canonical description.

## Examples

```
7
6
1
3
6
3
5
9
```

```
3
6 6 5 4 3 2 1
1 2
3 5 2 3
```

## Solution

Consider an effective team S of size s. Every old member has aᵢ≤s,
so the larger size s+1 cannot violate an old member's requirement.
Adding outsider j therefore succeeds exactly when aⱼ≤s+1.
Reliability is equivalent to every outsider having threshold greater than s+1.

Consequently every participant with aᵢ≤s must belong to S. A participant
with aᵢ=s+1 cannot be inside, because the team would be ineffective,
and cannot remain outside, because adding that participant would work.
Thus at most one reliable team has any given size: precisely the set
of participants whose thresholds are at most s, provided its size is s
and nobody has threshold s+1.

Sort pairs (threshold, original index). For each s=1..n, test:

```text
largest threshold in the first s pairs ≤ s;
and either s=n or the next threshold > s+1.
```

If both hold, output those first s original indices. The first condition
makes the prefix effective. The second blocks every outsider. Conversely,
the preceding argument forces every reliable team to be exactly such a
prefix, so none are missed or duplicated. Equal thresholds cannot be split
across a valid boundary, so their sorting order does not create extra teams.

For s=n, only effectiveness remains to be checked. A complete team is
not automatically effective when some thresholds exceed n.

Reliability is about adding one participant, not about being maximal among
all effective supersets. With thresholds 1,3,3, both the singleton and the
three-member team are reliable: neither threshold-3 outsider can join the
singleton alone, though both could join together.

Let R be the total number of member indices printed. Sorting and listing
take O(n log n+R) time and O(n+R) space in these buffered implementations.
The output can be quadratic: thresholds 2,2,4,4,…,1000,1000 produce
500 teams with 250,500 member indices. Listing them requires that work.

The outside comparison is strictly greater than s+1, not merely greater
than s. Inside thresholds may equal s. Exclude the empty team, allow zero
answers and preserve one-based input indices. Duplicates are distinct
participants, but do not create alternative reliable subsets of one size.
Do not replace the single-addition definition with global maximality,
or omit the output term R from complexity.

## Optimized solutions

`1922_sorting_optimized.java`. Keep reliable teams as qualifying sorted prefixes: the last member threshold is at most size, and the next outsider threshold, if any, must exceed size+1. Pack each threshold and original ID in one long and store only the qualifying prefix lengths. Emit members from the sorted order when needed instead of copying every prefix and keeping the complete output. Let Z be the number of emitted member IDs and S(N) the primitive-sort cost: total time O(L+N+S(N)+Z), usually O(N log N+Z), with O(N) storage even if Z is quadratic. The zero-team case emits only zero. Sorting ties still follow original IDs; any team/member order is valid.

Compared with `1922_sorting.java`: time 0.109 s → 0.125 s; memory 9 504 KB → 512 KB.

The C++, Go and Rust variants pack each threshold and original index into one integer. The index occupies the low ten bits, so sorting the packed integers sorts by threshold first. The boundary test stays the same. Store only the sizes of reliable teams, then print each sorted prefix directly. For R printed indices, time is O(L+n log n+R). Total space is O(n) for C++, O(n+B) for Go and O(L+n) for Rust, which still retains the full input String.

The C++ revision keeps the same packed sort and qualifying-prefix test, with 16 KB input/output buffers. Its exact-source Accepted is 0.015 s / 152 KB; the teaching base is 0.015 s / 1452 KB. The earlier C++ discussion used the 20 November 2026 snapshot; the current saved comparison appears below.

Java and Python fast coverage comes from their DISTINCT optimized files, not these simple sources. Their historical simple-source times pass, but memory fails the current criterion. The readable implementations and copied-team teaching algorithm remain available. Each of the five families has a separately qualifying optimized version; no improvement percentage substitutes for the shared criteria.

### Accepted source update

The entries below use the shared [rating criteria](../../RATING_CRITERIA.md) and exact-source Accepted evidence. Earlier performance discussions describe historical runs and snapshots, not a separate current admission rule. Meaningful simple versions and earlier distinct implementations remain available.

`1922_sorting_optimized.py` reads ALL n participants through 4096-byte `os.read` blocks, carrying a partial token across reads, then sorts ALL (threshold, original index) pairs. It stores only qualifying prefix lengths and one list of index strings. Output team rows are generated one at a time; it neither sorts a selected subset of participants nor reads later input team records. The two boundary tests are unchanged. Before `os._exit(0)`, stdout and stderr are explicitly flushed; shutdown changes, not the mathematics. With bounded-width input numbers, time is O(L+n log n+R), working space O(n+B), B longest partial token; a temporary row is O(n), not the whole quadratic output.

Accepted #11328776 (Python 3.12 x 64): **0.078 s / 1788 KB**. Archived comparison: `1922_sorting.py` (Python 3.12 x 64) — 0.093 s / 7584 KB (#11325598).

## Language notes

The simple implementations store copied member lists with total R indices; Java/Python/Rust also accumulate full output text. Their space is O(n+R), plus O(L) for Python/Rust whole input and O(B) for revised Go numeric tokens. Optimized C++/Go use O(n) arrays and bounded output; Go additionally holds its longest Scanner token B. Optimized Rust still retains the whole input String, so total O(L+n), despite streaming output. Optimized Python retains n sorted pairs/index strings and one row; its block reader uses O(B) partial-token storage. Here L is input bytes, B longest numeric token, R emitted member IDs. Time includes O(L) reading for the original bounded-width numbers. Java primitive sort cost is S(n); its optimized row keeps that explicit rather than claiming an unconditional library-sort bound.

C++/Go/Rust packed IDs are one-based and occupy ten bits: 1..1000<1024, and the largest packed key is 1025000<2²⁰. Java instead packs the zero-based ID into the LOW 32 bits of a long and threshold into the high 32; unsigned shift recovers threshold, casting to int and adding one recovers ID. Its input/output buffers are 1024 bytes and digit scratch 20. C++ uses 16384-byte buffers, Go a reusable eight-byte numeric field, and Rust BufWriter streams rows. Prefix lengths alone are retained. Both Python and Rust simple sources keep full input; their alternatives differ on that point. All output-heavy cases must flush the entire collection.

The revised simple Go reads numeric text and strconv.Atoi in decimal, fixing integer fmt.Fscan's octal interpretation of leading zeros. Its sorted participant records, copied team lists and simple algorithm are preserved. #11291507 remains a HISTORICAL Accepted pair; the new bytes await fresh Accepted. The other nine judged sources and all compiler/ID/time/memory pairs are unchanged. All simple files are teaching versions; fast coverage uses the separate optimized files.

The [shared criteria](../../RATING_CRITERIA.md) use top ten or top 15% for all families, except 1–10 exact-compiler peers replace ranks with a selected reference and judge-tick allowance. Foreign sub-0.015 s entries are excluded, not rounded up. Own memory strictly below 1024 KB means time only. There is no first-place language target,30% waiver or automatic empty-sample admission. The following complete saved cohorts are not live positions.

C++ has 33 current rivals after 10 low-time exclusions: optimized time 1/34 passes time only; simple memory 25/34 fails. Java has 17: optimized time 4/18 passes top ten only, memory 512 KB excluded; simple time 1/18 passes but memory 15/18 fails. Go has ONE exact 1.14 #10234321 at 0.171 s/3212 KB: time limit 0.19665 s and memory 3693.80 KB when applicable. Optimized 0.031 s/932 KB passes time only; historical simple 0.062 s/5648 KB fails memory. Python has FOUR exact CPython 3.12 peers among 12 current family entries (eight are PyPy). Selected THIRD #11172060 at 0.375 s/2652 KB gives 0.43125 s/3049.80 KB. Optimized 0.078 s/1788 KB passes BOTH; simple 0.093 s/7584 KB fails memory despite descriptive memory rank 8/13. Rust has ONE exact 1.75 #10564507 at 0.031 s/280 KB: time limit 0.046 s, memory 322 KB when applicable. Optimized 0.015 s/216 KB passes time only; base 0.015 s/4040 KB fails memory. Descriptive small-cohort ranks do not replace exact-reference tests.

The own example has reliable sizes 1,3,6, with member sets {2}, {2,3,5} and {1,2,3,4,5,6}. Its deliberately reordered output is valid. Full size 7 is ineffective because threshold 9 exceeds 7. Independent tests enumerate literal subsets and try every single outsider on small inputs; large inputs use original-index forced-membership constraints, without sorting or the checker's frequency table. The checker parses integers, so numeric leading zeros/plus signs are accepted, but decimal spellings are not. It derives completeness from the input and does not use the supplied reference file.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1922_sorting.cpp](1922_sorting.cpp) | G++ 13.2 x64 | sorting | O(L+n log n+R) time; O(n+R) space | AC | 0.015 s | 1452 KB | 11291505 |
| [1922_sorting.go](1922_sorting.go) | Go 1.14 x64 | sorting | O(L+n log n+R) time; O(n+R+B) space | AC | 0.046 s | 5828 KB | 11333267 |
| [1922_sorting.java](1922_sorting.java) | Java 1.8 | sorting | O(L+n log n+R) time; O(n+R) space | AC | 0.109 s | 9504 KB | 11325561 |
| [1922_sorting.py](1922_sorting.py) | Python 3.12 x64 | sorting | O(L+n log n+R) time; O(L+n+R) space | AC | 0.093 s | 7584 KB | 11325598 |
| [1922_sorting.rs](1922_sorting.rs) | Rust 1.75 x64 | sorting | O(L+n log n+R) time; O(L+n+R) space | AC | 0.015 s | 4040 KB | 11291512 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1922_sorting_optimized.cpp](1922_sorting_optimized.cpp) | G++ 13.2 x64 | sorting | O(L+n log n+R) time; O(n) space | AC | 0.015 s | 152 KB | 11326637 |
| [1922_sorting_optimized.go](1922_sorting_optimized.go) | Go 1.14 x64 | sorting | O(L+n log n+R) time; O(n+B) space | AC | 0.031 s | 932 KB | 11310396 |
| [1922_sorting_optimized.rs](1922_sorting_optimized.rs) | Rust 1.75 x64 | sorting | O(L+n log n+R) time; O(L+n) space | AC | 0.015 s | 216 KB | 11310393 |
| [1922_sorting_optimized.java](1922_sorting_optimized.java) | Java 1.8 | sorting | O(L+n+S(n)+R) time; O(n) space | AC | 0.125 s | 512 KB | 11325025 |
| [1922_sorting_optimized.py](1922_sorting_optimized.py) | Python 3.12 x64 | sorting | O(L+n log n+R) time; O(n+B) space | AC | 0.078 s | 1788 KB | 11328776 |
