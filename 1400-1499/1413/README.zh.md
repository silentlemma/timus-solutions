# 1413. 八方向按键产生的位移

[Timus 1413](https://acm.timus.ru/problem.aspx?space=1&num=1413) · 难度 180 · simulation

原题作者 Stanislav Vasiliev，出自 2005 年 10 月 29 日乌拉尔国立大学锦标赛。

[English](README.md) · [Русский](README.ru.md) · **中文** · [Español](README.es.md)

## 任务

从原点出发，按数字键盘的方向移动，8 向北，6 向东。每个方向键都移动一米，包括对角线。5 不移动。求遇到第一个 0 或输入结束时的位移。

时间限制：0.5 秒。内存限制：64 MB。

## 输入

最多 10⁶ 个数字，每个为 0 到 9。

## 输出

输出向东和向北的位移 X Y，单位为米，绝对或相对误差不超过 10⁻¹⁰。

## 评测方式

检查器独立统计首个 0 前的相反方向按键，用 50 位十进制精度计算坐标。要求两个有限十进制数，每个坐标的容差为 10⁻¹⁰ · max(1, |参考值|)。

## 样例

### 样例 1

输入:

```
69520444
```

输出:

```
1.70710678118655 -0.29289321881345
```

## 解法

统计第一个 0 之前的按键。在每条轴上，s 是带符号的直行步数，d 是带符号的斜行步数。每个斜步在轴上的分量绝对值为 1/√2，故坐标 z = s + d/√2。整数计数避免逐步舍入。样例只计算 6、9、5、2，忽略零以后的指令。

binary64 系数误差小于 5·10⁻¹⁷。计入乘法，d ≠ 0 时误差小于 1.3·10⁻¹⁶·|d|。若 |z| ≤ 2，由抵消和 |s|+|d| ≤ 10⁶ 得 |d| ≤ (10⁶+2)/(1+1/√2) < 585789。即使计入加法和输出 14 位小数，绝对误差仍小于 7.7·10⁻¹¹。若 |z| > 2，乘积误差最多 1.3·10⁻¹⁰，相对容差足以涵盖它和舍入误差。gen5 中仅输出十位小数可能失败。

## 优化解法

紧凑版本分定长块计数。Python 在块的有效部分分别统计各数字。Java 使用 floor(10¹⁸/√2) = 707106781186547524，按 10⁹ 进制拆成两部分，使乘积适合 long。向下取整除法处理负坐标的借位。百万步误差小于 10⁻¹²，输出 18 位小数。

## 各语言说明

输入 n 字节时最坏时间为 O(n)。基础版可保存整个字段、行或输入，空间 O(n)。分块版空间 O(1)。

Java 和 Python 的实测耗时和内存均有改善。按计时粒度比较，C++、Go 和 Rust 的耗时相同，内存更少。比较时低于 0.015 秒的记录按 0.015 秒计算。

## 解答

### 简单版本

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1413_simulation.cpp](1413_simulation.cpp) | G++ 13.2 x64 | simulation | O(n) | AC | 0.015 s | 1836 KB | 11341377 |
| [1413_simulation.go](1413_simulation.go) | Go 1.14 x64 | simulation | O(n) | AC | 0.015 s | 3184 KB | 11341379 |
| [1413_simulation.java](1413_simulation.java) | Java 1.8 | simulation | O(n) | AC | 0.109 s | 5756 KB | 11341380 |
| [1413_simulation.py](1413_simulation.py) | Python 3.12 x64 | simulation | O(n) | AC | 0.078 s | 3032 KB | 11341383 |
| [1413_simulation.rs](1413_simulation.rs) | Rust 1.75 x64 | simulation | O(n) | AC | 0.015 s | 2132 KB | 11341384 |

### 优化版本

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1413_simulation_optimized.go](1413_simulation_optimized.go) | Go 1.14 x64 | simulation | O(n) | AC | 0.015 s | 1016 KB | 11341422 |
| [1413_simulation_optimized.java](1413_simulation_optimized.java) | Java 1.8 | simulation | O(I) time; O(1) auxiliary space | AC | 0.093 s | 376 KB | 11327528 |
| [1413_simulation_optimized.py](1413_simulation_optimized.py) | Python 3.12 x64 | simulation | O(n) | AC | 0.062 s | 540 KB | 11341391 |
| [1413_simulation_optimized.rs](1413_simulation_optimized.rs) | Rust 1.75 x64 | simulation | O(n) | AC | 0.015 s | 240 KB | 11341430 |
| [1413_simulation_optimized.cpp](1413_simulation_optimized.cpp) | G++ 13.2 x64 | simulation | O(n) | AC | 0.001 s | 96 KB | 11341385 |
