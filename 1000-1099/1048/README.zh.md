# 1048. 两个至多百万位的数相加

[Timus 1048](https://acm.timus.ru/problem.aspx?space=1&num=1048) · 难度 201 · implementation

原题作者 Stanislav Vasiliev 和 Alexander Klepinin，出自 2000 年 3 月 25 日乌拉尔国立大学大学生程序设计竞赛。

[English](README.md) · [Русский](README.ru.md) · **中文** · [Español](README.es.md)

## 任务

两个正整数各有 `N` 位（`1 ≤ N ≤ 10^6`，允许前导零），它们的和也不超过 `N` 位。数字按列给出：第 `i` 行是两个数
各自的第 `i` 位数字。输出恰好 `N` 位的和。

时间限制：2 秒。内存限制：16 MB。

## 输入

`N`，然后 `N` 行，每行两个用空格分开的数字。

## 输出

在一行中输出和的 `N` 位数字。

## 评测方式

按单个词元比较全部 N 位数字，包括前导零。百万位测试覆盖长进位链、稀疏操作数和被阻断进位的列隔开的多条进位链。

## 样例

### 样例 1

输入：

```
4
0 3
5 4
6 1
8 7
```

输出：

```
3985
```

### 样例 2

输入：

```
3
0 0
4 5
5 5
```

输出：

```
100
```

## 解法

从右往左按列相加。列数字之和为 `s`、传入进位为 `c` 时，
写出 `(s + c) mod 10`，向左传 `(s + c) div 10`。初始进位为零。
因 `0 ≤ s ≤ 18`，进位始终为 0 或 1，临时值最多 19。归纳可知，
已处理后缀恰好保存该部分和的低位数字，未完成部分由进位传左。
和能放入 `N` 位的保证使最终进位为零。必须保留全部 `N` 位，包括前导零，
不能去零或额外输出进位位。

## 优化解法

Rust 按块读入。若一对数字跨越块边界，则保留第一位。只保存各列的和，再用结果数字覆盖。与保存全部输入相比，实测时间相同而内存更少。

## 各语言说明

C++、Go 和 Java 缓冲读入并复用列和数组输出。Rust 基础版还保留全部输入。Python 去除字节流中的空白并在加法前拆出两个操作数。各版本均需 O(N) 时间和 O(N) 空间。

## 解答

### 简单版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交 |
|---|---|---|---|---|---|---|---|
| [1048_implementation.cpp](1048_implementation.cpp) | G++ 13.2 x64 | implementation | O(N) | AC | 0.015 s | 1184 KB | 11278646 |
| [1048_implementation.go](1048_implementation.go) | Go 1.14 x64 | implementation | O(N) | AC | 0.062 s | 1976 KB | 11278650 |
| [1048_implementation.java](1048_implementation.java) | Java 1.8 | implementation | O(N) | AC | 0.140 s | 2080 KB | 11278656 |
| [1048_implementation.py](1048_implementation.py) | Python 3.12 x64 | implementation | O(N) | AC | 0.406 s | 10360 KB | 11278662 |
| [1048_implementation.rs](1048_implementation.rs) | Rust 1.75 x64 | implementation | O(N) | AC | 0.015 s | 10248 KB | 11278658 |

### 优化版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交 |
|---|---|---|---|---|---|---|---|
| [1048_implementation_optimized.rs](1048_implementation_optimized.rs) | Rust 1.75 x64 | implementation | O(N) | AC | 0.015 s | 1156 KB | 11341563 |
