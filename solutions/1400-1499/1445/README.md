# 1445. Christmas gifts

[Timus 1445](https://acm.timus.ru/problem.aspx?space=1&num=1445) · difficulty 593 · math

Original problem by Stanislav Vasiliev, from the Tenth Ural Collegiate Team Programming Championship, March 24–25, 2006.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

Harry's friends form N companies (1 ≤ N ≤ 500) of sizes from 1 to 500.
Harry meets the friends one at a time, hands each a gift and receives a
gift back. A friend may get a gift prepared by Harry or one received
from a member of another company, never one from the same company.
Find the smallest number of gifts Harry must prepare when Harry chooses
the order of the meetings, and when the order is the worst possible.

Time limit: 0.5 seconds. Memory limit: 64 MB.

## Input

N, then the sizes of the companies.

## Output

The best and the worst number of prepared gifts.

## Checking

Tests compare the complete output exactly after removing trailing whitespace only. Print the best and worst prepared-gift counts as two decimal integers separated by one space; leading whitespace or extra tokens do not pass.

## Examples

### Example 1

Input:

```
4
3 7 3 2
```

Output:

```
1 7
```

## Solution

Let m be the size of the largest company and S the number of friends.
Every exchange returns one gift, so Harry always holds as many gifts as
were prepared. The m members of the largest company need gifts from
outside it, and only S − m gifts ever come from outside, so at least
2m − S gifts must be prepared, and at least one in any case. That many
are enough: if 2m > S, serve 2m − S members of the largest company first,
then alternate it with the others. Otherwise, order the friends so
consecutive friends belong to different companies; one gift suffices.

In the worst order the largest company comes first; its gifts are
useless inside it, so m gifts are needed. They are also enough: Harry
holds m gifts, of which at most as many come from a company as its
members already met, so some gift from outside is left for every member
still waiting. `O(N)`.

Pitfalls:

- a single company needs every gift prepared in both cases (tests 02,
  03);
- one gift is enough when the largest company is no bigger than the
  rest plus one (tests 05, 06, 08).

## Optimized solutions

The total/maximum scan and gift formula are already present in the simple Go and Java versions. Go replaces fmt.Scan with ScanWords over a syscall-backed reader and direct decimal accumulation; output uses strconv.AppendInt into a fixed array and syscall writes. Java replaces Scanner with BufferedInputStream digit parsing and prints the two integers separately, avoiding construction of the concatenated answer string. These are I/O changes, not a new mathematical algorithm.

All versions take O(N) arithmetic time. C++/Go/Java scans use O(1) auxiliary algorithm storage plus bounded I/O buffers. Simple Python and Rust retain O(N) parsed sizes and I input bytes; optimized Python drops the integer list but still retains split input tokens, so its storage is O(N+I), not constant. The output has constant size.

Go reads the groups once and computes both limits from their sum and maximum size. Go 1.14 x64, submission 11322860. Time 0.031 → 0.015 s, memory 1080 → 424 KB.

Java submission 11317352 took 0.125 s and used 376 KB, compared with 0.14 s and 1960 KB for the simple version.

Python submission 11317966 took 0.093 s and used 344 KB, compared with 0.078 s and 480 KB for the simple version.

Python converts each size and updates the total and maximum as it goes, without keeping a separate list of parsed integers.

**Timus submissions for the simple versions**

G++ 13.2 x64 №11321765 · Go 1.14 x64 №11322086 · Rust 1.75 x64 №11321769 · Java 1.8 №11322087 · Python 3.12 x64 №11322088.

## Language notes

The shared [criteria](../../RATING_CRITERIA.md) apply; memory is ignored only strictly below 1024 KB. Optimized Go has no eligible peer ranking, so its star means unknown numeric qualification rather than measured failure.

## Solutions

The earlier qualitative approval of `1445_math_optimized.go` has been individually revalidated against `1445_math.cpp` under the current documented constraints and checking rule. Both Accepted source hashes are unchanged, and the current repository suites passed for the candidate and reference. The renewed statement binding is recorded in the private review ledger. This is qualitative evidence for that source, not a numerical rank or approval of every distinct implementation.

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|---|
| [1445_math.cpp](1445_math.cpp) | G++ 13.2 x64 | math | O(N) | AC | 0.015 s | 112 KB | 11321765 |
| [1445_math.go](1445_math.go) | Go 1.14 x64 | math | O(N) | AC | 0.031 s | 1080 KB | 11322086 |
| [1445_math.java](1445_math.java) | Java 1.8 | math | O(N) | AC | 0.14 s | 1960 KB | 11322087 |
| [1445_math.py](1445_math.py) | Python 3.12 x64 | math | O(N) | AC | 0.078 s | 480 KB | 11322088 |
| [1445_math.rs](1445_math.rs) | Rust 1.75 x64 | math | O(N) | AC | 0.031 s | 224 KB | 11321769 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|---|
| [1445_math_optimized.go](1445_math_optimized.go) \* | Go 1.14 x64 | math | O(N) | AC | 0.015 s | 424 KB | 11322860 |
| [1445_math_optimized.java](1445_math_optimized.java) | Java 1.8 | math | O(N) | AC | 0.125 s | 376 KB | 11317352 |
| [1445_math_optimized.py](1445_math_optimized.py) | Python 3.12 x64 | math | O(N) | AC | 0.093 s | 344 KB | 11317966 |

\* Accepted; optimized Go has unknown numeric ranking and earlier statement review pending revalidation.
