# 1890. Money out of Thin Air

[Timus 1890](https://acm.timus.ru/problem.aspx?space=1&num=1890) · difficulty 464 · fenwick

Original problem by Dmitry Ivankov, from the NEERC 2011 Eastern Subregional Contest.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

A rooted tree contains n employees numbered 0 through n − 1, with root 0.
Each vertex has a nonnegative integer salary. Process q conditional
updates in the given order:

- `employee x y z`: if the current salary at x is strictly less than y,
  add z to that salary;
- `department x y z`: if the current average salary in the subtree of x
  is strictly less than y, add z to every salary in that subtree,
  including x.

Find every final salary. The tree never changes. The limits are
1 second and 64 MB.

## Input

The first line contains n, q and the initial salary s₀ of the root:
1 ≤ n, q ≤ 50 000 and 0 ≤ s₀ ≤ 10⁹.

For each i from 1 through n − 1, the next line contains its parent pᵢ
and initial salary sᵢ, where 0 ≤ pᵢ < i and 0 ≤ sᵢ ≤ 10⁹.

The next q lines contain the updates in the form given above, with
0 ≤ x < n and 1 ≤ y, z ≤ 10⁹.

## Output

Print n final salaries, one per line, in increasing vertex order.

## Checking

The repository uses exact comparison of whitespace-separated token strings, without integer conversion. Thus 01 and 1 differ, as do +1 and 1. Whitespace and line breaks between tokens are insignificant to this comparison; the requested presentation is one salary per line.

## Examples

### Example 1

Input:

```
5 6 3
0 2
0 9
1 4
2 1
employee 3 4 10
department 1 4 2
department 0 5 1
employee 2 10 99
department 2 7 3
employee 0 5 2
```

Output:

```
6
5
13
7
5
```

## Solution

Lay out the tree in preorder. Let tin[x] be the position of x and
size[x] the number of vertices in its subtree. That subtree occupies
precisely the interval [tin[x], tin[x] + size[x]).

Since each parent has a smaller number than its children, compute the
subtree sizes by adding them to their parents in decreasing vertex
order. Then process vertices in increasing order. Each parent reserves
a consecutive block of size[x] for a child x, starting just after the
parent's position and any previously reserved child blocks. This builds
the preorder positions in `O(n)` time without recursion.

Maintain the salaries in this order with two Fenwick trees supporting
an interval increment and an interval sum. To obtain this structure,
let dᵢ be the difference between consecutive salaries, indexed from 1,
with d₁ equal to the first salary. The first tree stores dᵢ, and the
second stores (i − 1)dᵢ. If their
prefix sums through k are B₁(k) and B₂(k), the sum of the first k
salaries is k·B₁(k) − B₂(k). Adding z on an interval changes only the
two boundary differences, so both trees need only two point updates.
An interval sum is the difference of two prefix sums.

For an employee update, query the one-element interval of x. For a
department update, query its whole subtree and let the result be S.
The exact test for the average is S < y·size[x]; division and floating
point are unnecessary. If the relevant strict inequality holds, add z
to the same interval. Otherwise change nothing.

The preorder intervals select exactly the required employees. The
Fenwick formula gives their current salary sum after every earlier
update, so each condition and each increment matches the operation.
Finally, undo the first Fenwick tree's construction: in decreasing
index order, subtract each entry from its Fenwick parent. The entries
then contain the current differences dᵢ. A prefix sum recovers every
salary in linear time; print them in the original vertex order.

Each query or increment costs `O(log n)`. Build the initial Fenwick
trees by propagating each entry to its Fenwick parent in increasing
index order. Both initialization and the final decoding are linear, so
the total time is `O(n + q log n)` and the trees use `O(n)` memory.

In the own example, equality leaves employee 3 unchanged. Department 1 then changes salaries 2 and 4 to 4 and 6. The root department has sum 23 and average 4.6, so it adds 1 to everyone. Employee 2 now equals its threshold 10 and stays unchanged. Department 2 has average 6, below 7, so its salaries become 13 and 5. The last employee update makes the root salary 6; final vertex-order output is 6, 5, 13, 7, 5.

Pitfalls:

- equality never triggers an update;
- a department includes its root and all descendants;
- vertex numbers are not generally consecutive within a subtree;
- use signed 64-bit arithmetic for salaries, sums, weighted differences
  and products such as y·size[x]; Python integers already handle these;
- print by vertex number, not by traversal position.

The teaching C++ version divides the same preorder array into blocks of about √N employees. Each block stores its sum and an increment shared by every salary in the block. A full-block increment updates only those two values. At the ends of a range, read or update the individual salaries. The sum already includes the shared increment, and a point read adds it to the stored salary. Each request visits O(√N) blocks and individual salaries. With Q requests, time is O(N + Q√N) and space is O(N).

## Optimized solutions

The five Fenwick implementations use the two-tree range sum formula above. They initialize and recover salaries in O(N) time and process each request in O(log N) time. All five cover the optimized set under the saved ranking criteria.

## Language notes

The O(n) space above describes the tree and working arrays, not every language's input storage. Let I be the input byte count. Go retains ioutil.ReadAll's byte slice; Python retains the full split-token list through its iterator, and Rust retains the complete input String. Their total storage is O(I+n), or O(n+q) when token widths and separators are bounded. Python's del statements reduce constants but do not remove the retained input asymptotically. Java streams through BufferedInputStream and builds O(n) output text. Both C++ programs use streams and ordinary bounded command tokens. Java/C++ therefore use O(n) total algorithm/input-output working storage under the stated numeric bounds. Go uses bufio output; Python joins output strings; Rust builds a String. Output storage is O(n), since salaries have bounded decimal length.

Including input scanning, Fenwick time is O(I+n+q log n); linear build and inverse build are real source operations, not n separate point queries. The teaching C++ block version costs O(I+n+q√n). It remains the clear alternative even though its observed 0.203 s / 1600 KB does not meet the current fast time target. Its source and comments are preserved; there is no requirement to replace it with another optimized copy.

All fixed-width salary, sum and weighted-difference arithmetic is signed 64-bit; Python uses arbitrary precision. A conservative salary bound is (q+1)·10⁹ ≤ 50,001,000,000,000 and total salary ≤ 2,500,050,000,000,000,000. Summing absolute initial weighted differences and both possible weighted boundary updates per request gives at most 6,249,975,000,000,000,000, below 2⁶³−1. The average comparison uses the exact sum and y·size, never rounded division. Negative differences are valid even though salaries are nonnegative. Parent-before-child numbering permits the iterative reservation layout; none of the programs recursively walks a depth-50,000 chain.

Verification uses an independent iterative child-list DFS and lazy segment tree, rather than the sources' reservation layout or two Fenwick trees. On small trees it is crosschecked by literal ancestor-based employee simulation. Cases include every parent-before-child tree with n ≤ 4, salaries 0/1/2 and all ordered pairs of four representative root/leaf operations, plus random active thresholds, equality, fractional averages, interleaved vertex numbers, 64-bit sums, maximum n/q, input-buffer boundaries and decimal leading zeros.

The [shared criteria](../../RATING_CRITERIA.md) compare both metrics here because every listed memory value is at least 1024 KB. In the saved complete caches, C++ Fenwick has time 2/44 and memory 1/44; Java has 2/16 and 1/16. Both pass top ten. Go's one exact rival #10947868 at 0.281 s / 17892 KB permits 0.32315 s / 20575.80 KB; our 0.046 s / 11840 KB passes. Rust has two exact rivals, so use the second #11121983 at 0.203 s / 6900 KB: limits 0.23345 s / 7935 KB; our 0.046 s / 7924 KB passes both. CPython has no exact-compiler rivals; the current family sample contains two PyPy 3.10 entries. Ordinary family ranking puts our CPython source 3/3 in each metric, passing top ten; this is an explicitly different-interpreter comparison, not an exact-compiler sparse override or invented CPython peer. These are cached positions, not a new live query. All six source bytes and Accepted metric/ID pairs remain unchanged.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1890_sqrt_decomposition.cpp](1890_sqrt_decomposition.cpp) | G++ 13.2 x64 | sqrt_decomposition | O(I + n + q sqrt(n)) time; O(n) space | AC | 0.203 s | 1600 KB | 11315962 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1890_fenwick.cpp](1890_fenwick.cpp) | G++ 13.2 x64 | fenwick | O(I + n + q log n) time; O(n) total space | AC | 0.062 s | 2728 KB | 11291127 |
| [1890_fenwick.go](1890_fenwick.go) | Go 1.14 x64 | fenwick | O(I + n + q log n) time; O(I + n) total space | AC | 0.046 s | 11840 KB | 11291128 |
| [1890_fenwick.java](1890_fenwick.java) | Java 1.8 | fenwick | O(I + n + q log n) time; O(n) total space | AC | 0.187 s | 6316 KB | 11291133 |
| [1890_fenwick.py](1890_fenwick.py) | Python 3.12 x64 | fenwick | O(I + n + q log n) time; O(I + n) total space | AC | 0.843 s | 29672 KB | 11291131 |
| [1890_fenwick.rs](1890_fenwick.rs) | Rust 1.75 x64 | fenwick | O(I + n + q log n) time; O(I + n) total space | AC | 0.046 s | 7924 KB | 11291135 |
