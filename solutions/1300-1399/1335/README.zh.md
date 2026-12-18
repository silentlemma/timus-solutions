# 1335. 相邻平方数之间的约数

[Timus 1335](https://acm.timus.ru/problem.aspx?space=1&num=1335) · 难度 182 · math

原题作者 Den Raskovalov，出自 2004 年 10 月 16 日第十届斯维尔德洛夫斯克州中学生团体程序设计锦标赛。

[English](README.md) · [Русский](README.ru.md) · **中文** · [Español](README.es.md)

## 任务

给定 N（2 ≤ N ≤ 30 000），求三个不同的整数 A、B、C，都在 N² 到 (N + 1)²（含两端）之间，使 A² + B² 能被 C
整除；若不存在则输出 `No solution`。任何这样的三元组都被接受。

时间限制：0.5 秒。内存限制：64 MB。

## 输入

一个整数 N（2 ≤ N ≤ 30000）。

## 输出

A、B 和 C，或 `No solution`。

## 检查

仓库检查器要求恰好三个互异整数 A,B,C，位于 [N²,(N+1)²]，并检查 (A²+B²) mod C=0。三元组总存在，不接受 No solution。

## 样例

### 样例 1

输入：

```
5
```

输出：

```
25 31 26
```

### 样例 2

输入：

```
2026
```

输出：

```
4104676 4106703 4104677
```

## 解法

令 C = N²+1，A = N²，B = C+N。模 C 有 A ≡ −1、B ≡ N，因此 A²+B² ≡ 1+N² ≡ 0。由 N² = A < C < B < (N+1)² 可知所有输入都有解。输出最大值为 900030001。只有检查器需计算平方和，它可能超出 32 位但在有符号 64 位内。回归测试验证范围内的每个 N。

## 优化解法

Go 直接解析输入字节并把数字写入可复用的输出缓冲区。Java 使用定长字节缓冲区并直接转换三个整数。Rust 使用 C 字节输入输出和小型数字数组。三种版本均减少耗时和内存。

## 各语言说明

在给定限制下，计算和数值状态为 O(1)。读取 I 字节耗时 O(I)，保留完整输入时另需 O(I) 空间。C++ 和 Python 使用基础公式即可。

## 解答

### 简单版本

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1335_math.cpp](1335_math.cpp) | G++ 13.2 x64 | math | O(1) | AC | 0.015 s | 128 KB | 11285027 |
| [1335_math.go](1335_math.go) | Go 1.14 x64 | math | O(1) | AC | 0.031 s | 1064 KB | 11285028 |
| [1335_math.java](1335_math.java) | Java 1.8 | math | O(1) | AC | 0.125 s | 1612 KB | 11285030 |
| [1335_math.py](1335_math.py) | Python 3.12 x64 | math | O(1) | AC | 0.078 s | 392 KB | 11285029 |
| [1335_math.rs](1335_math.rs) | Rust 1.75 x64 | math | O(1) | AC | 0.046 s | 244 KB | 11285032 |

### 优化版本

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1335_math_optimized.java](1335_math_optimized.java) | Java 1.8 | math | O(1) | AC | 0.093 s | 356 KB | 11327452 |
| [1335_math_optimized.rs](1335_math_optimized.rs) | Rust 1.75 x64 | math | O(1) | AC | 0.015 s | 56 KB | 11325094 |
| [1335_math_parsing_optimized.go](1335_math_parsing_optimized.go) | Go 1.14 x64 | math, parsing | O(1) | AC | 0.015 s | 908 KB | 11328885 |
