# 1247. 没有一段比它的长度加 N 更重

[Timus 1247](https://acm.timus.ru/problem.aspx?space=1&num=1247) · 难度 240 · dp, parsing, prefix_sums

原题作者 Alexander Mironenko，出自 2003 年 3 月 1 日乌拉尔国立大学个人赛。

[English](README.md) · [Русский](README.ru.md) · **中文** · [Español](README.es.md)

## 任务

给定正整数 `S, N ≤ 30000` 及 `S` 个整数 `0 ≤ A_i ≤ 100`，并保证 `sum(A_i) = S + N`。判断是否每个非空连续区间均满足 `A_i + … + A_j ≤ (j − i + 1) + N`。时间限制：0.5 秒；内存限制：64 MB。

## 输入

先给出 `S N`，随后 `S` 行，每行一个序列元素。

## 输出

所有区间均满足时输出大写 `YES`，否则输出 `NO`。

## 评测方式

检查器按顺序比较答案词元，忽略空白分隔符的差异。

## 样例

### 样例 1

输入：

```
5 3
2
0
2
1
3
```

输出：

```
YES
```

### 样例 2

输入：

```
4 2
0
3
1
2
```

输出：

```
NO
```

## 解法

每项减一，定义 `p_0 = 0`、`p_i = sum(A_1 − 1, …, A_i − 1)`。
总和保证给出 `p_S = N`，区间条件为 `p_j − p_(i−1) ≤ N`。

必要性：前缀也是区间，故 `p_i ≤ N`；其后的后缀同样是区间，
故 `N − p_i ≤ N`，得到 `p_i ≥ 0`。充分性：全部前缀均在 `[0, N]` 时，
任何区间之差至多 `N − 0 = N`。因此流式检查 `0 ≤ p_i ≤ N` 即可。
超过 `N` 的前缀本身违规，负前缀使剩余后缀过重，均可立即输出 `NO`。
该等价关系依赖题目的总和保证，不能推广到没有此保证的任意输入。

五份 `prefix_sums` 是首选简单版本：时间 `O(S)`，仅保存当前前缀，算法状态 `O(1)`。
Rust 另保留输入文本缓冲。所有旧 Accepted 源码逐字节保留：通用 Kadane
维护当前位置结尾的最大和 `ending = max(0, ending) + A_i − 1`，
将全局最大值与 `N` 比较；时间也为 `O(S)`，且不需要总和保证。

旧Kadane版本的总空间不同：C++/Go/Java流式读取有界token，仅两个DP标量及I/O缓冲；Python保留全部输入、整数列表及切片O(I+S)，Rust保留字符串和整数向量O(I+S)，I为输入字节。首选前缀版为标量状态，但Rust仍存O(I)输入、Python保留当前行H。迭代器Python为O(H+B)，B为标准缓冲，不保存序列。两个快速本地解析器各固定4096字节输入。

## 优化解法

前缀判据依赖给定总和，但仅有总和不够。S = 4、N = 2、序列 [0,3,1,2] 的首个前缀为 −1，后缀越界。C++ 和 Rust 优化版使用固定输入缓冲。Python 累加后减去下标，再除以 N+1 向下取整。商为零当且仅当值在 [0,N] 内，因此 any 在首次违规时停止。时间 O(S)。

## 各语言说明

Rust 优化版可跨越 4096 字节缓冲区边界解析数字，输出固定的 YES 或 NO。实测 C++ 和 Rust 的专用输入比基础版更快且更省内存。Python 迭代器链比两个基础版都快，内存少于保存全部输入的动态规划版，但多于基础前缀扫描。

## 解答

### 简单版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交 |
|---|---|---|---|---|---|---|---|
| [1247_prefix_sums.cpp](1247_prefix_sums.cpp) | G++ 13.2 x64 | prefix_sums | O(S) | AC | 0.031 s | 104 KB | 11308243 |
| [1247_prefix_sums.go](1247_prefix_sums.go) | Go 1.14 x64 | prefix_sums | O(S) | AC | 0.046 s | 1316 KB | 11308245 |
| [1247_prefix_sums.java](1247_prefix_sums.java) | Java 1.8 | prefix_sums | O(S) | AC | 0.109 s | 444 KB | 11308247 |
| [1247_prefix_sums.py](1247_prefix_sums.py) | Python 3.12 x64 | prefix_sums | O(S) | AC | 0.109 s | 328 KB | 11308241 |
| [1247_prefix_sums.rs](1247_prefix_sums.rs) | Rust 1.75 x64 | prefix_sums | O(S) | AC | 0.031 s | 468 KB | 11308248 |
| [1247_dp.cpp](1247_dp.cpp) | G++ 13.2 x64 | dp | O(S) | AC | 0.031 s | 124 KB | 11283945 |
| [1247_dp.go](1247_dp.go) | Go 1.14 x64 | dp | O(S) | AC | 0.031 s | 1348 KB | 11283948 |
| [1247_dp.java](1247_dp.java) | Java 1.8 | dp | O(S) | AC | 0.109 s | 528 KB | 11283951 |
| [1247_dp.py](1247_dp.py) | Python 3.12 x64 | dp | O(S) | AC | 0.093 s | 1312 KB | 11283950 |
| [1247_dp.rs](1247_dp.rs) | Rust 1.75 x64 | dp | O(S) | AC | 0.062 s | 840 KB | 11283953 |

### 优化版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交 |
|---|---|---|---|---|---|---|---|
| [1247_prefix_sums_optimized.cpp](1247_prefix_sums_optimized.cpp) | G++ 13.2 x64 | prefix_sums | O(S) time; O(1) working storage | AC | 0.015 s | 64 KB | 11309382 |
| [1247_prefix_sums_optimized.py](1247_prefix_sums_optimized.py) | Python 3.12 x64 | prefix_sums | O(S) time; O(1) working storage | AC | 0.078 s | 416 KB | 11309921 |
| [1247_parsing_optimized.rs](1247_parsing_optimized.rs) | Rust 1.75 x64 | parsing | O(S) | AC | 0.015 s | 52 KB | 11329217 |
