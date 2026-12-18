# 1249. 所有暗区都是矩形吗？

[Timus 1249](https://acm.timus.ru/problem.aspx?space=1&num=1249) · 难度 221 · implementation

原题作者 Nikita Shamgunov 和 Leonid Volkov，出自 2003 年 3 月 15 日乌拉尔国立大学公开团体赛。

[English](README.md) · [Русский](README.ru.md) · **中文** · [Español](README.es.md)

## 任务

给定最多 3000 行、3000 列的 `N × M` 二值图像，判断每个按公共边相连的 1 连通块是否都是轴对齐的实心矩形。仅角接触不算连通。时间限制：2.5 秒；内存限制：4 MB。

## 输入

第一行给出整数 N 和 M。接下来 N 行每行包含 M 个由空格分隔的 0 或 1。

## 输出

每个连通块均为实心矩形时输出 `Yes`，否则输出 `No`。

## 评测方式

按标记比较 `Yes` 或 `No`，大小写必须一致；空白格式不影响结果。

## 样例

### 样例 1

输入：

```
2 3
1 1 1
1 0 1
```

输出：

```
No
```

### 样例 2

输入：

```
3 4
1 1 0 1
1 1 0 1
0 0 0 1
```

输出：

```
Yes
```

## 解法

若某个 2 × 2 窗口恰有三个暗格，它们属于同一连通块，该块不可能是
实心矩形。反过来，不是实心矩形的按边连通块，其边界必有向内凹的角，
孔洞周围也如此；该角对应一个恰有三个暗格的 2 × 2 窗口。因此只需排除这些窗口。

保留相邻行，在最后一格到达时检查每个2×2窗口。基础本地版显式检查格子，Python用整数位集表示行。读取O(NM)，行状态为O(M)项或Python O(M)位加当前输入行。最大3000×3000图若每像素一字节需9000000字节，超过4 MiB；小图可放下，甚至最大位压缩图也可能放下。因此并非任何整图都不能保存，流式处理避免最坏非压缩存储。仅角接触不连接分量。

也可比较相邻两行的极大连续黑段。只要有重叠，两段的端点就必须相同。否则重叠区边缘的一列与旁边只有一格黑色的列会组成非法窗口。因此每条连通的重叠链都由相同区间叠成，填满了矩形。

基础 Python 将两行的副本各右移一位，对齐窗口的四个格子。四个掩码异或选出黑格数为奇数的窗口，即一个或三个。另一个掩码要求某行有两格黑色，或两行各至少一格黑色。两者相交只留下三个黑格的窗口。下文的列分类用更少的位运算检查同一条件。

## 优化解法

用 B 表示上下均黑的列（按位与），S 表示只有一格为黑的列（按位异或）。非法窗口包含两种列各一列。(B & (S >> 1)) | (S & (B >> 1)) 检测两种顺序。Python 删除空格后把整行作为一个整数处理。C++ 每次检查 64 列，用两个标志处理跨字的相邻列。Go 分块读入字节行并检查相邻格。

## 各语言说明

读取仍需 O(NM) 时间。C++ 使用 O(⌈M/64⌉) 个机器字，Python 使用 O(M) 位和当前输入行，Go 使用 O(M) 字节和固定缓冲区。两份 Go 实现用时相同，分块读取的版本占用更少内存。

C++ 和 Python 的时间和内存都低于各自的基础版。

## 解答

### 简单版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交 |
|---|---|---|---|---|---|---|---|
| [1249_implementation.cpp](1249_implementation.cpp) | G++ 13.2 x64 | implementation | O(N M) | AC | 0.562 s | 188 KB | 11331141 |
| [1249_implementation.go](1249_implementation.go) | Go 1.14 x64 | implementation | O(N M) | AC | 0.062 s | 1052 KB | 11331015 |
| [1249_implementation.java](1249_implementation.java) | Java 1.8 | implementation | O(N M) | AC | 0.125 s | 476 KB | 11331046 |
| [1249_implementation.py](1249_implementation.py) | Python 3.12 x64 | implementation | O(N M) | AC | 0.218 s | 1532 KB | 11283970 |
| [1249_implementation.rs](1249_implementation.rs) | Rust 1.75 x64 | implementation | O(N M) | AC | 0.046 s | 216 KB | 11331109 |

### 优化版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交 |
|---|---|---|---|---|---|---|---|
| [1249_implementation_optimized.cpp](1249_implementation_optimized.cpp) | G++ 13.2 x64 | implementation | O(N M) | AC | 0.078 s | 132 KB | 11341743 |
| [1249_implementation_optimized.py](1249_implementation_optimized.py) | Python 3.12 x64 | implementation | O(N M) | AC | 0.203 s | 1496 KB | 11341737 |
| [1249_implementation_parsing_optimized.go](1249_implementation_parsing_optimized.go) | Go 1.14 x64 | implementation, parsing | O(N M) time; O(M) row state + bounded input buffer | AC | 0.062 s | 816 KB | 11331016 |
