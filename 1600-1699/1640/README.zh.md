# 1640. 寒冰之环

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

仓库使用`judging: checker`，不精确比较样例圆。要求恰好三个有限数x、y、r，0≤r≤10000+10⁻⁶。圆心与各输入点距离至少10⁻⁶；所有距离≤r+10⁻⁶，至少一个与r相差≤10⁻⁶。这是本地容差，输出规范另要求10⁻⁹精度。空白及等值数值写法可不同；额外/缺失词元、非有限数和非法圆均失败。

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

Java [1640_geometry_optimized.java](1640_geometry_optimized.java)用可补充的4096字节缓冲读取带符号整数，替代Scanner。仍对每点调用Math.hypot，并用Locale.US的String.format输出十位小数，没有改成自制格式器。#11307283为0.093秒/916KB，教学#11288469为0.140秒/2032KB，历史减少33.57%时间、54.92%内存。这是测量观察，不是另一准入规则。

Rust [1640_geometry_optimized.rs](1640_geometry_optimized.rs)通过C getchar读整数对，以i64精确维护max(x²+y²)，末尾只开一次方。平方和最多2000000，本身及转为f64均精确。C printf输出十位小数，不保存解码输入String或格式化Rust String。数值状态O(1)、时间O(n)，C库缓冲仍存在。#11325103为0.031秒/96KB，教学#11304017为0.062秒/268KB。所有简单源码保留。

## 各语言说明

教学C++/Go/Java流式处理点，仅保留最大半径，数值空间O(1)另加库缓冲。Python保留全部输入词元，O(I)；教学Rust保留完整String和Vec<f64>，O(I+n)。另一个Java有固定4096字节缓冲，仍用固定地区设置的通用格式化。另一个Rust避免整体输入/向量及n次hypot；有符号i64平方和十位小数在范围内安全。

2026年11月18日快照是历史记录：当时无可比Rust对手，不能证明数值名次。没有对手及相对基础版改进均不是当前准入依据。当前缓存中教学C++、Go、Python、Rust达标，两优化版也达标，含Java覆盖。简单Java为清晰性保留，无需满足优化速度目标。采用统一[排名规则](../../RATING_CRITERIA.md)：严格低于1024KB只比时间、小样本/刻度规则，无独立第一名或30%提升准入。七份精确源码、实质注释和成对Accepted指标均不变。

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
