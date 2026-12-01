# 1917. Safe Removal of Threshold Groups

[Timus 1917](https://acm.timus.ru/problem.aspx?space=1&num=1917) · difficulty 242 · greedy

Original problem by Denis Dublennykh, from NEERC 2012, Eastern subregional contest.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

**Current source verification.** The current solution tables below now use source-verified Accepted receipts for the revised files. Earlier review notes mentioning pending submissions or historical table pairs describe the checkpoint before resubmission; those pending-Accepted statements are superseded by this verification. Time and memory in each current row come from its single listed submission. Separate simple versions are retained for clarity and are not optimization targets.

## Task

Each coin has a positive resistance threshold. A spell of strength s
destroys all remaining coins with threshold at most s, and produces
energy s times the number newly destroyed. Each spell must produce
at most p energy. Maximize the number of coins destroyed; among ways
achieving that maximum, minimize the number of spells.
Limits: 1 second, 64 MB.

## Input

n,p with 1≤n≤1000 and 1≤p≤1 000 000 000, followed by n thresholds
1≤aᵢ≤1 000 000. Input order is arbitrary.
All input values n, p and thresholds are integers.

## Output

Two integers: the maximum removable count and its minimum spell count.
If nothing can be removed, print `0 0`.

## Checking

Compare exactly two textual integer tokens in count/spells order; whitespace is flexible. Leading-zero, plus-sign and decimal output spellings are not normalized.

## Examples

```
7 12
4 1 9 3 4 9 1
```

```
5 2
```

## Solution

Sort the thresholds and group equal values. A group with c coins and
threshold t cannot be split: weaker spells remove none of it, while the
first spell of strength at least t removes it all.

If ct>p, that whole group can never be removed, even alone. A stronger
spell or additional coins only increases the energy. It also blocks
every higher threshold, since a spell removing those would include this
group. Thus the maximum removable prefix ends before the first such group.
All earlier groups can be removed separately, proving the bound attainable.

For the feasible prefix, form consecutive batches greedily. Keep the
number active of coins in the current batch. Add the next whole group
if (active+c)t≤p. Otherwise finish the previous nonempty batch and start
one with the new group. Flush a nonempty final batch once. Each batch's
strength can be its largest threshold, which minimizes its energy.
Check ct>p before starting another batch, and never count an empty spell.

### Why the longest batch is optimal

The first greedy batch is the longest feasible prefix, because both its
count and last threshold increase as groups are added. In any optimal
partition, replace the first batch by this greedy one. Erase the extra
coins it removes from later batches and discard batches that become empty.
Every remaining batch has no more coins and no larger threshold, so
it remains safe. The number of spells cannot increase. Apply the same
argument to the remaining groups to prove minimum spell count.

Sorting and grouping give O(L+n log n) time with an O(n log n) sorter, and O(n) value storage. Source-specific input storage and the Java 8 library-sort qualification appear below.

In the own example, strength 3 removes the two ones and the three: energy 3·3=9. Strength 4 then removes the two fours: energy 2·4=8. The two nines would already cost 18>12 and block further progress. Five coins need two spells: removing all five at once would cost 5·4=20>12.

Do not split equal thresholds or skip an unsafe low group to remove a
higher one. Compare energy with ≤p, include all newly destroyed coins,
and reset the batch only after counting the previous nonempty spell.
An unsafe next group does not invalidate a pending earlier batch.
The objectives are ordered: maximize coins before minimizing spells.

## Optimized solutions

`1917_greedy_optimized.rs` keeps the grouped greedy, using one u32 vector sorted in place instead of the base u64 vector and clone. It also has a C entry (`#![no_main]`), reads via C `getchar`, and manually writes decimal numbers via `putchar`, avoiding the base full-input String and Rust formatted output. C-runtime return flushes its C stream. Products are evaluated in u64. Total space is O(n), time O(L+n log n) including L input bytes; the 0.031 s times are tied, with memory 240→64 KB.

Compared with `1917_greedy.rs`: time 0.031 s → 0.031 s; memory 240 KB → 64 KB.

The grouped greedy is unchanged: equal values form an inseparable group, and the first unsafe group cannot be bypassed. Java sorts the primitive input in place with iterative heapsort, avoiding sorting helper classes, copied arrays and scratch storage. Bounded byte input and ASCII output replace token and formatting objects. Products used to test a group are evaluated in a wide integer type; auxiliary sorting storage is constant.

- `1917_greedy_optimized.java`: 0.109 s / 380 KB; base `1917_greedy.java`: 0.125 s / 648 KB; relative change: time -12.8%, memory -41.4%.

## Language notes

All ports use the same grouping and batching. C++/Java bases clone the input before sorting, while Go sorts its input slice. Basic Rust retains a String, a u64 vector and its clone; Python retains complete split tokens, an integer list and sorted copy. Their conservative total space is O(L+n). C++ uses O(n); revised Go uses O(n+B), B longest numeric token. Java base uses O(n+B), B longest input line; its Integer.parseInt is decimal. Java's [Arrays.sort(int[]) library note](https://docs.oracle.com/javase/8/docs/api/java/util/Arrays.html#sort-int:A-) describes dual-pivot quicksort rather than an unconditional worst-case O(n log n) promise: its row labels typical time and a conservative quadratic upper bound. The iterative heapsort alternative guarantees O(n log n) time with O(1) sorting scratch, one O(n) array, 4096-byte input and 24-byte output. Two answers at most 1000 need at most 10 output bytes. Compact Rust uses C I/O and one u32 vector; its fixed digit buffer has 20 positions. Count×threshold and active-batch products are at most 10⁹; all wide conversions occur before multiplication. Check an impossible group before opening a new batch, and flush a pending batch even when the next group is impossible.

Go now reads text tokens and strconv.Atoi explicitly in decimal; integer fmt.Fscan would infer octal from leading zeros. The grouped greedy remains the simple version. Table #11291447 and metrics are historical Accepted, not measurements of the revision; final bytes require fresh Accepted. Other six judged sources and all compiler/ID/time/memory pairs remain unchanged. Preferred teaching files remain the simple versions; Java's distinct alternative supplies its fast coverage. Basic Java is retained despite its lower time rank.

The [shared criteria](../../RATING_CRITERIA.md) use top ten or top 15% for all families, except 1–10 exact-compiler rivals use a selected reference and judge-tick allowance. Exclude foreign sub-0.015 s results first. Own memory strictly below 1024 KB means time only. No separate first-place rule, 30% waiver or automatic empty-sample rank applies. Complete saved C++ has 42 current rivals after 14 exclusions: time 1/43 passes. Java has 43: alternative time 7/44 passes top ten and top 15% cutoff 7; base time 26/44 fails but is retained. Rust has no current rival and explicitly falls back to two Rust 1.25/1.45 entries: both time 2/3 pass ordinary top ten. These are all time-only due to own memory below 1024 KB.

Go has ONE exact 1.14 rival #10228609 at 0.031 s/1132 KB; limits 0.046 s/1301.80 KB. Historical 0.031 s/1112 KB passes both; revised bytes await Accepted. Python has SEVEN exact CPython 3.12 rivals among eleven current family entries; selected THIRD #10565033 at 0.093 s/832 KB gives 0.109 s time limit. Own 0.078 s/572 KB passes time only. Descriptive sparse-cohort ranks do not replace these reference tests, and old-compiler Rust fallback is separate from exact 1.75 comparison. All positions are saved snapshots, not live claims.

Independent tests use quadratic dynamic programming over every legal consecutive batch and select maximum removable count before minimum spells. A separate BFS on labeled unsorted coins tries every meaningful spell strength on small cases, without assuming the source barrier or greedy rule.

## Solutions

The simple table includes the preferred teaching sources and preserved Accepted alternatives. The language notes identify the preferred base for each family.

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1917_greedy.cpp](1917_greedy.cpp) | G++ 13.2 x64 | greedy | O(L+n log n) time; O(n) space | AC | 0.015 s | 416 KB | 11291446 |
| [1917_greedy.go](1917_greedy.go) | Go 1.14 x64 | greedy | O(L+n log n) time; O(n+B) space | AC | 0.031 s | 1136 KB | 11333974 |
| [1917_greedy.java](1917_greedy.java) | Java 1.8 | greedy | typical O(L+n log n), conservative O(L+n^2) upper; O(n+B) space | AC | 0.125 s | 648 KB | 11291452 |
| [1917_greedy.py](1917_greedy.py) | Python 3.12 x64 | greedy | O(L+n log n) time; O(L+n) space | AC | 0.078 s | 572 KB | 11291451 |
| [1917_greedy.rs](1917_greedy.rs) | Rust 1.75 x64 | greedy | O(L+n log n) time; O(L+n) space | AC | 0.031 s | 240 KB | 11291453 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1917_greedy_optimized.java](1917_greedy_optimized.java) | Java 1.8 | greedy | O(L+n log n) time; O(n) space | AC | 0.109 s | 380 KB | 11309400 |
| [1917_greedy_optimized.rs](1917_greedy_optimized.rs) | Rust 1.75 x64 | greedy | O(L+n log n) time; O(n) space | AC | 0.031 s | 64 KB | 11325551 |
