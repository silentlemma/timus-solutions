# 1656. 排列身高使每行每列的中点最高

[Timus 1656](https://acm.timus.ru/problem.aspx?space=1&num=1656) · 难度 206 · constructive

原题作者 Vladimir Yakovlev（创意来自 Magaz Asanov），出自 NEERC 2008 东部分区四分之一决赛。

[English](README.md) · [Русский](README.ru.md) · **中文** · [Español](README.es.md)

## 任务

把 n² 名给定身高的士兵排成 n × n 的方阵，使每一行、每一列最高的人站在中间，从中间到两端身高都不增加。

时间限制：1秒。内存限制：64MB。

## 输入

首行奇整数n，3≤n≤9。随后n²行各一个170至200的整数身高，允许相同值。

## 输出

方阵，n 行，每行 n 个身高。任何合法排列都被接受。

## 评测方式

仓库使用`judging: checker`：接受与输入多重集完全一致且满足行列不等式的任意布局。检查器把输出拆成恰好n²个仅数字的整数词元，按行优先分组，不强制实际换行。int转换接受前导零，但数字检查拒绝正负号及小数点。空、额外、缺失或改动身高均失败。可有相等值，镜像位置不必相等：每侧分别随距该行/列中心增大不增加。参考输出参数未使用。展示一个合法布局。

## 样例

### 样例 1

输入：

```
3
178
170
177
171
176
172
175
173
174
```

输出：

```
173 177 172
176 178 175
171 174 170
```

## 解法

按格子到中心行和中心列距离的二元组（较小者，较大者）给格子排序，把最高的士兵分给排名最靠前的格子。
在距中心为 a 的一行中，距离为 b 的格子排名在 b < a 时为 (b, a)，之后为 (a, b)：无论哪种情况排名都随 b
增大而增大，所以在中间两侧身高都向外不增加。列由对称性同理。排名相同的格子互为镜像，不会位于同一条线的
同一侧。`O(n² log n)`；Go 的稳定排序：`O(n² log² n)`。

易错点：

- “向两端不增加”允许身高相等（测试 02）；
- 合法排列很多，所以检查器验证规则和身高集合。

检查器比较保留重复项的身高排序结果，并在每行每列中心两侧比较相邻元素。由传递性可得全部所需的不等式。

## 优化解法

统计 H=31 种身高的频数，每次取剩下的最高士兵。C++ 和 Java 通过镜像与转置枚举每个等级的格子。偏移为零时跳过重复符号，距离相等时跳过重复转置。每格恰好访问一次，身高指针至多下降 H 次，耗时 O(n²+H)。Rust 对 O(n²) 个等级分别扫描全部 n² 个格子，共耗时 O(n⁴+H)。矩阵和频数表占 O(n²+H) 空间，n≤9。

## 语言说明

Go 保留稳定的格子排序并使用专用输入输出。Python 直接排序。排序版本占 O(n²) 空间。C++ 用时相同而内存更低。Go、Java 和 Rust 两项实测指标均降低。矩阵很小，因此 Rust 的重复扫描虽然渐近代价更高，实际仍可行。

## 解答

### 简单版本

| 解法 | 语言 | 方法 | 复杂度 | 结果 | 时间 | 内存 | 提交 |
|---|---|---|---|---|---|---|---|
| [1656_constructive.cpp](1656_constructive.cpp) | G++ 13.2 x64 | constructive | O(n² log n) | AC | 0.001 s | 180 KB | 11308831 |
| [1656_constructive.go](1656_constructive.go) | Go 1.14 x64 | constructive | O(n² log² n) | AC | 0.031 s | 1152 KB | 11288581 |
| [1656_constructive.java](1656_constructive.java) | Java 1.8 | constructive | O(n² log n) | AC | 0.156 s | 4188 KB | 11288583 |
| [1656_constructive.py](1656_constructive.py) | Python 3.12 x64 | constructive | O(n² log n) | AC | 0.046 s | 436 KB | 11308832 |
| [1656_constructive.rs](1656_constructive.rs) | Rust 1.75 x64 | constructive | O(n² log n) | AC | 0.031 s | 220 KB | 11308833 |

### 优化版本

| 解法 | 语言 | 方法 | 复杂度 | 结果 | 时间 | 内存 | 提交 |
|---|---|---|---|---|---|---|---|
| [1656_constructive_optimized.cpp](1656_constructive_optimized.cpp) | G++ 13.2 x64 | constructive | O(n²+H) | AC | 0.001 s | 108 KB | 11308068 |
| [1656_constructive_optimized.java](1656_constructive_optimized.java) | Java 1.8 | constructive | O(n²+H) | AC | 0.078 s | 472 KB | 11308073 |
| [1656_constructive_sorting_optimized.rs](1656_constructive_sorting_optimized.rs) | Rust 1.75 x64 | constructive, sorting | O(n⁴+H) time; O(n²+H) space | AC | 0.001 s | 44 KB | 11325532 |
| [1656_constructive_parsing_optimized.go](1656_constructive_parsing_optimized.go) | Go 1.14 x64 | constructive, parsing | O(n² log² n) | AC | 0.015 s | 980 KB | 11328887 |
