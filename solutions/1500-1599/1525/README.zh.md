# 1525. 长方体内行走的终点数

[Timus 1525](https://acm.timus.ru/problem.aspx?space=1&num=1525) · 难度 376 · implementation

原题作者 Dmitry Gozman，出自 2007 年 1 月彼得罗扎沃茨克冬季集训的 Dmitry Gozman Contest 1。

[English](README.md) · [Русский](README.ru.md) · **中文** · [Español](README.es.md)

## 任务

机器人位于 n × m × k 盒子（1 ≤ n, m, k ≤ 10⁵）中未知的一格，执行一段最多 10⁵ 步的程
序：'l'、'r' 沿宽度，'d'、'u' 沿高度，'b'、'f' 沿长度。会走出盒子的步骤被忽略。求机
器人最终可能所在的格子数。

时间限制：1 秒。内存限制：64 MB。

## 输入

n、m、k，然后是一行程序。

## 输出

可能的最终格子数。

## 评测方式

仓库测试比较完整输出文本，仅忽略末尾空白。应保留有意义的空格、换行、大小写及标点。

## 样例

### 样例 1

输入:

```
2 1 1
rrrr
```

输出:

```
1
```

### 样例 2

输入:

```
2 2 3
lludfff
```

输出:

```
1
```

### 样例 3

输入:

```
4 5 6
llrrudbf
```

输出:

```
40
```

## 解法

三个坐标轴互不影响，所以答案是各轴数量的乘积。在一条轴上，每一步要么把每个起点移动
一格，要么让它停在墙边，所以相邻两个起点始终保持顺序且相距不超过一。因此所有起点的
终点填满两个端点起点 1 和 L 的终点之间的整个区间，这条轴贡献 f(L) − f(1) + 1。只需模
拟这两个起点。`O(len)`。

注意事项：

- 数目可达约 10¹⁵，需要 64 位（测试 04、gen1）；
- 程序可能为空，这时每个格子都算（测试 05）；
- 足够长的一串同向步骤会把所有起点推到墙边（测试 01、06）。

基础版模拟区间端点，只需常数个计数器，但会保存全部 L 条命令。三次扫描耗时 O(L)。优化版都流式处理命令。C++ 用 std::getchar() 逐字符读取，Go、Python 和 Rust 每次读取至多 4096 字节。这四种实现分别维护三个轴上的当前位移及其最小值和最大值。Java 更新三个可能的终点坐标区间。数值状态和命令缓冲区占 O(1) 空间。若完整保存尺寸行，则另计该行所占空间。空程序也无需枚举起点。

## 优化解法

对每个轴记录无墙限制时的位移 s，以及包含零在内的前缀最小值 lo 和最大值 hi。坐标为 0 到 L − 1 时，可达区间两端在相遇前为 s − lo 和 L − 1 + s − hi。新的最小值使第一端贴到零，新的最大值使第二端贴到 L − 1。两端相遇后不会再分开。位置数为 max(1, L − (hi − lo))，一次扫描后相乘三个轴的结果。

与表中的基础版本相比，本次记录有以下差异。相差一个计时刻度不能证明稳定加速。

- **C++** — 时间相同，内存更少。
- **Go** — 时间相同，内存更少。
- **Python** — 耗时更短，内存更少。
- **Rust** — 耗时更短，内存更少。
- **Java** — 耗时更短，内存更少。

## 各语言说明

C++、Go、Python 和 Rust 根据每个坐标轴的位移范围计算位置数。Java 保留端点模拟并使用缓冲输入。

## 解答

### 简单版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交 |
|---|---|---|---|---|---|---|---|
| [1525_implementation.cpp](1525_implementation.cpp) | G++ 13.2 x64 | implementation | O(len) | AC | 0.015 s | 528 KB | 11287395 |
| [1525_implementation.go](1525_implementation.go) | Go 1.14 x64 | implementation | O(len) | AC | 0.015 s | 1748 KB | 11287396 |
| [1525_implementation.java](1525_implementation.java) | Java 1.8 | implementation | O(len) | AC | 0.140 s | 2212 KB | 11287401 |
| [1525_implementation.py](1525_implementation.py) | Python 3.12 x64 | implementation | O(len) | AC | 0.109 s | 692 KB | 11287398 |
| [1525_implementation.rs](1525_implementation.rs) | Rust 1.75 x64 | implementation | O(len) | AC | 0.046 s | 468 KB | 11287405 |

### 优化版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交 |
|---|---|---|---|---|---|---|---|
| [1525_math_optimized.cpp](1525_math_optimized.cpp) | G++ 13.2 x64 | math | O(len) | AC | 0.015 s | 116 KB | 11344178 |
| [1525_math_optimized.go](1525_math_optimized.go) | Go 1.14 x64 | math | O(len) | AC | 0.015 s | 916 KB | 11344183 |
| [1525_math_optimized.py](1525_math_optimized.py) | Python 3.12 x64 | math | O(len) | AC | 0.078 s | 560 KB | 11344187 |
| [1525_math_optimized.rs](1525_math_optimized.rs) | Rust 1.75 x64 | math | O(len) | AC | 0.015 s | 220 KB | 11344191 |
| [1525_implementation_optimized.java](1525_implementation_optimized.java) | Java 1.8 | implementation | O(L) | AC | 0.093 s | 496 KB | 11325017 |
