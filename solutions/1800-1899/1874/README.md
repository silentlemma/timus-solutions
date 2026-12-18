# 1874. Largest quadrilateral against perpendicular axes

[Timus 1874](https://acm.timus.ru/problem.aspx?space=1&num=1874) · difficulty 199 · geometry

Original problem by Fedor Fominykh, from the Ural Regional Team Programming Contest 2011.

**English** · [Русский](README.ru.md) · [中文](README.zh.md) · [Español](README.es.md)

## Task

Two adjacent sides of a quadrilateral lie on the positive coordinate rays and meet at the origin. The other sides have fixed lengths a and b. Find the largest possible area. The available vertical segment is longer than a+b. The limits are 0.5 s and 64 MB.

## Input

One line contains two integers a and b with 1 ≤ a,b ≤ 10000.

## Output

The largest area, with at least six digits after the decimal point.

## Checking

The local float:1e-6 checker expects one finite number within 10⁻⁶·max(1, |expected|) of the reference. The output must still include at least six fractional digits.

## Examples

### Example 1

Input:

```
3 4
```

Output:

```
14.735281374
```

## Solution

Let c join the two nonzero vertices on the axes. For angle t between sides a and b, the cosine law gives c² = a²+b²−2ab cos t. The right triangle at the origin has area at most c²/4, with equality for equal legs. Adding the other triangle gives an upper bound even for a concave shape.

The bound is (a²+b²+2ab(sin t−cos t))/4. Since sin t−cos t ≤ √2 with equality at 135°, the answer is (a²+b²+2√2·ab)/4. Take both legs equal to c/√2, below the height limit since c ≤ a+b. Place the other triangle across c from the origin. Its two base angles are acute, so the altitude lands inside c and the outward displacement increases both coordinates. Thus the bound is attainable. For 3 and 4 the result is 25/4+6√2.

## Optimized solutions

Go uses system calls with fixed buffers and rounds the area to millionths. Java reuses a 32-byte buffer for input and output. It scales the square sum by 250000 exactly in long and rounds only the term ab·10⁶/√2. The square sum fits int (≤ 2·10⁸), and the scaled area is below 1.21·10¹⁴. Both print six fractional digits. The extra parsing and formatting code reduces measured memory in both languages and recorded time in Java. Go ties its basic version on time.

## Language notes

The formula uses O(1) time and space. Reading I bytes costs O(I) time. Basic versions print nine decimal places and may buffer the input, as in Rust.

## Solutions

### Simple

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1874_geometry.cpp](1874_geometry.cpp) | G++ 13.2 x64 | geometry | O(I) | AC | 0.015 s | 132 KB | 11309209 |
| [1874_geometry.go](1874_geometry.go) | Go 1.14 x64 | geometry | O(I) | AC | 0.031 s | 1136 KB | 11290968 |
| [1874_geometry.java](1874_geometry.java) | Java 1.8 | geometry | O(I) | AC | 0.140 s | 1832 KB | 11290975 |
| [1874_geometry.py](1874_geometry.py) | Python 3.12 x64 | geometry | O(I) | AC | 0.078 s | 452 KB | 11290970 |
| [1874_geometry.rs](1874_geometry.rs) | Rust 1.75 x64 | geometry | O(I) | AC | 0.031 s | 236 KB | 11309210 |

### Optimized

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1874_geometry_optimized.go](1874_geometry_optimized.go) | Go 1.14 x64 | geometry | O(I) | AC | 0.031 s | 304 KB | 11309758 |
| [1874_geometry_optimized.java](1874_geometry_optimized.java) | Java 1.8 | geometry | O(I) | AC | 0.093 s | 344 KB | 11328166 |
