# 1756. 最小用工人数

[Timus 1756](https://acm.timus.ru/problem.aspx?space=1&num=1756) · 难度 179 · math

原题作者 Magaz Asanov，出自 2010 年 3 月 13 日第十一届乌拉尔国立大学公开个人赛。

[English](README.md) · [Русский](README.ru.md) · **中文** · [Español](README.es.md)

## 任务

一项工作由 m 人每天全部出勤，需 d₁ 天完成。将相同工作量分配到 d₂ 天，使雇用人数最少。所有人效率相同，允许某天无人工作。

时间限制：0.5 秒。内存限制：64 MB。

## 输入

一行三个整数 m、d₁ 和 d₂（1 ≤ m, d₁, d₂ ≤ 10000）。

## 输出

在一行输出 d₂ 个非负整数，表示每天的工人数。任意最优安排均可，最后一天也可以休息。

## 评测方式

检查器要求一行 d₂ 个无符号 ASCII 整数，允许前导零。直接验证总和和最优峰值，无需参考方案。独立小测试枚举每个人数上限下可达的工作量。

## 样例

### 样例 1

输入：

```
2 3 8
```

输出：

```
0 0 1 1 1 1 1 1
```

## 解法

工作量 W = m·d₁ 至多为 10⁸。雇用 k 人最多完成 k·d₂ 个单位，故至少需 ceil(W/d₂) 人。设 W = q·d₂ + r，0 ≤ r < d₂。前 d₂−r 天用 q 人，余下 r 天用 q+1 人。总和为 W，峰值达到下界。样例中 W < d₂，因此有空闲日。

## 优化解法

Java 用最多 16384 字节的块输出重复字节组，跳过空段，首项前不加空格。Python 重复两个预格式化字符串，Rust 通过 BufWriter 写出。三种版本的两项指标都改善。

## 各语言说明

数字位数有界，输出耗时 O(d₂)。基础 Java、Python、Rust 和快速 Python 构造 O(d₂) 的输出。C++、Go、快速 Java 和快速 Rust 只需固定输出缓冲区。Rust 和 Python 的两个版本还保留 O(I) 字节输入。

## 解答

### 简单版本

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1756_math.cpp](1756_math.cpp) | G++ 13.2 x64 | math | O(d2) | AC | 0.015 s | 124 KB | 11304258 |
| [1756_math.go](1756_math.go) | Go 1.14 x64 | math | O(d2) | AC | 0.031 s | 1060 KB | 11289576 |
| [1756_math.java](1756_math.java) | Java 1.8 | math | O(d2) | AC | 0.125 s | 2020 KB | 11304259 |
| [1756_math.py](1756_math.py) | Python 3.12 x64 | math | O(d2) | AC | 0.125 s | 1148 KB | 11289577 |
| [1756_math.rs](1756_math.rs) | Rust 1.75 x64 | math | O(d2) | AC | 0.031 s | 620 KB | 11304260 |

### 优化版本

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1756_math_optimized.java](1756_math_optimized.java) | Java 1.8 | math | O(d2) time; O(1) auxiliary space | AC | 0.093 s | 444 KB | 11327526 |
| [1756_math_optimized.py](1756_math_optimized.py) | Python 3.12 x64 | math | O(d2) | AC | 0.078 s | 460 KB | 11307291 |
| [1756_math_optimized.rs](1756_math_optimized.rs) | Rust 1.75 x64 | math | O(d2) | AC | 0.015 s | 196 KB | 11307300 |
