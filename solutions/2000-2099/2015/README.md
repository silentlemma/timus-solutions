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

`2015_sorting_binary_search.java`. Replace scanning every friend for every apartment by sorting friend budgets and building suffix argmax indices by friend benefit. For each two-room apartment, binary-search the first budget at least ceil(rent/2), then inspect one suffix-best friend; separately test living alone and the own-budget constraint. Original friend IDs and smallest-ID benefit ties are preserved, as are first-apartment/alone ties. Apartments are processed as they arrive, without storing their table. With N friends,M apartments and primitive sort S(N), time O(N+S(N)+M log(N+1)), usually O(N log N+M log(N+1)), space O(N). Zero friends is supported. The different algorithm is named sorting_binary_search; the brute-force teaching source remains.

Compared with `2015_bruteforce.java`: time 0.109 s → 0.093 s; memory 368 KB → 544 KB.

C++ and Rust sort friends by budget and precompute the friend with the greatest benefit in each suffix. For a two-room apartment, binary search finds the first friend who can afford half its rent. The suffix summary then gives the best eligible companion. C++ stores separate suffix indices. Rust keeps the budget order and overwrites benefit and identifier fields with the best suffix choice. Rust stores friends in a fixed array with 16-bit identifiers and uses fixed byte buffers for input and decimal output through the C runtime.

The bases [2015_bruteforce.go](2015_bruteforce.go) and [2015_bruteforce.py](2015_bruteforce.py) cover their fast sets without copies through mandatory exact-version sparse comparisons. Go #11292536 (0.015 s / 1136 KB) has one Go 1.14 x64 rival, #10787649 (0.015 s / 1184 KB): caps 0.031 s and 1361.60 KB, both required and passed. CPython 3.12 x64 #11292543 (0.078 s / 584 KB) has six exact-interpreter rivals; the third is #11122671 (0.078 s / 940 KB), giving a 0.093 s time cap. Our memory is below 1024 KB, so only time is required. Java brute force #11325564 (0.109 s / 368 KB) is a retained correct teaching implementation, not the fast-set representative: its time rank 18/75 misses both top ten and the top-15% limit 12. The distinct sorting/binary-search Java #11325029 (0.093 s / 544 KB) covers Java at time rank 8/75 with memory waived. Neither simple Java nor simple Python is marked as an optimization target.

## Language notes

The shared [rating criteria](../../RATING_CRITERIA.md) apply to every family: ordinary top ten or top 15%, replaced by the specified reference/tick comparison for 1–10 exact-version rivals; memory below 1024 KB is waived. Foreign times below 0.015 s are excluded before counting/selection, while only our own faster times are floored. There is no separate first-place or 30% improvement admission rule. The earlier discussion used the 18 November 2026 snapshot, without a submission-ID or date cutoff; paired historical Accepted measurements remain separate. Revalidated teaching rows keep their own IDs and measurements and are not described as optimizations. C++ base time rank 1/67 already qualifies; the optimized C++ measured 0.001 s is retained as measured, but normalized to 0.015 s for comparison.

Rust’s numerical ranking is unknown because no eligible rivals exist across current or older compiler versions. The audit separately applies the existing source-bound qualitative approval to optimized Rust #11311237 against C++ #11310956 and the unchanged English statement. Its provenance is model-assisted review with manual exception adjudication, without a claim of individual manual proof or numerical rank. The existing Rust marker remains while numerical data are unavailable. The separate simple Rust source remains for clarity.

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
| [2015_binary_search_sorting.cpp](2015_binary_search_sorting.cpp) | G++ 13.2 x64 | binary_search, sorting | O((n+m) log(n+2)) | AC | 0.001 s | 116 KB | 11310956 |
| [2015_sorting_binary_search.rs](2015_sorting_binary_search.rs) \* | Rust 1.75 x64 | sorting, binary_search | O((n+m) log(n+2)) | AC | 0.015 s | 68 KB | 11311237 |
| [2015_sorting_binary_search.java](2015_sorting_binary_search.java) | Java 1.8 | sorting, binary_search | O(N+S(N)+M log(N+1)) | AC | 0.093 s | 544 KB | 11325029 |

\* Accepted; this optimized Rust version’s numerical ranking is unknown, not a measured failure. The audit records a separate source-bound qualitative algorithm approval, which does not establish a numerical place. The existing marker is retained while comparable numerical evidence is unavailable.
