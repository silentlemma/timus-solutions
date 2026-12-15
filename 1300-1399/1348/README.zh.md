# 1348. 扩大圆盘使其与线段相交或覆盖整条线段

[Timus 1348](https://acm.timus.ru/problem.aspx?space=1&num=1348) · 难度 177 · geometry

原题作者 Pavel Egorov，出自 2005 年 3 月中学生锦标赛。

[English](README.md) · [Русский](README.ru.md) · **中文** · [Español](README.es.md)

## 任务

给定圆心为 C、半径为 L 的闭圆盘。求使其与线段 AB 相交以及包含整条线段分别需要增加的最小半径。七个数均为整数，L ≥ 0，坐标绝对值不超过 10000。

时间限制：1 秒。内存限制：64 MB。

## 输入

读入七个整数 Ax、Ay、Bx、By、Cx、Cy、L，用空格或换行分隔。

## 输出

依次输出相交和完全覆盖所需的增量，每行一个，保留两位小数。

## 评测方式

测试统一换行符并去除末尾空白后精确比较文本。独立测试用十进制平方根复算固定用例的距离。测试 12 的第一个增量略小于 0.375，先对投影坐标舍入可能错误地输出 0.38，正确结果是 0.37。

## 样例

### 样例 1

输入：

```
1 6 9 6
5 3 1
```

输出：

```
2.00
4.00
```

## 解法

将 C 投影到 AB，令 t = (C−A)·(B−A)/|B−A|² 并限制在 [0,1] 内。若 A = B，取 t = 0。相交用到 A+t(B−A) 的距离，覆盖则用两个端点距离的较大值。对每个距离 d，增量为 max(0,d−L)。样例中距离为 3 和 5，原半径为 1，故增加 2 和 4。

距离平方是 t 的凸二次函数。只有投影严格在线段内部时才用垂距，其平方为 P/Q = cross(B−A,C−A)² / |B−A|²。其他情况下取两端点距离平方的较小值，令 Q = 1，这也涵盖线段退化为一点的情况。最大距离一定在端点取得。

由于 L 是整数，可以先把 d 四舍五入成百分之一单位的整数，再减去 100L，最小取零。减法前的结果至少为正整数 j 当且仅当 (2j−1)² ≤ floor(40000P/Q)。二分查找小于 3000000 的最大可行 j，不存在时返回零。Python 通过整数平方根直接计算奇数阈值的数量。其他版本在放大之前先求 P 除以 Q 的商和余数。叉积绝对值至多为 8·10⁸，所以 P 可用有符号 64 位整数表示。商和余数都不超过 8·10⁸，乘以 40000 也是安全的。

## 优化解法

C++ 和 Rust 使用 C 的输入输出函数，只累积 L 的数字直到数值足以覆盖整个坐标范围，无需保存数字串。Java 用带缓冲的字节输入替代 Scanner，将完整的半径字符串传给 Double.parseDouble。

## 各语言说明

距离至多为 20000√2，因此半径达到 30000 时两个答案都为零。即使浮点解析器把很长的整数转为正无穷，在转为整数前限制上界也是安全的。测试 09–11 覆盖大半径。输入共 k 个字符，最坏读取时间 O(k)。几何计算使用常数空间，步数有固定上界。保存输入文本最多需要 O(k) 空间，使用 C 流式读取时只需常数个变量及库缓冲区。

带缓冲的 Java 版本分别输出整数部分和两位小数。C++ 和 Java 的实测耗时和内存均有改善。按计时粒度比较，Rust 的耗时相同，内存更少。

## 解答

### 简单版本

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1348_geometry.cpp](1348_geometry.cpp) | G++ 13.2 x64 | geometry | O(k) | AC | 0.031 s | 388 KB | 11341438 |
| [1348_geometry.go](1348_geometry.go) | Go 1.14 x64 | geometry | O(k) | AC | 0.031 s | 1072 KB | 11341398 |
| [1348_geometry.java](1348_geometry.java) | Java 1.8 | geometry | O(k) | AC | 0.14 s | 1760 KB | 11341439 |
| [1348_geometry.py](1348_geometry.py) | Python 3.12 x64 | geometry | O(k) | AC | 0.062 s | 580 KB | 11341444 |
| [1348_geometry.rs](1348_geometry.rs) | Rust 1.75 x64 | geometry | O(k) | AC | 0.015 s | 248 KB | 11341448 |

### 优化版本

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1348_geometry_optimized.cpp](1348_geometry_optimized.cpp) | G++ 13.2 x64 | geometry | O(k) | AC | 0.015 s | 116 KB | 11341460 |
| [1348_geometry_optimized.java](1348_geometry_optimized.java) | Java 1.8 | geometry | O(k) | AC | 0.093 s | 580 KB | 11341458 |
| [1348_geometry_optimized.rs](1348_geometry_optimized.rs) | Rust 1.75 x64 | geometry | O(k) | AC | 0.015 s | 88 KB | 11341464 |
