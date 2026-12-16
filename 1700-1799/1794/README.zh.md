# 1794. 选择环形发言的起点

[Timus 1794](https://acm.timus.ru/problem.aspx?space=1&num=1794) · 难度 197 · implementation

原题作者 Vladislav Isenbaev（由 Oleg Dolgorukov 准备），出自 2010 年乌拉尔地区团体程序设计竞赛。

[English](README.md) · [Русский](README.ru.md) · **中文** · [Español](README.es.md)

## 任务

n 个学生围成一圈坐着，按顺时针编号为 1 到 n，并按顺时针依次发言。学生 i 希望第 aᵢ 个发言。选择由谁第一个发言，使尽可能多的学生恰好在自己希望的顺序发言。任何最优选择都可以。

时间限制：1.0秒。内存限制：64MB。

## 输入

第一行给出 n（2 ≤ n ≤ 10⁵）。第二行按顺时针顺序给出 n 个整数 a₁, …, aₙ（1 ≤ aᵢ ≤ n）。

## 输出

第一个发言的学生编号。

## 评测方式

检查器读取一个范围为 1..n 的十进制编号并重新计票。任意最高票者均可，即使与样例输出不同。第二个样例展示了平局。

## 样例

### 样例 1

输入：

```
5
3 4 3 4 2
```

输出：

```
4
```

### 样例 2

输入：

```
6
6 1 2 6 1 2
```

输出：

```
5
```

## 解法

从学生 k 开始时，i 在第 ((i−k) mod n)+1 个发言。令其等于 aᵢ，得到唯一选票 k=((i−aᵢ) mod n)+1。满意愿望与对应选票一一对应，故统计并选最大即最优。必须读 n 愿望：时间 O(n)，计数 O(n)，不排序起点或遍历所有旋转。

## 优化解法

C++ 按块读取字节并从零开始给计数器编号。差值 i−aᵢ 严格介于 −n 与 n 之间，负数只须加一次 n，省去两次取余。实测时间和内存均下降。

## 语言说明

Python 的余数非负，Rust 使用 rem_euclid。Python 和 Rust 保存输入，Go 逐词读取，Java 逐字节读取。在整数宽度有界的条件下，所有版本均需 O(n) 空间并保留第一个最大值。

## 解答

### 简单版本

| 解法 | 语言 | 方法 | 复杂度 | 结果 | 时间 | 内存 | 提交 |
|---|---|---|---|---|---|---|---|
| [1794_implementation.cpp](1794_implementation.cpp) | G++ 13.2 x64 | implementation | O(n) | AC | 0.078 s | 572 KB | 11341612 |
| [1794_implementation.go](1794_implementation.go) | Go 1.14 x64 | implementation | O(n) | AC | 0.031 s | 2436 KB | 11341610 |
| [1794_implementation.java](1794_implementation.java) | Java 1.8 | implementation | O(n) | AC | 0.093 s | 796 KB | 11341609 |
| [1794_implementation.py](1794_implementation.py) | Python 3.12 x64 | implementation | O(n) | AC | 0.125 s | 8248 KB | 11341608 |
| [1794_implementation.rs](1794_implementation.rs) | Rust 1.75 x64 | implementation | O(n) | AC | 0.046 s | 2128 KB | 11341611 |

### 优化版本

| 解法 | 语言 | 方法 | 复杂度 | 结果 | 时间 | 内存 | 提交 |
|---|---|---|---|---|---|---|---|
| [1794_implementation_optimized.cpp](1794_implementation_optimized.cpp) | G++ 13.2 x64 | implementation | O(N) | AC | 0.015 s | 520 KB | 11308385 |
