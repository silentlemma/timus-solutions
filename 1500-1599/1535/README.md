# 1535. The Hobbit or There and Back Again

[Timus 1535](https://acm.timus.ru/problem.aspx?space=1&num=1535) · difficulty 497 · constructive

Original problem by Alexander Ipatov, from the Eighth Ural State University Open Personal Contest, March 3, 2007.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

**Current source verification.** The current solution tables below now use source-verified Accepted receipts for the revised files. Earlier review notes mentioning pending submissions or historical table pairs describe the checkpoint before resubmission; those pending-Accepted statements are superseded by this verification. Time and memory in each current row come from its single listed submission. Separate simple versions are retained for clarity and are not optimization targets.

## Task

Bilbo leaves city 1, visits each of the cities 2 … N once and returns to
city 1 (2 ≤ N ≤ 50000). Entering city P from city Q costs P·Q gold.
Print a visiting order of minimal total cost and one of maximal total
cost.

Time limit: 1 second. Memory limit: 64 MB.

## Input

N.

## Output

Two lines with N numbers each, starting with 1: the cheapest order and
the dearest one. Any optimal orders are accepted.

## Checking

The repository uses a semantic checker and accepts any output satisfying these conditions. The repository checker requires two nonempty output lines, each a permutation of 1..N beginning with1. It closes each tour back to its first city, sums adjacent-city products, and compares its cost with the corresponding minimum or maximum reference cost; any tied optimal permutation is valid.

## Examples

### Example 1

Input:

```
6
```

Output:

```
1 6 2 4 3 5
1 3 5 6 4 2
```

## Solution

The cost of a cyclic order is the sum of products of its neighbours,
including the closing edge back to city 1. Put D(i,j)=N²−ij. This matrix
is nonnegative and symmetric. For i<j<k<l,

(Dᵢⱼ+Dₖₗ)−(Dᵢₖ+Dⱼₗ)=(k−j)(i−l)<0,

(Dᵢₖ+Dⱼₗ)−(Dᵢₗ+Dⱼₖ)=(j−i)(k−l)<0.

These are the Supnick inequalities. For D, the minimum tour lists the
odd labels in ascending order followed by the even labels in descending
order. The maximum tour alternates two arms. Each D-tour costs N³ minus
the original product sum, so these tours maximize and minimize that sum,
respectively. [Supnick’s tour extrema](https://doi.org/10.1016/S0166-218X(99)00148-1)

For the maximum product sum, output 1, 3, 5, … upward and then the even
labels downward to 2. To construct the minimum, start at N and set
q=⌊(N−1)/2⌋. For k=1…q, one arm takes aₖ=k+1 for odd k and N−k
for even k. The other takes bₖ=k for odd k and N−k+1 for even k.
Join N,a₁,…,a_q, the one unused middle value if N is even, then
b_q,…,b₁. The middle value for even N is 2⌊N/4⌋+1. Rotate this cycle
to start at 1. Reading it backwards gives the maximum D-tour
1, N−1, 3, N−3, …, N−2, 2, N, which proves the minimum-product
construction. N=2 and N=3 are immediate because there is only one
undirected cyclic edge set.

The simple programs explicitly keep the arms and rotate the resulting
cycle. They take O(N) time and O(N) auxiliary space. The distinct fast
versions generate the same indices directly with bounded output buffers.

Both output lines start with 1. Include the closing edge in the cost
and print each city once.

## Optimized solutions

`1535_constructive_optimized.py`. Keep the same exact minimum and maximum tours, generating each city from index/parity instead of storing whole routes. Convert and join batches of B=512 city labels, replacing per-number encoding and bytearray updates. Spaces, first city and the even-N middle case are unchanged. Construction takes O(N) arithmetic operations and O(N log N) decimal-output work, with O(B log N) temporary strings for fixed B. The semantic checker accepts any optimal tours; the teaching construction remains.

Exact-source CPython 3.12 Accepted #11326668: 0.078 s / 840 KB. Comparison saved 2026-11-20 on the current language-family compiler cohort: time rank 1/33, memory rank 1/33. Below 1024 KB, strict admission uses time only.

- `1535_constructive_optimized.py`: 0.078 s / 840 KB; retained teaching base `1535_constructive.py` (Python 3.12 x64): 0.109 s / 8752 KB; time change -28.4%; memory change -90.4%.

Historical comparison retained from an earlier write-up: the preceding optimized Python run was recorded as 0.187 s / 3184 KB versus the then-base 0.109 s / 8752 KB. These legacy figures are not the current exact-source #11326668 pair of 0.078 s / 840 KB.

`1535_constructive_optimized.java`. Keep the two proven extremal tour constructions, but generate their cities directly instead of building used[], boxed lists, a cycle, copied sublists and complete output strings. The minimum tour emits paired alternating ends and the single middle city when needed; the maximum emits odd cities upwards then even cities downwards. The N=2 boundary is handled by the same loops. Each line starts with city one and contains every city once. Time O(N) bounded-width numeric output and O(1) auxiliary storage beyond fixed input/output buffers; the original list-based teaching construction remains separate.

Compared with `1535_constructive.java`: time 0.140 s → 0.109 s; memory 11176 KB → 504 KB.

C++, Go and Rust generate the same two-arm minimum cycle by index: 1,N,a₁,…,a_q, then the even-N middle value when needed, followed by b_q,…,b₂; b₁=1 is already first. Here q=⌊(N−1)/2⌋ and the arm formulas are defined in the simple explanation. N=2 emits 1,2. The maximum emits odds ascending and evens descending. Fixed 8192-byte output buffers avoid whole-route storage: O(N) bounded-width numeric work and O(1) auxiliary state, or O(N log N) decimal-character work if digit length is made explicit. The separate Java and Python optimized files provide their own fast coverage; all teaching implementations are retained.

The O(1) native bound concerns arithmetic and bounded output state; optimized Go also retains all I input bytes through ioutil.ReadAll, and optimized Python likewise reads its integer input as a whole. That input storage is additional O(I), even though the numeric token has at most five digits.

The accepted Rust 1.75 x64 run takes 0.046 s versus 0.031 s for the base and uses 232 KB versus 4376 KB.

The preceding Accepted simple Rust snapshot also met the numerical criterion; its comment-corrected revision now needs its own Accepted. Current Rust fast coverage remains supplied by unchanged `1535_constructive_optimized.rs`. Java and Python coverage uses their distinct optimized files. Separate teaching versions are not speed targets, so their old Java/Python stars are removed. The optimized Go source has a qualitative source-bound approval with no eligible numerical rivals; its existing unresolved numerical marker is retained.

## Language notes

Use the shared [rating criteria](../../RATING_CRITERIA.md): top ten or top 15% for all five families; below 1024 KB compare time only. With 1–10 eligible rivals on the exact compiler, replace ranks by the robust first/second/third reference and the 15% allowance, with at least one displayed timer tick for time. Rival runs below 0.015 s are excluded before cohort selection; a candidate time below 0.015 s is instead floored to 0.015 s. Ties share a rank. A 30% improvement or a separate first-place language target is not a current admission route.

Exact-source revalidation pending: the five `1535_constructive` teaching files have corrected two-line comments. For N=4, the maximum order 1,3,4,2 puts city 2 next to 1 and 4, while 3 is closer than 4; the old nearest-neighbor claim was false. The actual odd-up/even-down construction is unchanged and justified by the Supnick reduction above. All table pairs still refer to the preceding Accepted bytes; these five comment revisions require fresh receipts.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1535_constructive.cpp](1535_constructive.cpp) | G++ 13.2 x64 | constructive | O(N) | AC | 0.031 s | 1684 KB | 11333930 |
| [1535_constructive.go](1535_constructive.go) | Go 1.14 x64 | constructive | O(N) | AC | 0.046 s | 7368 KB | 11333385 |
| [1535_constructive.java](1535_constructive.java) | Java 1.8 | constructive | O(N) | AC | 0.125 s | 11140 KB | 11333933 |
| [1535_constructive.py](1535_constructive.py) | Python 3.12 x64 | constructive | O(N) | AC | 0.14 s | 9332 KB | 11333505 |
| [1535_constructive.rs](1535_constructive.rs) | Rust 1.75 x64 | constructive | O(N) | AC | 0.015 s | 4372 KB | 11333958 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1535_constructive_optimized.cpp](1535_constructive_optimized.cpp) | G++ 13.2 x64 | constructive | O(N) | AC | 0.015 s | 100 KB | 11315377 |
| [1535_constructive_optimized.go](1535_constructive_optimized.go) \* | Go 1.14 x64 | constructive | O(N) | AC | 0.015 s | 936 KB | 11315379 |
| [1535_constructive_optimized.rs](1535_constructive_optimized.rs) | Rust 1.75 x64 | constructive | O(N) | AC | 0.046 s | 232 KB | 11315380 |
| [1535_constructive_optimized.java](1535_constructive_optimized.java) | Java 1.8 | constructive | O(N) | AC | 0.109 s | 504 KB | 11325038 |
| [1535_constructive_optimized.py](1535_constructive_optimized.py) | Python 3.12 x64 | constructive | O(N log N) output time; O(B log N) temporary space | AC | 0.078 s | 840 KB | 11326668 |

\* Accepted; optimized Go has no eligible numerical comparison. Its unchanged source has a qualitative approval, which does not establish a numerical rank; the existing unresolved marker is retained.
