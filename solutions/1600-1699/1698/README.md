# 1698. Square Country 5

[Timus 1698](https://acm.timus.ru/problem.aspx?space=1&num=1698) · difficulty 640 · number_theory

Original problem by Alex Samsonov, from the Ural SU Contest at the Petrozavodsk Winter Training Camp, February 2009.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

Count the positive integers of at most n digits, without leading zeros,
whose square ends with the number itself, like 76² = 5776.

Time limit: 2 seconds. Memory limit: 64 MB.

## Input

n (1 ≤ n ≤ 2000).

## Output

The count.

## Checking

The manifest uses `judging: tokens`. It compares the single answer token exactly, ignoring separating whitespace and final newlines. Missing or extra tokens, leading zeroes, an added plus sign or a decimal point do not match the stored decimal token; this is not numerical-tolerance checking. The displayed example is our own; the former one is preserved as test 16. Separate checks lift all four residues by trying every next digit and test x²≡x directly, independently of both column carries and CRT inversion.

## Examples

### Example 1

Input:

```
7
```

Output:

```
13
```

## Solution

A d-digit number x qualifies when x² ≡ x (mod 10ᵈ), that is when
x(x − 1) is divisible by both 2ᵈ and 5ᵈ. As x and x − 1 are coprime,
each prime power divides one of them, which gives four residues
modulo 10ᵈ: 0, 1, and the two mixed ones. The mixed residues are the
last d digits of two endless 10-adic numbers, …890625 and …109376.
Their digits other than the last add up to 9 place by place, because
the two numbers sum to 1 (mod 10ᵈ).

So for every length d the candidates are 1 (only when d = 1) and the
two endings of length d, which count when their leading digit, the
d-th digit of the endless number, is not 0. Writing the 5-ending one
as x = Σ xᵢ 10ⁱ, digit d of x² is the sum of xᵢ·xⱼ over i + j = d, plus
the carry from below. A new digit c enters that sum as 2·5·c, a
multiple of 10, so c must be (the other products + carry) mod 10, and
the next carry follows. The 6-ending number has digit 9 − c there, which
counts when c ≠ 9. `O(n²)` digit products, without big integers.

Auxiliary space: teaching C++/Go/Rust retain n low-to-high decimal digits in a growing vector/slice, Java uses int[n], and Python stores n integer-list entries. The convolution uses scalar carry/total values, not an n-by-n product matrix: O(n) digit entries and O(n²) arithmetic work. C++ has four-byte int entries, Java int is four bytes, the current x64 Go int and teaching Rust i64 entries are eight bytes; container spare capacity and Python references/objects add their own constants. Input text and the one small answer need no n-digit output buffer.

The paired Rust alternative always reserves 2000 u32 entries (8000 payload bytes), even for n=1, plus input text and scalars. It groups symmetric products and counts while generating; slices/iterators borrow the array. Element 0 need not store 5 because endpoint contributions are already included through the fixed last digit and carry formula. The Go alternative always reserves 334 uint64 blocks (2672 payload bytes), using six decimal digits per block and one 32-byte array for both input and output. It has O(ceil(n/6)²) block work rather than decimal-column work, with fixed capacities justified by n≤2000.

CRT Java/Python keep a constant number of O(n)-bit integers (5^n,2^n,inverse/product), decimal text/padding and library arithmetic/conversion workspace, rather than a digit-product matrix. Their cost comes from those library routines; large integers cannot be treated as O(1)-sized scalars. Python pads omitted leading zeroes; Java adds their missing positions to the count instead of storing padding. Both count at most 2 n+1≤4001 positive numbers; the answer itself is small.

Pitfalls:

- 1 counts (1² = 1), but 0 is not positive;
- endings with a leading zero, like 0625 for d = 4, do not count
  (test 04);
- the two endless numbers are tied: one is 1 minus the other, so the
  same digit decides both.

Independent local checks construct every decimal-length residue by trying all ten extensions and squaring directly, then count positive numbers of exactly that length. This validates carries, complementary leading-zero exclusions and CRT results without comparing only two implementations of the same recurrence.

## Optimized solutions

The CRT version finds the suffix directly as a multiple of 5ⁿ that is one modulo 2ⁿ. Its partner has complementary higher digits, so both can be counted in one scan. The running time is dominated by modular inversion and large-integer arithmetic. Python 3.12 x64, submission 11318471. Time 0.312 → 0.078 s, memory 440 → 480 KB.

The CRT version finds the suffix directly as a multiple of 5ⁿ that is one modulo 2ⁿ. Its partner has complementary higher digits, so both can be counted in one scan. The running time is dominated by modular inversion and large-integer arithmetic. Java 1.8, submission 11318473. Time 0.125 → 0.109 s, memory 1600 → 1132 KB.

Historical Java comparison: the preceding 0.125 s /1600 KB baseline is an earlier run, not the current teaching source measurement. Current teaching Accepted #11322443 is 0.093 s /1576 KB; CRT Accepted #11318473 is 0.109 s /1132 KB. Relative to this current pair CRT saves memory and is slower in the recorded time; the historical arrow is not evidence of a current speedup.

**Timus submissions for the simple versions**

G++ 13.2 x64 №11322463 · Go 1.14 x64 №11322477 · Java 1.8 №11322443 · Python 3.12 x64 №11322483 · Rust 1.75 x64 №11322488.

Rust groups the two symmetric products in each column and adds their doubled contribution once. It counts valid suffixes as soon as their leading digit is available. Rust 1.75 x64, submission 11318475. Time 0.046 → 0.015 s, memory 228 → 220 KB.

The optimized version lifts the square congruence six decimal digits at a time. The first block is 890625, and the multiplier 218751 inverts 1 − 2·890625 modulo 10⁶, giving each next block from the carry and known products. Go 1.14 x64, submission 11322496. Time 0.015 → 0.015 s, memory 1144 → 800 KB.

## Language notes

Use the shared [rating criteria](../../RATING_CRITERIA.md). C++188 KB compares time only and passes ordinary rank 10/16. Java compares both metrics: teaching time 2/18/memory 9/18 and CRT time 6/18/memory 9/18 both pass top ten. The teaching file can cover Java without an identical optimized copy; its distinct CRT alternative remains.

CPython has nine exact-version rivals: third #11125605 (0.218 s /936 KB), effective time limit 0.25070 s. Both our Python files use less than 1024 KB: CRT 0.078 s passes time alone; teaching 0.312 s misses that limit and remains for clarity/correctness. Ordinary family rank 8/20 cannot replace the sparse comparison. Go has no current-version rival but one older Go 1.3 rival after same-language fallback: ordinary ranks apply, so teaching time 1/2 and memory 2/2 passes both; its 800 KB block alternative passes time alone. Rust has no eligible rival even after fallback; numeric rating stays unknown. Its exact optimized source has a qualitative algorithm approval against the Accepted C++ reference, privately revalidated for this description. Retain its existing asterisk with an unknown-rating explanation, without inventing a measured failure. All source files and paired Accepted measurements remain unchanged.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|---|
| [1698_number_theory.cpp](1698_number_theory.cpp) | G++ 13.2 x64 | number_theory | O(n²) | AC | 0.031 s | 188 KB | 11322463 |
| [1698_number_theory.go](1698_number_theory.go) | Go 1.14 x64 | number_theory | O(n²) | AC | 0.015 s | 1144 KB | 11322477 |
| [1698_number_theory.java](1698_number_theory.java) | Java 1.8 | number_theory | O(n²) | AC | 0.093 s | 1576 KB | 11322443 |
| [1698_number_theory.py](1698_number_theory.py) | Python 3.12 x64 | number_theory | O(n²) | AC | 0.312 s | 440 KB | 11322483 |
| [1698_number_theory.rs](1698_number_theory.rs) | Rust 1.75 x64 | number_theory | O(n²) | AC | 0.046 s | 228 KB | 11322488 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|----------|----------|----------|------------|---------|------|--------|---|
| [1698_number_theory_math.py](1698_number_theory_math.py) | Python 3.12 x64 | number_theory, math | O(n²) | AC | 0.078 s | 480 KB | 11318471 |
| [1698_number_theory_math.java](1698_number_theory_math.java) | Java 1.8 | number_theory, math | O(n²) | AC | 0.109 s | 1132 KB | 11318473 |
| [1698_number_theory_optimized.rs](1698_number_theory_optimized.rs) \* | Rust 1.75 x64 | number_theory | O(n²) | AC | 0.015 s | 220 KB | 11318475 |
| [1698_number_theory_optimized.go](1698_number_theory_optimized.go) | Go 1.14 x64 | number_theory | O(n²) | AC | 0.015 s | 800 KB | 11322496 |

\* Accepted. Rust has no eligible rival, so its numerical rating is unknown. A source-bound qualitative approval is recorded privately; this retained marker does not assert a measured failure.
