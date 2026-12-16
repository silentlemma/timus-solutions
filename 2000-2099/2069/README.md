# 2069. The best route with at most two turns

[Timus 2069](https://acm.timus.ru/problem.aspx?space=1&num=2069) · difficulty 226 · greedy

Original problem by Oleg Merkurev, prepared by Alexander Borzunov, from the Ural Regional Team Programming Contest 2015.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

A city is a grid of n vertical and m horizontal streets, and every street
has its own popularity. A route goes along the streets from the upper
left corner to the lower right one, and its coolness is the smallest
popularity among the streets on which it covers a non-zero distance. Find
the largest possible coolness. The limits are 1 second and 64 MB.

## Input

The first line gives integers n and m (2 ≤ n, m ≤ 10⁵). The next n lines give vertical street popularities from left to right, then m lines give horizontal street popularities from top to bottom. Each line contains one integer from 1 to 10⁹.

## Output

The largest coolness.

## Checking

The local checker normalizes line endings and ignores trailing whitespace. Leading spaces and extra tokens matter.

## Examples

### Example 1

Input:

```
3 3
4
2
8
3
11
2
```

Output:

```
4
```

### Example 2

Input:

```
4 4
7
19
6
13
17
4
5
16
```

Output:

```
16
```

## Solution

Let v₁ … vₙ be the vertical streets and h₁ … hₘ the horizontal ones; the
route starts where v₁ meets h₁ and ends where vₙ meets hₘ. Its first
step goes along v₁ or h₁, and its last step along vₙ or hₘ, so there are
four cases.

- It starts on v₁ and ends on hₘ. The coolness is at most min(v₁, hₘ),
  and going down v₁ and then right along hₘ reaches it.
- It starts on h₁ and ends on vₙ: at most min(h₁, vₙ), reached by going
  right and then down.
- It starts on h₁ and ends on hₘ. To change rows the route must move
  along some vertical street, so the coolness is at most
  min(h₁, max v, hₘ). Going right along h₁ to the best vertical street,
  down it and right along hₘ gives at least this value.
- It starts on v₁ and ends on vₙ: symmetrically min(v₁, max h, vₙ).

Every path is bounded above by one of these four values. Conversely each construction gives at least its value. If the best intermediate street is on the boundary, skip any zero-length segment. This may change the endpoint case and only improves the guarantee. The largest of the four values is therefore optimal and takes O(n+m) time to find.

Let I be the input text length and T the longest input line. All implementations take O(I+n+m) time; bounded decimal popularities give the usual O(n+m) bound. The simple C++, Go and Java versions store both street arrays, using O(n+m) auxiliary space. Simple Python and Rust also retain the input text or tokens, so use O(I+n+m) space.

In own example 1, the one-turn bounds are min(4,2)=2 and min(3,8)=3. Going down v₁=4, right along h₂=11 and down v₃=8 attains 4. In own example 2, going right on h₁=17, down v₂=19 and right on h₄=16 attains 16.

## Optimized solutions

A route of value at least x needs a street of each direction with value at least x, and at least one such street incident to each corner. These conditions suffice. If the chosen corner streets are perpendicular they meet. Otherwise connect them with any qualifying street of the other direction. A zero-length segment can be skipped. Thus the answer is the minimum of the two directional maxima and the two corner maxima. Streaming only the first, last and maximum value of each direction suffices.

## Language notes

C++, Go, Java and Rust use fixed buffers and O(1) auxiliary space for the streaming versions. Python reads one street per line, taking O(T) space. It computes the maximum of the interior lines with islice and map, using zero for an empty interior because all popularities are positive. Each streaming version reduces recorded memory.

Rust carries unfinished decimal tokens across 32 KiB reads and treats EOF as a separator for the final value. Its recorded time ties the basic version. The other four streaming implementations recorded lower times. The timings are individual observations.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [2069_greedy.cpp](2069_greedy.cpp) | G++ 13.2 x64 | greedy | O(I+n+m) time; O(n+m) space | AC | 0.156 s | 964 KB | 11309218 |
| [2069_greedy.go](2069_greedy.go) | Go 1.14 x64 | greedy | O(I+n+m) time; O(n+m) space | AC | 0.062 s | 5704 KB | 11294438 |
| [2069_greedy.java](2069_greedy.java) | Java 1.8 | greedy | O(I+n+m) time; O(n+m) space | AC | 0.140 s | 1260 KB | 11309219 |
| [2069_greedy.py](2069_greedy.py) | Python 3.12 x64 | greedy | O(I+n+m) time; O(I+n+m) space | AC | 0.125 s | 21628 KB | 11309220 |
| [2069_greedy.rs](2069_greedy.rs) | Rust 1.75 x64 | greedy | O(I+n+m) time; O(I+n+m) space | AC | 0.015 s | 6308 KB | 11309221 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [2069_greedy_optimized.cpp](2069_greedy_optimized.cpp) | G++ 13.2 x64 | greedy | O(I+n+m) time; O(1) space | AC | 0.015 s | 84 KB | 11308572 |
| [2069_greedy_optimized.go](2069_greedy_optimized.go) | Go 1.14 x64 | greedy | O(I+n+m) time; O(1) space | AC | 0.031 s | 1020 KB | 11308575 |
| [2069_greedy_optimized.java](2069_greedy_optimized.java) | Java 1.8 | greedy | O(I+n+m) time; O(1) space | AC | 0.109 s | 404 KB | 11308581 |
| [2069_greedy_optimized.py](2069_greedy_optimized.py) | Python 3.12 x64 | greedy | O(I+n+m) time; O(T) space | AC | 0.093 s | 452 KB | 11341724 |
| [2069_greedy_optimized.rs](2069_greedy_optimized.rs) | Rust 1.75 x64 | greedy | O(I+n+m) time; O(1) space | AC | 0.015 s | 232 KB | 11341856 |
