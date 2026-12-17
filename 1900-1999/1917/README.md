# 1917. Safe Removal of Threshold Groups

[Timus 1917](https://acm.timus.ru/problem.aspx?space=1&num=1917) · difficulty 242 · greedy

Original problem by Denis Dublennykh, from NEERC 2012, Eastern subregional contest.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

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

The checker compares the answer tokens in order, ignoring whitespace differences.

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

The grouped greedy is unchanged: equal values form an inseparable group, and the first unsafe group cannot be bypassed. Java sorts the primitive input in place with iterative heapsort, avoiding sorting helper classes, copied arrays and scratch storage. Bounded byte input and ASCII output replace token and formatting objects. Products used to test a group are evaluated in a wide integer type; auxiliary sorting storage is constant.

## Language notes

Optimized Rust sorts a single u32 vector in place. It reads through getchar and writes through putchar. Products use u64, giving O(L+n log n) time and O(n) space.

L is the total input length in bytes. B is peak live input and tokenization storage, including the current token in Go or the current line in basic Java. Basic Rust and Python retain the whole input, using O(L+n) space. Java 8 primitive sorting typically takes O(n log n) time but has a conservative O(n²) worst-case bound. Heapsort guarantees O(n log n). The Java run saves both time and memory, while Rust saves memory at equal time.

## Solutions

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
