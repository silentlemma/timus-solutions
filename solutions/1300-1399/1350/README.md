# 1350. Canteen

[Timus 1350](https://acm.timus.ru/problem.aspx?space=1&num=1350) · difficulty 384 · implementation

Original problem by Pavel Egorov, from the School Championship, March 2005.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

A menu has N ≤ 100 products, and the meal of the day is made of M
different ones of them, nobody knows which. K + 1 ≤ 101 students eat it;
for each the products that are dangerous for them are known. The first
student ate and was fine. For each of the other K students print `YES`
if the meal is surely harmless for them, `NO` if it surely holds
something dangerous for them, and `MAYBE` if both can be.

Time limit: 1 second. Memory limit: 64 MB.

## Input

The first line contains integer N (1 ≤ N ≤ 100), followed by N separate lines containing nonempty case-sensitive menu names of at most 40 Latin letters or digits. The next line contains integer K (1 ≤ K ≤ 100). Each of the next K+1 student blocks starts with a separate line containing Ni (0 ≤ Ni ≤ N), followed by Ni separate lines naming dangerous products from the menu. Block zero describes the student who ate safely. The final line contains M (0 ≤ M ≤ N), the number of different products in the meal.

## Output

K lines with `YES`, `NO` or `MAYBE`, in the order of the K student blocks after block zero. Answer line i concerns student i+1.

## Checking

Repository tests compare the output tokens exactly; whitespace between tokens is insignificant.

## Examples

### Example 1

Input:

```
5
Apple
Bread
Cocoa
Dill
Egg
3
1
Egg
1
Egg
3
Apple
Bread
Cocoa
1
Dill
2
```

Output:

```
YES
NO
MAYBE
```

## Solution

Since the first student was fine, none of that student's dangerous
products is in the meal: the meal is some M products of the rest, the
safe set S. For another student with dangerous products D:

- if M = 0, or no product of S is in D, every possible meal is harmless:
  `YES`;
- if fewer than M products of S are outside D, every meal of M products
  must take one from D: `NO`;
- otherwise a meal can avoid D and another can include it: `MAYBE`.

See the optimized discussion and complexity tables for input work, hash worst cases and retained storage.

Pitfalls:

- with M = 0 nothing is eaten and everyone is fine (test 02);
- names are case-sensitive: `Milk` and `milk` are two products (test 04);
- dangerous products outside S do not matter, since they cannot be in
  the meal.

The answers were compared with trying every possible meal on 400 random
canteens of up to 6 products.

## Optimized solutions

The compact C++, Go and Rust versions assign an index to each menu product and retain only per-product state and per-student dangerous counts. A last-seen student index removes duplicate mentions within a list. C++ and Rust search sorted names; Go uses a hash map. Let L ≤ 40 be the maximum name length, T the total dangerous-name mentions, I the input bytes and B fixed buffers. Compact storage is O(NL+N+K+B). Sorted lookup takes O(I+(N+T)L log(N+1)+K) time. Go has expected O(I+N+T+K) time and conservative collision worst case O(I+(N+T)NL+K). The separate Java bitset version maps P distinct names to IDs and stores W = ceil(P/64) words per student. Its open-addressed dictionary compares full names on collision and is allocated from N before deduplication. Expected time is O(I+(K+1)W+N); auxiliary space is O(N+PL+(K+1)W+K+B), including that dictionary allocation. Collisions may worsen lookup time without changing answers. The slower additional buffered Java version is preserved privately; readable basic Java remains for teaching and does not claim fast admission.

## Language notes

The basic implementations preserve straightforward sets and readable classification logic; a conservative retained-storage bound is O(I+(N+T)L+K). Basic Python already supplies qualifying coverage. Basic Java is a correct teaching source; its separate bitset implementation supplies qualifying coverage. Optimized Rust has no eligible foreign rivals and uses an explicit source-bound algorithm approval against the Accepted optimized C++ reference. Its numerical rank remains unknown and is not invented. All actual measurements remain paired in the tables. Apply the shared [rating criteria](../../../docs/RATING_CRITERIA.md), including sparse cohorts, the time tick and memory exemption strictly below 1024 KB.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1350_implementation.cpp](1350_implementation.cpp) | G++ 13.2 x64 | implementation | O(I+NK log(N+1)) | AC | 0.062 s | 1344 KB | 11285155 |
| [1350_implementation.go](1350_implementation.go) | Go 1.14 x64 | implementation | Expected O(I+NK); worst O(I+N^2 K) | AC | 0.031 s | 2156 KB | 11285156 |
| [1350_implementation.java](1350_implementation.java) | Java 1.8 | implementation | Expected O(I+NK); worst O(I+N^2 K) | AC | 0.140 s | 6524 KB | 11285160 |
| [1350_implementation.py](1350_implementation.py) | Python 3.12 x64 | implementation | Expected O(I+NK); worst O(I+N^2 K) | AC | 0.078 s | 2240 KB | 11285157 |
| [1350_implementation.rs](1350_implementation.rs) | Rust 1.75 x64 | implementation | Expected O(I+NK); worst O(I+N^2 K) | AC | 0.015 s | 1560 KB | 11285161 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1350_implementation_optimized.cpp](1350_implementation_optimized.cpp) | G++ 13.2 x64 | implementation | O(I+(N+T)L log(N+1)+K) time; O(NL+N+K+B) space | AC | 0.015 s | 428 KB | 11345806 |
| [1350_implementation_optimized.go](1350_implementation_optimized.go) | Go 1.14 x64 | implementation | Expected O(I+N+T+K); worst O(I+(N+T)NL+K); O(NL+N+K+B) space | AC | 0.031 s | 924 KB | 11345808 |
| [1350_implementation_optimized.rs](1350_implementation_optimized.rs) | Rust 1.75 x64 | implementation | O(I+(N+T)L log(N+1)+K) time; O(NL+N+K+B) space | AC | 0.015 s | 212 KB | 11345810 |
| [1350_bitmask_implementation_optimized.java](1350_bitmask_implementation_optimized.java) | Java 1.8 | bitmask, implementation | Expected O(I+(K+1)W+N) time; O(N+PL+(K+1)W+K+B) space | AC | 0.109 s | 448 KB | 11326945 |
