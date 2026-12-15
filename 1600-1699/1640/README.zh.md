# 1640. 覆盖所有点且边界经过至少一点的圆

[Timus 1640](https://acm.timus.ru/problem.aspx?space=1&num=1640) · 难度 178 · geometry

原题作者 Dmitry Ivankov（由 Alexander Ipatov 准备），出自 2008 年 10 月的乌拉尔国立大学中学生竞赛。

[English](README.md) · [Русский](README.ru.md) · **中文** · [Español](README.es.md)

## 任务

给定n个互异格点，均不在原点。构造半径不超过10000米的圆：圆心不同于任意输入点，所有点在圆内或圆周上，至少一点在圆周上。不要求最小半径。任意合法圆心与半径均可，保证有解。

时间限制：1秒。内存限制：64MB。

## 输入

首行n，1≤n≤100。随后n行各含整数坐标x、y，单位米，|x|,|y|≤1000。各点互异且不含(0,0)。

## 输出

圆心和半径，精度 10⁻⁹。任何合法答案都被接受。

## 评测方式

检查器接受与所有给定点不同的任意圆心。它读取三个有限的 ASCII 十进制数，以 10⁻⁹ 的绝对容差检查半径上限、覆盖和边界接触。负半径无效。

## 样例

### 样例 1

输入：

```
5
3 4
-3 4
0 -5
1 1
-2 0
```

输出：

```
0 0 5
```

### 样例 2

输入：

```
2
1 1
-1 -1
```

输出：

```
0 0 1.4142135624
```

## 解法

选择保证不在输入中的原点为圆心，半径取最远点距离。最远点在边界，其他点在内部或边界。半径最多1000·√2<10000，故总是合法。一次扫描为O(n)数值工作；读取I字节原始文本另需O(I)解析。不需要最小覆盖圆，其圆心可能恰是输入点。

## 优化解法

Java 用 4096 字节缓冲区读取有符号整数，仍使用 Math.hypot 和固定区域格式。Rust 用 C 输入函数读取整数，取 x²+y² 的最大值后只开一次平方根。距离平方至多 2 000 000，转为 binary64 后仍精确。两种版本的耗时和内存都减少。

## 各语言说明

基础 C++、Go 和 Java 使用常量数值状态和输入输出缓冲区。Python 保留输入和字段，占 O(I)，基础 Rust 存文本和数值占 O(I+n)。紧凑版使用常量状态及库缓冲区。输出十位小数时舍入误差低于要求的容差。

## 解答

### 简单版本

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1640_geometry.cpp](1640_geometry.cpp) | G++ 13.2 x64 | geometry | O(n) | AC | 0.015 s | 148 KB | 11288466 |
| [1640_geometry.go](1640_geometry.go) | Go 1.14 x64 | geometry | O(n) | AC | 0.015 s | 1112 KB | 11288467 |
| [1640_geometry.java](1640_geometry.java) | Java 1.8 | geometry | O(n) | AC | 0.140 s | 2032 KB | 11288469 |
| [1640_geometry.py](1640_geometry.py) | Python 3.12 x64 | geometry | O(n) | AC | 0.078 s | 488 KB | 11288468 |
| [1640_geometry.rs](1640_geometry.rs) | Rust 1.75 x64 | geometry | O(n) | AC | 0.062 s | 268 KB | 11304017 |

### 优化版本

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1640_geometry_optimized.java](1640_geometry_optimized.java) | Java 1.8 | geometry | O(n) | AC | 0.093 s | 916 KB | 11307283 |
| [1640_geometry_optimized.rs](1640_geometry_optimized.rs) | Rust 1.75 x64 | geometry | O(n) | AC | 0.031 s | 96 KB | 11325103 |
