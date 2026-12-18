# 1306. Find the median by retaining the lower half

[Timus 1306](https://acm.timus.ru/problem.aspx?space=1&num=1306) · difficulty 145 · sorting

Original problem from the Second Ural Team Student Programming Championship, Yekaterinburg, April 3–4, 1998.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

Find the median of 1 ≤ N ≤ 250 000 integers from 0 to 2³¹ − 1: the
middle element of the sorted sequence for odd N, and the mean of the two
middle elements for even N. Print it with one decimal.

Time limit: 1 second. Memory limit: 1 MB. The statement allows C, C++
and Pascal; the submit form also offers Rust.

## Input

N, then the N numbers, one per line.

## Output

The median with one decimal.

## Checking

The local `exact` checker normalizes CRLF/LF and removes trailing whitespace from the complete output. It otherwise preserves internal spaces, line breaks and decimal spelling. The programs normally emit one line with the exact median and one decimal digit (`.0` or `.5`); a final newline is conventional, not mandatory.

## Examples

### Example 1

Input:

```
6
12
1
9
4
2
7
```

Output:

```
5.5
```

## Solution

The whole sequence takes 250 000 · 4 bytes, about 1 MB, which is the
entire memory limit. But only the smaller half matters: the median is
the largest, or the mean of the two largest, of the ⌊N/2⌋ + 1 smallest
numbers.

So a max-heap keeps the ⌊N/2⌋ + 1 smallest numbers seen so far, about
500 KB. Each new number either joins it while it is not yet full, or
replaces the top when it is smaller than the top. At the end:

- for odd N the top is the median;
- for even N the top and, after one pop, the new top are the two middle
  elements.

`O(N log N)` worst-case heap work; `O(I+N log N)` including I input
bytes. The active heap holds `⌊N/2⌋+1` elements. Both C++ versions
reserve a fixed 125001-element array (500004 bytes for 32-bit
elements), so their allocated auxiliary space is `O(C+B)` for maximum
capacity C and bounded I/O storage B, not proportional to each actual
small N. Rust reserves only `⌊N/2⌋+1` i32 elements, but also retains
its longest input line H: `O(N/2+H+B)`. Under ordinary bounded-width
lines the variable storage is `O(N)`; all answers use widened sums.

Pitfalls:

- two numbers near 2³¹ − 1 can overflow a signed 32-bit sum (test 04),
  but their sum fits unsigned 32-bit arithmetic; the code uses 64 bits;
- the mean is an integer or ends in .5, so it is printed exactly, without
  floating point (tests 01 and 08);
- C++ streams cost too much memory here, so the program reads with
  `scanf`.

## Optimized solutions

The optimized C++ solution parses the numbers by hand from a 4 KB buffer
instead of `scanf`. It builds the heap of the first ⌊N/2⌋ + 1 numbers at
once with `std::make_heap`, in linear time, instead of pushing them one
by one, and replaces the top with a single downward sift instead of
`pop_heap` followed by `push_heap`: C++ optimized implementation.

### Measured gains

The selected pairs in the tables compare complete Accepted programs. The optimized C++ uses bulk heap construction and one downward sift instead of repeated heap insertions and pop/push replacement; its fixed array capacity is unchanged. Current source-matched time and memory are listed only in the implementation rows. Readable basics remain, and the qualifying Rust basic covers its family without another file. Apply the shared [rating criteria](../../RATING_CRITERIA.md), using time only for candidate memory strictly below 1024 KB.

The selected optimized C++ receipt has both lower time and lower process memory than the basic C++ receipt. The fixed heap capacity is unchanged; these whole-program measurements do not isolate the effect of any single optimization.

## Language notes

- The statement allows only C, C++ and Pascal, but the Timus submit form
  also offers Rust 1.75, so there are C++ and Rust solutions; Go, Python
  and Java cannot be submitted.

The source revisions discussed above have now received their own Accepted results. The solution tables list the final source-matched submission IDs and paired time/memory measurements; earlier observations describe previous revisions. All meaningful simple implementations remain available.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1306_sorting.cpp](1306_sorting.cpp) | G++ 13.2 x64 | sorting | O(N log N) | AC | 0.218 s | 608 KB | 11341075 |
| [1306_sorting.rs](1306_sorting.rs) | Rust 1.75 x64 | sorting | O(N log N) | AC | 0.031 s | 704 KB | 11331103 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1306_sorting_optimized.cpp](1306_sorting_optimized.cpp) | G++ 13.2 x64 | sorting | O(N log N) | AC | 0.031 s | 568 KB | 11304527 |
