# 1178. 用互不相交的直路把城市两两配对

[Timus 1178](https://acm.timus.ru/problem.aspx?space=1&num=1178) · 难度 151 · geometry

原题作者 Pavel Atnashev，出自 2002 年 2 月 16 日在叶卡捷琳堡举行的第三届乌拉尔国立大学个人程序设计竞赛。

[English](README.md) · [Русский](README.ru.md) · **中文** · [Español](README.es.md)

## 任务

偶数个 `N ≤ 10000` 座城市位于整点上，坐标绝对值不超过 `10⁹`，任意三座不共线。
用直路把它们两两连接，使每座城市恰好在一条路上，并且任意两条路都不相交。

时间限制：1 秒。内存限制：64 MB。

## 输入

`N`，然后 `N` 行，每行是一个城市的两个坐标。

## 输出

城市按输入顺序编号为 1 到 N：城市 i 对应第 i 对坐标。输出必须使用原编号，排序不会重新编号。

`N/2` 行，每行是一条路连接的两座城市的编号。

## 评测方式

只要每座城市恰好配对一次且任意两条路都不相交，就被接受；检查程序比较 `x`
范围有重叠的路。

检查器要求恰好 N/2 行道路，每行两个 ASCII 十进制城市编号。允许水平空白和末尾空白；多条道路合并为一行或一条道路拆成多行均不通过。之后检查编号排列及道路不相交。

## 样例

### 样例 1

输入：

```
6
0 5
3 4
5 0
0 -5
-3 -4
-5 0
```

输出：

```
6 5
4 1
2 3
```

## 解法

把城市按 `x` 排序，第一座连第二座，第三座连第四座，依此类推。每条路位于它
两个端点的 `x` 之间的竖直带中，不同路的竖直带至多在一条边界线上重叠。在这条线上
每条路只有一个端点，而这两个端点是不同的城市，所以路不会在那里相遇。若一条路的
两座城市 `x` 相同，它是竖直的，但这时那条线上没有其他城市，因为任意三座城市
不共线。所以任意两条路都不相交。`O(N log N)`。

注意事项：

- 相同的 `x` 不需要特殊处理，不过各解答按 `y` 排定顺序，以便输出可复现；
- 坐标达到 `10⁹`，仍在 32 位整数范围内，解法只比较它们。

每个输出的方案都在所有测试上通过了检查程序，其中包括位于二次曲线上、有大量
相同 `x` 的一万座城市。

各版本保留 O(N) 坐标、编号或打包键，另有排序工作区。基础 Java、Python、Rust 保存完整输入 O(I)，输出字符串可增加 O(N log(N+1)) 字符。优化 Java 也存输出，并可能分配线性原生排序工作区，通常 O(N log N)、保守最坏 O(N²)。Python 存一行输入、O(N) 有界宽度键和线性排序工作区，直接逐对输出。C++、Go 排序栈对数级。有界坐标、编号下，除 Java 最坏情况外，字操作时间 O(N log N)，物理输入输出另计。

## 优化解法

Java 以 4096 字节缓冲读数，把 x 和 14 位城市编号压入 long；原生排序避免装箱索引与比较器，随后按 y 调整至多两个同 x 城市。Python 逐行读城市，把 31 位 x、y 压在 14 位编号之上，排序整数并逐对输出，不存输出列表。两者保持同一邻点配对不交叉证明。Java 配对时间、内存更少，Python 时间相同、内存更少。重复且更慢的 Rust 解析器私下保留，达标易读基础 Rust 不变。

## 各语言说明

准入采用[统一标准](../../RATING_CRITERIA.md)，时间与内存成对属于各自源码和运行环境。候选内存严格小于 1024 KB 时只计时间。基础版为正确性和易读性保留；已达标基础版可覆盖语言而无需复制。不同环境及一个时钟刻度并不证明因果性的算法加速。

## 解答

### 简单版本

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1178_geometry.cpp](1178_geometry.cpp) | G++ 13.2 x64 | geometry | O(N log N) | AC | 0.015 s | 388 KB | 11283266 |
| [1178_geometry.go](1178_geometry.go) | Go 1.14 x64 | geometry | O(N log N) | AC | 0.031 s | 1676 KB | 11283270 |
| [1178_geometry.java](1178_geometry.java) | Java 1.8 | geometry | O(N log N) | AC | 0.140 s | 6872 KB | 11283277 |
| [1178_geometry.py](1178_geometry.py) | Python 3.12 x64 | geometry | O(N log N) | AC | 0.078 s | 3276 KB | 11283275 |
| [1178_geometry.rs](1178_geometry.rs) | Rust 1.75 x64 | geometry | O(N log N) | AC | 0.015 s | 764 KB | 11283279 |

### 优化版本

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1178_geometry_optimized.java](1178_geometry_optimized.java) | Java 1.8 | geometry | O(N log N) typical; O(N²) worst-case sort | AC | 0.093 s | 1020 KB | 11305836 |
| [1178_geometry_optimized.py](1178_geometry_optimized.py) | Python 3.12 x64 | geometry | O(N log N) | AC | 0.078 s | 1104 KB | 11305838 |
