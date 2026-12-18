# 2060. Count adjacent palindromic occurrences

[Timus 2060](https://acm.timus.ru/problem.aspx?space=1&num=2060) · difficulty 650 · strings

Original problem by Mikhail Rubinchik, from the Palindromic Contest of July 11, 2015.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

Count the pairs of adjacent nonempty palindromes in a string: triples 0
≤ i ≤ j < k < n with both s[i..j] and s[j+1..k] palindromes. Equal texts
at different positions count separately. The limits are 1 second and 64
MB.

## Input

One string of 1 to 300 000 lowercase Latin letters.

## Output

The exact count.

## Checking

Outputs are compared token by token.

## Examples

```
abbaca
```

```
10
```

For abbaca, E=[1,1,2,2,1,2] and S=[2,2,1,2,1,1]. The five internal boundaries contribute 2,1,4,2,1, totaling ten. At bb|aca, both left suffix palindromes b and bb and right prefix palindromes a and aca can be chosen, giving four occurrence pairs.

## Solution

### Count choices independently at each boundary

Let `E[j]` count all nonempty palindromic occurrences ending at `j`, and
`S[j]` all starting at `j`. At boundary `j|j+1`, choose any left
occurrence from `E[j]` and any right occurrence from `S[j+1]`. Their
positions determine exactly one valid triple. Conversely, every valid
triple has one such boundary and one pair of choices. Thus the answer is
`sum(E[j]·S[j+1])` for `0≤j<n−1`. This counts positions, not distinct
palindrome strings.

### Manacher radii give ranges of endpoints

For odd center `c`, radius `r≥1` includes the center and describes
palindromes of lengths `1,3,…,2r−1`. Their ending positions run once
each through `[c,c+r−1]`, and their starting positions through
`[c−r+1,c]`. For an even center at the gap before `c`, radius `r≥0`
gives ending positions `[c,c+r−1]` and starting positions `[c−r,c−1]`.
An even radius zero contributes nothing.

Find both radius families with Manacher. Keep the palindrome window
reaching farthest right. Inside it, copy the already known mirrored
radius, clipped at the right boundary, then compare outward while both
positions exist and their letters match. Outside the window begin with
radius one for odd centers and zero for even centers. Reflection proves
the copied interior, and the comparisons prove the maximal remaining
extension. Each center incurs at most one failing comparison; successful
new comparisons advance the rightmost boundary. Each pass is therefore
`O(n)`.

Add each endpoint interval to a difference array in `O(1)`: for
inclusive `[l,r]`, add one at `l` and subtract one at `r+1`. After all
centers, prefix sums of the two arrays are exactly `E` and `S`. Each
palindrome has a unique center, parity and radius, so it contributes
once to its own start and end; no occurrence is lost or duplicated. The
boundary formula then proves the answer.

### Memory and integer sizes

The odd and even passes share one radius array. Reset the window between
passes. During the even pass, the active window was created at an
earlier center `q<c`, so the mirrored index is `2q−c<c`. It therefore
reads an already overwritten even radius, never a stale odd value. The
endpoint difference arrays have `n+1` cells, allowing subtraction at
`n`; only positions `0..n−1` become actual counts.

For an even window created at the gap before q with radius d, l=q−d and r=q+d−1. The actual mirror l+r−c+1 therefore equals 2q−c, exactly as stated above; the endpoint minus one cancels the formula plus one. Adding another plus one after 2q−c would be incorrect.

Every endpoint count is at most `n`, so signed 32-bit arrays suffice.
The product of two counts can exceed 32 bits, and the final answer can
reach `n(n−1)(n+1)/6`. Indeed, there are `C(n+1,3)` possible index
triples, and every one is valid in a constant string. At `n=300000` the
answer is `4499999999950000`. C++, Go, Java and Rust convert to signed
64-bit before multiplying; Python integers are exact.

## Language notes

For the simple ports, two Manacher passes, range updates, prefix sums and the boundary sum
take `O(n)` time and `O(n)` space. All implementations are iterative and
compare letters exactly. Python uses PyPy 3.10 and three packed
signed 32-bit arrays; the other languages use integer vectors/arrays.
Input is one word and output one number.

Do not count only the longest palindrome at an endpoint. Include single
letters and both center parities. Do not let an empty even palindrome
contribute. The right interval for an even center ends at `c−1`, unlike
the odd case. Pair `E[j]` with `S[j+1]`, not `S[j]`, and skip the outer
boundaries. Do not deduplicate equal text or restrict to pairs covering
the whole word. A one-letter input has answer zero. Perform the cast
before multiplication, not after an overflowing 32-bit product.

The simple Python file runs on PyPy. Its current exact-source Accepted #11322167 is 0.203 s / 7200 KB, matching the table; optimized #11318375 has its separate 0.218 s / 7120 KB pair. The earlier CPython 3.12 attempt timed out on judge test 49. Earlier prose quoted 0.234 s without a binding to the current source; retain that only as an older quotation, not the current Accepted result.

## Optimized solutions

Go keeps two Manacher passes and two endpoint-difference arrays, but uses three int32 arrays instead of the simple Go file's native-int arrays (64-bit int on the judged x64 target). This halves the element width. It folds both prefix accumulations into the boundary-product loop instead of first writing every full endpoint count back to the arrays. Input uses a fixed 300002-byte array rather than a growing ioutil.ReadAll allocation. Time and space remain O(n).

Go submission 11318179 took 0.031 s and used 5284 KB. The simple version took 0.031 s and used 9872 KB.

Outside the constant/alternating shortcuts, optimized Rust makes four Manacher passes: two form only the ending-count differences, then two enumerate the intervals of possible starts. It stores no separate starting-count array. Let P(t)=sum(E[j] for j<t). A right palindrome starting at s>=1 contributes E[s−1], so a center with start interval [l,r] contributes P(r)−P(max(l−1,0)). The ending prefix totals are stored as low 32-bit words with full 64-bit checkpoints every 4096 positions; between an anchor and an index the increase is at most 4095·300000=1228500000<2^32, allowing exact reconstruction by wrapping subtraction. Radii use low 16-bit words plus two high bits each, enough for the maximum 150000. The extra passes trade arithmetic for memory, still O(n) time and space. Accepted #11322337 measured 0.031 s / 2832 KB versus simple #11322097 at 0.031 s / 4580 KB.

Rust counts constant and strictly alternating strings directly, using the sets of possible palindrome lengths.

PyPy applies direct formulas to constant and alternating strings. Submission 11318375 took 0.218 s and used 7120 KB.

Java applies direct formulas to constant and alternating strings. Submission 11318382 took 0.093 s and used 6404 KB.

**Timus submissions for the simple versions**

G++ 13.2 x64 №11321876 · Go 1.14 x64 №11322094 · Java 1.8 №11318388 · Rust 1.75 x64 №11322097 · PyPy 3.10 x64 №11322167.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|---|
| [2060_strings.cpp](2060_strings.cpp) | G++ 13.2 x64 | strings | O(n) | AC | 0.015 s | 4248 KB | 11321876 |
| [2060_strings.go](2060_strings.go) | Go 1.14 x64 | strings | O(n) | AC | 0.031 s | 9872 KB | 11322094 |
| [2060_strings.java](2060_strings.java) | Java 1.8 | strings | O(n) | AC | 0.125 s | 5128 KB | 11318388 |
| [2060_strings.py](2060_strings.py) | PyPy 3.10 x64 | strings | O(n) | AC | 0.203 s | 7200 KB | 11322167 |
| [2060_strings.rs](2060_strings.rs) | Rust 1.75 x64 | strings | O(n) | AC | 0.031 s | 4580 KB | 11322097 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|---|
| [2060_strings_optimized.go](2060_strings_optimized.go) \* | Go 1.14 x64 | strings | O(n) | AC | 0.031 s | 5284 KB | 11318179 |
| [2060_strings_optimized.py](2060_strings_optimized.py) | PyPy 3.10 x64 | strings | O(n) | AC | 0.218 s | 7120 KB | 11318375 |
| [2060_strings_optimized.java](2060_strings_optimized.java) | Java 1.8 | strings | O(n) | AC | 0.093 s | 6404 KB | 11318382 |
| [2060_strings_optimized.rs](2060_strings_optimized.rs) \* | Rust 1.75 x64 | strings | O(n) | AC | 0.031 s | 2832 KB | 11322337 |

\* Accepted. The retained Go/Rust markers concern unknown numerical rankings: complete cached tables contain no eligible rivals even after same-language compiler fallback. Their optimized files #11318179 and #11322337 have existing source-bound qualitative approvals against C++ #11321876 through model-assisted review with manual batch adjudication. This assigns no numerical place and does not claim earlier independent individual proofs. Unknown ranking alone neither adds nor removes a marker.
