# 1486. Equal Squares

[Timus 1486](https://acm.timus.ru/problem.aspx?space=1&num=1486) · difficulty 620 · hashing

Original problem by Vladimir Yakovlev, from the Ural State University Championship, October 7, 2006.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

In an N × M matrix of lowercase letters (1 ≤ N, M ≤ 500), find the
largest K such that two different K × K squares (they may overlap, but
not coincide) are equal, and print K and their top-left corners, or 0
if no two cells are equal.

Time limit: 2 seconds. Memory limit: 128 MB.

## Input

N and M, then N rows of M letters.

## Output

K, then the two corners as row and column, or just 0. Coordinates are 1-based: the top-left matrix cell is (1, 1). Any valid maximum pair is accepted.

## Checking

The repository checker requires the largest K from the reference. For K = 0 it accepts only that one integer. Otherwise it requires exactly five integers: K and two distinct 1-based top-left corners. Both K-by-K squares must stay inside the matrix and match letter for letter. Any valid maximum pair is accepted; it need not match the reference coordinates.

## Examples

### Example 1

Input:

```
3 5
abcab
defde
abcab
```

Output:

```
2
1 1
1 4
```

## Solution

Two different equal K × K squares contain two different equal
(K − 1) × (K − 1) squares, their top-left parts. So whether a pair of
size K exists is monotone in K, and binary search finds the largest K
in about nine checks.

A check hashes every K × K square in `O(NM)`: a rolling hash over each
row gives the hash of every window of K letters, and a second rolling
hash, with another base, runs down each column over those row hashes.
Equal squares give equal hashes. The hashes are sorted, and matching
keys are checked letter by letter. This prevents false matches, but
collisions may hide a pair. Without collisions,
`O(NM log(NM) log min(N, M))`.

Let P = NM, L = min(N, M), and Q = (N-K+1)(M-K+1) for one tested size. The rolling-hash C++, simple Go, Java and Rust implementations retain O(P) auxiliary words. With the usual O(Q log(Q+1)) sort cost and no failed collision comparisons, their total time is O(P log(P+1) log(L+1)). This is a qualified practical bound, not a deterministic worst-case claim.

C++, simple Go and Rust compare at most Q adjacent-key pairs per size; each direct square comparison can inspect K² cells. Java instead scans the complete Q-key array once for each distinct repeated key it investigates. If it investigates D such keys, that adds O(DQ) work beyond hashing, sorting and O(QK²) direct verification. Both effects, including possible quadratic primitive sorting in Java, fit a conservative O(P² log(L+1)) worst-case bound for these implementations. Checking letters prevents false positives; fixed modular-hash collisions can still hide a true pair, as noted above.

Optimized Go uses exact four-corner classes, O(P) auxiliary words and O(log(L+1)) refinement/search passes. Expected O(1) probing gives O(P log(L+1)) time; fixed deterministic mixing does not guarantee that probe bound. A clustered linear-probing table can require O(P) probes per candidate, giving O(P² log(L+1)) worst-case time without affecting exact equality.

Python also uses exact classes, but initializes a direct table of B = 2^20 entries for two-by-two blocks and calls `extend` on selected matching pairs. Let E be the total character-copy/comparison work in those calls. Expected constant-time probing gives O(B + P log(L+1) + E) time; a conservative deterministic bound is O(B + P² log(L+1) + E). At most O(log(L+1)) extensions each use O(L² log(L+1)) character work, so E = O(L² log²(L+1)) is a safe upper bound. Auxiliary space is O(B + P): the grid, current/next labels, active positions and tables; extension slices use at most O(L) temporary bytes. Dropping singleton classes and early extension often reduce actual work but do not remove these terms.

Pitfalls:

- the two squares may overlap, as in a chessboard, where the best
  squares are one step apart (test 07);
- if no letter repeats, the answer is 0 alone (tests 02, 03, 05);
- a square matrix of one letter allows only K = N − 1, since two N × N
  squares would coincide; a longer one allows min(N, M) (gen4, test 06).

## Optimized solutions

Go labels squares by their four corner classes, as the Python solution does. Its open-addressing table compares all four labels, so a hash collision does not merge different classes. Submission 11317159 took 0.062 s and used 6296 KB, versus 0.734 s and 27468 KB for the base.

## Language notes

- The other languages pack two hashes modulo 10⁹ + 7 and 998244353 into
  one 64-bit key.

- Python labels squares exactly instead of hashing them. Every 2 × 2
  square gets the number of its class, a square of size 2s gets the
  class of its four corner squares of size s, and squares whose class
  has one member are dropped, since no larger repeated square has them
  as a corner. After the largest size p = 2ʲ with a repeat, a binary
  search between p and 2p labels each K × K square by its four corners
  of size p, which overlap and cover it. The classes live in
  open-addressing tables over flat arrays that compare all four labels,
  so no collision can give a wrong answer. It runs under PyPy, 0.41 s
  and 21 MB on the judge; earlier versions with rolling hashes exceeded
  the 2 s limit on the judge's tests 10 and 23, and one with a
  dictionary per group exceeded the 128 MB on test 23.

**Timus submissions for the simple versions**

G++ 13.2 x64 №11321843 · Java 1.8 №11321844 · PyPy 3.10 x64 №11322025 · Rust 1.75 x64 №11321847.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|---|
| [1486_hashing.cpp](1486_hashing.cpp) | G++ 13.2 x64 | hashing | O(P log(P+1) log(L+1)) typical; O(P² log(L+1)) worst | AC | 0.234 s | 7908 KB | 11321843 |
| [1486_hashing.go](1486_hashing.go) | Go 1.14 x64 | hashing | O(P log(P+1) log(L+1)) typical; O(P² log(L+1)) worst | AC | 0.734 s | 27468 KB | 11322053 |
| [1486_hashing.java](1486_hashing.java) | Java 1.8 | hashing | O(P log(P+1) log(L+1)) typical; O(P² log(L+1)) worst | AC | 0.656 s | 17868 KB | 11321844 |
| [1486_hashing.py](1486_hashing.py) | PyPy 3.10 x64 | hashing | O(B + P log(L+1) + E) expected; see bounds | AC | 0.421 s | 20876 KB | 11322025 |
| [1486_hashing.rs](1486_hashing.rs) | Rust 1.75 x64 | hashing | O(P log(P+1) log(L+1)) typical; O(P² log(L+1)) worst | AC | 0.156 s | 7960 KB | 11321847 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|---|
| [1486_hashing_optimized.go](1486_hashing_optimized.go) | Go 1.14 x64 | hashing | O(P log(L+1)) expected; O(P² log(L+1)) worst | AC | 0.062 s | 6296 KB | 11317159 |
