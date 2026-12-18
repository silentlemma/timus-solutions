# 1084. 正方形与同心圆盘的公共面积

[Timus 1084](https://acm.timus.ru/problem.aspx?space=1&num=1084) · 难度 151 · geometry

原题作者 Irina Danilina，出自 2001 年 3 月 4 日斯维尔德洛夫斯克州第三届中学生团体程序设计竞赛。

[English](README.md) · [Русский](README.ru.md) · **中文** · [Español](README.es.md)

## 任务

边长 a 的正方形与半径 r 的圆盘同心。a、r 均为 1 到 100 的整数，单位米。求公共面积，单位平方米，保留三位小数。

时间限制：1 秒。内存限制：64 MB。

## 输入

唯一一行有以空格分隔的整数 a、r，单位米（1 ≤ a,r ≤ 100）。

## 输出

公共面积，单位平方米，保留三位小数。

## 评测方式

本题专用检查器接受一个有限十进制面积，用十进制运算要求 abs(actual-expected) <= 0.0011，参考值为保存的三位小数答案。这是以平方米计的绝对容差，不随面积放大。多余词元及非有限值不通过。题目要求小数点后三位；接近角点的回归测试会拒绝过早返回整个正方形面积。

## 样例

### 样例 1

输入：

```
12 7
```

输出：

```
134.416
```

## 题解

被吃掉的部分是正方形与以其中心为圆心、半径为 `r` 的圆的交集。设 `h = a/2`。

- `r ≤ h`：圆完全在正方形内，面积为 `πr²`。
- `r² ≥ 2h²`：绳子够得着四个角，整个正方形 `a²` 都被吃掉。
- 否则每条边从圆上切下一个弓形。距圆心为 `h` 的弓形面积是 `r²·arccos(h/r) − h·√(r² − h²)`，而且由于圆够不到
  四个角，四个弓形互不重叠。面积为 `πr² − 4·弓形`。

`O(1)`。

注意事项：

- 中间情形需要两个边界：当 `r` 不小于半条对角线时，弓形会重叠，公式会多减；
- 判断 `r² ≥ 2h²` 比较的是平方，避免了对 2 开方。

答案与对被吃部分的高度 `min(a, 2√(r² − x²))` 关于 `x` 用辛普森法则做的数值积分（在公式变化处分段）做了核对。

## 优化解法

优化的 Java 解法从由 `System.in` 填充的 4 KB 缓冲区中手工解析两个整数，而不是创
建 `Scanner`，这样 JVM 不必加载扫描器及其正则表达式；公式和用 `String.format` 输
出的方式不变：Java 优化版。

### 实测改进

表中配对描述完整程序的观测成本；上述实现细节解释实际存储与算法差异，有用基础版保留。

- Java 优化版: 时间降低 +25.60%; 内存降低 +49.11%; 基础版本: Java 基础版.

### 新的已通过版本

以下版本使用统一的[排名标准](../../RATING_CRITERIA.md)，并具有精确源码的 Accepted 证据。此前的性能讨论记录历史提交及快照，不构成另一套现行准入规则。有意义的简单版本及此前不同的实现均保留。

Rust 优化版 把简单 Rust 的完整
read_to_string、分词及 f64 解析改为有界整数按字节输入。面积公式
相同，用 printf 代替 Rust 格式化；基础版从未使用 scanf。

Accepted  (Rust 1.75 x64): **0.015 s / 88 KB**. 历史对照: Rust 基础版 (Rust 1.75 x64) — 0.031 s / 268 KB ().

## 各语言说明

在 2026-10-31 的排名快照中，下列基础实现已达到时间和内存目标。保留现有基础解法文件；这些语言无需额外实现即可满足排名目标。

- C++ 基础版.
- Go 基础版.
- Rust 基础版.

- C++ 用 `acos(-1)` 得到 `π`，因为 `M_PI` 不属于标准 C++。
- Java 用 `Locale.US` 格式化答案，以得到小数点。

## 题解代码

### 简单版本

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1084_geometry.cpp](1084_geometry.cpp) | G++ 13.2 x64 | geometry | O(1) | AC | 0.015 s | 148 KB | 11279033 |
| [1084_geometry.go](1084_geometry.go) | Go 1.14 x64 | geometry | O(1) | AC | 0.031 s | 1088 KB | 11279034 |
| [1084_geometry.java](1084_geometry.java) | Java 1.8 | geometry | O(1) | AC | 0.125 s | 1792 KB | 11279036 |
| [1084_geometry.py](1084_geometry.py) | Python 3.12 x64 | geometry | O(1) | AC | 0.062 s | 376 KB | 11279035 |
| [1084_geometry.rs](1084_geometry.rs) | Rust 1.75 x64 | geometry | O(1) | AC | 0.031 s | 268 KB | 11279037 |

### 优化版本

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1084_geometry_optimized.java](1084_geometry_optimized.java) | Java 1.8 | geometry | O(1) | AC | 0.093 s | 912 KB | 11304545 |
| [1084_geometry_parsing_optimized.rs](1084_geometry_parsing_optimized.rs) | Rust 1.75 x64 | geometry, parsing | O(1) | AC | 0.015 s | 88 KB | 11328987 |
