# 1204. Idempotents modulo a product of two primes

[Timus 1204](https://acm.timus.ru/problem.aspx?space=1&num=1204) · difficulty 230 · number_theory

Original problem by Pavel Atnashev, from the Ural State University Team Contest, March 2002.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

A number `x` is an idempotent modulo `n` if `x·x ≡ x (mod n)`. For up to
1000 values `n < 10⁹`, each the product of two different primes `p` and
`q`, list all idempotents from `0` to `n − 1` in increasing order.

Time limit: 1 second. Memory limit: 64 MB.

## Input

The first line contains integer k, 1 ≤ k ≤ 1000. Each of the next k lines contains n < 10⁹, guaranteed to be the product of two distinct primes.

## Output

For each test, its idempotents on one line in increasing order.

## Checking

Compare output tokens; extra whitespace does not matter.

## Examples

### Example 1

Input:

```
3
14
65
143
```

Output:

```
0 1 7 8
0 1 26 40
0 1 66 78
```

## Solution

`x(x − 1) ≡ 0 (mod pq)` means each of `p` and `q` divides `x` or
`x − 1`, so modulo each prime `x` is 0 or 1. By the Chinese remainder
theorem that gives exactly four idempotents: 0, 1, the number that is 1
modulo `p` and 0 modulo `q`, and the number that is 0 modulo `p` and 1
modulo `q`. The third is `x = q·(q⁻¹ mod p)`, the inverse coming from the
extended Euclidean algorithm, and the fourth is `n + 1 − x`, since the
two add up to 1 modulo both primes.

To split `n`, try the primes up to `√10⁹ < 31623`, found once with a
sieve; the smaller factor is among them. About 3400 divisions per test
at most.

Let R = 31623, P = π(R), and N be the largest modulus. In the fixed-word arithmetic model, trial versions take O(R log log R + k(π(√N) + log N)): sieve once, trial division, then extended Euclid. Sieve and primes use O(R + P) storage. The Java base retains O(k log N) output characters; basic Rust keeps input text and parsed integers, while basic Python keeps split tokens and a slice of references and converts one integer at a time, adding O(I + k log N) storage for I input bytes. Java optimized reserves a fixed maximum-batch output array. Streaming C++/Go/optimized Rust do not retain all answers. These bounds include preprocessing and distinguish live input/output from the factorization state.

For the Python product tree, S = 25 primes up to 100 are tested first; the remaining primes form t blocks of B = 64. Let L be the bit length of their total product, h = 1 + ceil(log₂ t), and b ≤ 30 the modulus bit length. Construction includes the sieve, all leaf products and all internal multiplications. With M(u,v) the cost of multiplying u- and v-bit integers, the product work is the sum of M over those multiplications. Each query performs at most S small trials, h GCDs whose larger operand can have L bits, B leaf trials, and a b-bit modular inverse. Thus O(log P) counts GCD calls, not bit time. Under schoolbook multiplication/division and elementary Euclid, conservative bit bounds are O(L²h) for products and O(h(Lb + b³) + (S+B)b²) per query. These describe that arithmetic model, not a claimed CPython kernel or tight bound. Retained products occupy O(Lh) bits across levels, plus O(P) prime references and O(kb) answer characters; include arithmetic-routine workspace. Sieve peak space remains O(R).

Pitfalls:

- the two nontrivial idempotents must be printed in increasing order,
  and either may be the smaller;
- only the smaller factor has to be found by trial division; the larger
  one, up to `5·10⁸`, is just `n / p`;
- `p` can be as small as 2.

## Optimized solutions

CRT reconstruction is unchanged. Java uses a primitive prime array, integer trial divisions and bounded ASCII output instead of boxed primes and a shared StringBuilder. Python uses a prime-product tree: a GCD tests an entire block, and nontrivial factors are routed down to smaller blocks. At a leaf, ordinary trial division finishes the split. Every returned divisor is verified exactly; there is no probabilistic factorization assumption. Product-tree construction and big-integer GCD/multiplication costs must be counted, rather than treating each large-number operation as constant time.

## Language notes

Optimized Rust marks odd composites, stores primes in u16 and streams each query. With no eligible Rust comparison, the algorithm was checked directly. The distinct primes guarantee that the modular inverse exists.

On the same CPython version, the product tree ran faster than trial division but used more memory. It retains intermediate products to narrow the search for a factor. The recorded memory crossed the 1024 KB threshold, so both measures count for this version.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1204_number_theory.cpp](1204_number_theory.cpp) | G++ 13.2 x64 | number_theory | O(R log log R + k(π(√N) + log N)) | AC | 0.031 s | 228 KB | 11283581 |
| [1204_number_theory.go](1204_number_theory.go) | Go 1.14 x64 | number_theory | O(R log log R + k(π(√N) + log N)) | AC | 0.031 s | 1320 KB | 11283582 |
| [1204_number_theory.java](1204_number_theory.java) | Java 1.8 | number_theory | O(R log log R + k(π(√N) + log N)) | AC | 0.171 s | 1088 KB | 11283585 |
| [1204_number_theory.py](1204_number_theory.py) | Python 3.12 x64 | number_theory | O(R log log R + k(π(√N) + log N)) | AC | 0.312 s | 1016 KB | 11283583 |
| [1204_number_theory.rs](1204_number_theory.rs) | Rust 1.75 x64 | number_theory | O(R log log R + k(π(√N) + log N)) | AC | 0.015 s | 268 KB | 11283586 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1204_number_theory_optimized.java](1204_number_theory_optimized.java) | Java 1.8 | number_theory | O(R log log R + k(π(√N) + log N)) | AC | 0.109 s | 484 KB | 11309381 |
| [1204_number_theory_trees_optimized.py](1204_number_theory_trees_optimized.py) | Python 3.12 x64 | number_theory, trees | O(R log log R + build + k·query); see bit bounds | AC | 0.093 s | 1084 KB | 11309380 |
| [1204_number_theory_optimized.rs](1204_number_theory_optimized.rs) | Rust 1.75 x64 | number_theory | O(R log log R + k(π(√N) + log N)) | AC | 0.015 s | 92 KB | 11325500 |
