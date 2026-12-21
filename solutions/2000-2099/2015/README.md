# 2015. Choosing an Affordable Apartment and Living Arrangement

[Timus 2015](https://acm.timus.ru/problem.aspx?space=1&num=2015) · difficulty 300 · bruteforce

Original problem by Eugene Kurpilyansky, from the NEERC 2014 Eastern Subregional Contest.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

Choose an apartment and either live alone or share with one listed
friend. Living alone is allowed in a one-room or two-room apartment;
sharing is allowed only in a two-room apartment. Alone, pay the whole
rent. When sharing, both people pay exactly half, and each payment must
fit that person's budget. The score is the apartment's benefit plus
either the corresponding room-count benefit of living alone or the
chosen friend's benefit. Find any affordable choice of maximum score. If
none is affordable, report that no apartment can be rented.

## Input

First the own budget and two benefits of living alone, for one and two
rooms respectively. Then `n`, `0 ≤ n ≤ 256`, and `n` rows of friend
budget and benefit. Then `m`, `1 ≤ m ≤ 256`, and `m` rows of room count
(1 or 2), full rent and apartment benefit. Every budget and rent is an
integer from 1 to 100,000; every benefit is from 0 to 100,000. Friends
and apartments have 1-based IDs in input order. Time limit 1 second,
memory 64 MB.

## Output

For apartment `i` alone print `You should rent the apartment #i alone.`.
With friend `j`, print `You should rent the apartment #i with the friend
#j.`. If no choice is affordable, print `Forget about apartments. Live
in the dormitory.`. Replace `i` and `j` by the actual IDs; keep
spelling, spaces, `#` signs and final period.

## Checking

A checker verifies the sentence, the numbers, the rooms and both budgets
and compares the score with the optimum; any optimal choice is accepted,
and the refusal only when nothing is affordable.

## Examples

```
7 3 5
1
4 6
2
1 7 9
2 15 40
```

```
You should rent the apartment #1 alone.
```

```
8 0 1
2
4 9
6 5
2
2 9 8
1 8 12
```

```
You should rent the apartment #1 with the friend #2.
```

```
3 0 4
0
1
2 7 99
```

```
Forget about apartments. Live in the dormitory.
```

First, apartment 1 alone scores 9+3=12. The other apartment costs 15, whose half 7.5 exceeds the own budget 7. Second, sharing apartment 1 costs 4.5 each: friend 1 cannot pay despite greater benefit, while friend 2 gives score 8+5=13, beating apartment 2 alone at 12. Finally, with no friends, rent 7 exceeds budget 3.

## Solution

Enumerate apartments in input order. If the full rent fits the own
budget, consider the solo score `apartment_benefit +
solo_benefit[rooms−1]`. For a two-room apartment, also enumerate every
friend. Sharing is affordable exactly when `rent≤2·own_budget` and
`rent≤2·friend_budget`; its score is `apartment_benefit +
friend_benefit`. These doubled comparisons handle odd rents exactly
without division or floating point.

Maintain the best score and its two IDs. Initialize the score to −1,
below every possible feasible score. Replace the choice only for a
strictly greater score; this makes ties deterministic but is not
required by the judge. A solo choice has friend ID zero internally. If
no candidate ever updates the score, output the no-apartment sentence.

Every legal arrangement is either one apartment alone or one two-room
apartment with exactly one listed friend. The loops consider all these
possibilities and reject exactly those whose payments exceed a budget.
Each retained candidate's score uses precisely the two relevant
benefits. Inductively the saved choice has maximum score among
considered feasible candidates. At the end it is therefore a global
optimum, or none exists. Starting below zero ensures that an affordable
zero-score option is selected rather than mistaken for impossibility.

At most `m(n+1) ≤ 65,792` candidates are considered: time `O(m(n+1))`,
including `n=0`. The input uses `O(n+m)` space and selection needs
`O(1)` extra space. Scores and doubled budgets are at most 200,000, so
ordinary signed integers suffice. An alternative is sorting friends by
budget and querying the largest affordable benefit, but enumeration
already fits these bounds.

## Optimized solutions

Sort friends by budget. For every suffix store the best benefit and the original index that achieves it. For an affordable half of a two-room apartment, binary search for the first friend whose doubled budget covers the rent. All eligible friends form exactly this suffix. Compare its best score with the options for living alone. For n friends and m apartments the cost is O(n + S(n) + m log(n+2)) time and O(n+1) working words. S(n) is the time to sort n friends. C++ and Rust take O(n log(n+2)) for this step. Java 8 sorts primitive long keys, typically in O(n log(n+2)) time with a conservative O(n²) worst-case bound. Each key stores the budget above the original index. With no friends, reading and checking the m apartments still takes linear time.

Compared with the basic versions in the tables, the recorded runs show these differences. A single timing tick does not establish a repeatable speedup.

- **C++** — the two times tie after applying the 0.015 s comparison floor to the historical 0.001 s result. The optimized version uses less memory.
- **Rust** — less time, less memory.
- **Java** — less time, more memory.

## Language notes

C++ and Java use suffix indices. Rust writes the best benefit and id into each entry without changing its budget, so binary search remains valid. Go and Python scan the friends directly.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [2015_bruteforce.cpp](2015_bruteforce.cpp) | G++ 13.2 x64 | bruteforce | O(m (n + 1)) | AC | 0.015 s | 404 KB | 11292526 |
| [2015_bruteforce.go](2015_bruteforce.go) | Go 1.14 x64 | bruteforce | O(m (n + 1)) | AC | 0.015 s | 1136 KB | 11292536 |
| [2015_bruteforce.java](2015_bruteforce.java) | Java 1.8 | bruteforce | O(m (n + 1)) | AC | 0.109 s | 368 KB | 11325564 |
| [2015_bruteforce.py](2015_bruteforce.py) | Python 3.12 x64 | bruteforce | O(m (n + 1)) | AC | 0.078 s | 584 KB | 11292543 |
| [2015_bruteforce.rs](2015_bruteforce.rs) | Rust 1.75 x64 | bruteforce | O(m (n + 1)) | AC | 0.031 s | 240 KB | 11292565 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [2015_binary_search_sorting_optimized.cpp](2015_binary_search_sorting_optimized.cpp) | G++ 13.2 x64 | binary_search, sorting | O((n+m) log(n+2)) | AC | 0.001 s | 116 KB | 11310956 |
| [2015_sorting_binary_search_optimized.rs](2015_sorting_binary_search_optimized.rs) | Rust 1.75 x64 | sorting, binary_search | O((n+m) log(n+2)) | AC | 0.015 s | 68 KB | 11311237 |
| [2015_sorting_binary_search_optimized.java](2015_sorting_binary_search_optimized.java) | Java 1.8 | sorting, binary_search | O(n+S(n)+m log(n+2)) | AC | 0.093 s | 552 KB | 11344022 |
