# 1052. 一条直线上最多的点

[Timus 1052](https://acm.timus.ru/problem.aspx?space=1&num=1052) · 难度 239 · geometry, sorting

原题作者 Stanislav Vasiliev，出自 2000 年 3 月 25 日乌拉尔国立大学大学生程序设计竞赛。

[English](README.md) · [Русский](README.ru.md) · **中文** · [Español](README.es.md)

## 任务

给定 `N` 个互不相同的点（`3 ≤ N ≤ 200`），坐标为 −2000 到 2000 的整数。求最多有多少个点位于同一条直线上。

时间限制：1 秒。内存限制：64 MB。

## 输入

`N`，然后 `N` 行，每行 `x` 和 `y`。

## 输出

一条直线上最多的点数。

## 评测方式

按记号逐一比较输出，多余的空白字符不影响结果。

## 样例

### 样例 1

输入：

```
7
0 -7
3 0
-2 -33
2 19
-4 8
-1 -20
1 6
```

输出：

```
5
```

### 样例 2

输入：

```
3
0 0
1 0
0 1
```

输出：

```
2
```

## 解法

枚举每对不同输入点 `i,j`，它们确定一条直线。用精确等式 `(x[k]−x[i])·(y[j]−y[i]) = (y[k]−y[i])·(x[j]−x[i])` 统计线上的所有点 `k`，取最大计数。最优直线至少经过两个输入点，因此必然被某对枚举到；反过来，每个被计入的点确实在线上。这证明最大值就是答案。

直接的 `geometry_bruteforce` 是五种语言首选的简单版本。时间 `O(N³)`，`N=200` 时至多检查 3,980,000 次；输入存储占 `O(N)` 空间。若某条线已包含全部 `N` 个点，答案最优，可以立即结束。坐标差绝对值至多 4000，每个乘积绝对值至多 16,000,000，适合有符号 32 位整数。不需要浮点斜率、除法或 gcd 归一化。

竖直、水平、相反方向和非常接近的斜率都用同一等式处理。输入点互异，所选向量不会为零；答案至少为二。直接实现均已通过评测。对生成的测试，本地测试程序使用 C++ 实现计算预期答案，该实现用有序映射对约分后的方向分组。

## 优化解法

保留的方向计数算法固定一个锚点，把每个 `(dx,dy)` 除以 `gcd(|dx|,|dy|)`。翻转符号使 `dx>0` 或 `dx=0,dy>0`，相反向量就有同一表示。相同方向与锚点在同一条线上。只统计输入顺序靠后的点即可，因为最优直线上最早的点仍能看到其余所有点。

哈希表版本的期望时间为 `O(N² log C)`、工作空间 `O(N)`，`C=4000` 限制坐标差。C++ 使用有序 `std::map`，包含其操作的时间界为 `O(N²(log N+log C))`。不把哈希表最坏查询时间视为常数。

排序后将最长连续段的长度加一以计入基点。Rust 保证与有序映射相同的时间上界。对于 Java 8 基本类型排序，这只是典型界。每个基点排序最坏按平方计，保守总上界为 O(N³ + N² log C)。

## 各语言说明

三次方 Python 示例用 PyPy，优化版在 CPython 上使用字典。Java 将归一化向量打包到 long。Rust 在固定数组中排序方向，最多处理 200 个点。

排序复用紧凑数组，避免为每个基点建哈希表。Rust 比两个基础版都省内存。Java 比两个基础版都快，内存多于三次枚举但少于哈希。Python 的两个指标都有改善，但解释器也变了，无法单独衡量算法的影响。

## 解答

### 简单版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交 |
|---|---|---|---|---|---|---|---|
| [1052_geometry_bruteforce.cpp](1052_geometry_bruteforce.cpp) | G++ 13.2 x64 | geometry, bruteforce | O(N³) | AC | 0.015 s | 108 KB | 11308047 |
| [1052_geometry_bruteforce.go](1052_geometry_bruteforce.go) | Go 1.14 x64 | geometry, bruteforce | O(N³) | AC | 0.031 s | 1076 KB | 11308048 |
| [1052_geometry_bruteforce.java](1052_geometry_bruteforce.java) | Java 1.8 | geometry, bruteforce | O(N³) | AC | 0.125 s | 452 KB | 11308050 |
| [1052_geometry_bruteforce.py](1052_geometry_bruteforce.py) | PyPy 3.10 x64 | geometry, bruteforce | O(N³) | AC | 0.250 s | 2840 KB | 11308046 |
| [1052_geometry_bruteforce.rs](1052_geometry_bruteforce.rs) | Rust 1.75 x64 | geometry, bruteforce | O(N³) | AC | 0.031 s | 212 KB | 11308054 |
| [1052_geometry.cpp](1052_geometry.cpp) | G++ 13.2 x64 | geometry | O(N²(log N+log C)) | AC | 0.001 s | 208 KB | 11278696 |
| [1052_geometry.go](1052_geometry.go) | Go 1.14 x64 | geometry | O(N² log C) expected | AC | 0.015 s | 3264 KB | 11278697 |
| [1052_geometry.java](1052_geometry.java) | Java 1.8 | geometry | O(N² log C) expected | AC | 0.156 s | 4180 KB | 11278700 |
| [1052_geometry.rs](1052_geometry.rs) | Rust 1.75 x64 | geometry | O(N² log C) expected | AC | 0.015 s | 412 KB | 11278703 |

### 优化版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交 |
|---|---|---|---|---|---|---|---|
| [1052_geometry_optimized.py](1052_geometry_optimized.py) | Python 3.12 x64 | geometry | O(N² log C) expected | AC | 0.078 s | 508 KB | 11278698 |
| [1052_geometry_sorting_optimized.rs](1052_geometry_sorting_optimized.rs) | Rust 1.75 x64 | geometry, sorting | O(N²(log N+log C)) | AC | 0.015 s | 52 KB | 11309709 |
| [1052_geometry_sorting_optimized.java](1052_geometry_sorting_optimized.java) | Java 1.8 | geometry, sorting | typical O(N²(log N+log C)), conservative O(N³+N² log C) | AC | 0.109 s | 496 KB | 11341979 |
