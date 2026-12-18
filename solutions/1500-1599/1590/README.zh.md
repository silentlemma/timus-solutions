# 1590. 不同子串的数量

[Timus 1590](https://acm.timus.ru/problem.aspx?space=1&num=1590) · 难度 186 · strings

原题作者 Alexey Zhevak，出自 2007 年 10 月 27 日在叶卡捷琳堡举行的 ACM ICPC 2007–2008 NEERC 东部分区赛。

[English](README.md) · [Русский](README.ru.md) · **中文** · [Español](README.es.md)

## 任务

给定一个非空小写拉丁字母字符串，长度 `N ≤ 5000`。求不同非空连续子串的数量。时间限制：2 秒。内存限制：64 MB。

## 输入

字符串。

## 输出

不同子串的个数。

## 评测方式

输出一个十进制整数。精确比较会统一换行符并去掉输出末尾的空白，保留开头的空格和多余的词元。测试包括重复块、斐波那契词以及 5000 个相同字母。

## 样例

### 样例 1

输入:

```
abbab
```

输出:

```
11
```

## 解法

推荐的简单算法按字典序排序所有后缀。位置 `i` 的后缀有 `N−i` 个非空前缀。
已出现的恰好是与前一个后缀的最长公共前缀所覆盖的长度：具有同一前缀的后缀在排序后连续出现。
因此答案为 `N(N+1)/2` 减去相邻后缀的 LCP 长度之和。首个后缀贡献全部前缀，
每个不同子串恰好计算一次。

五种语言都实现了这种直接算法。一次比较可能读 `O(N)` 字符，
最坏时间为 `O(N² log N)`。C++ string_view、Go 切片和 Rust 借用切片仅需
`O(N)` 辅助空间。Java 8 子串和 Python bytes 切片会复制字符，需 `O(N²)` 空间。
Python 对前缀相等性二分搜索 LCP，使用 C 层字节比较，仍满足上述时间界。
五种实现均通过评测。

## 优化解法

后缀自动机将结束位置集合相同的子串归为一类。非根状态 v 表示的长度从 len(link(v))+1 到 len(v)，每种长度恰好对应最长代表串的一个后缀。将这些区间的大小相加，每个不同子串恰好计数一次。克隆时拆分长度区间并复制出边。字母表固定为 26 个字母，总时间和空间均为 O(N)。状态不超过 2N 个，答案不超过 12,502,500。

## 语言说明

C++ 和 Go 的后缀排序均已达标。使用稠密转移表的自动机也作为基础解法保留。C++ 排序在相同时间下更省内存。Go 自动机用时较短，但占用更多内存。

Java 使用稠密转移表，Python 以 16 位存储索引，Rust 扫描最多含 26 条边的稀疏链表。与排序相比，这些自动机的实测时间均较短。Java 和 Python 还减少了内存，Rust 则使用了更多内存。仅差一个计时刻度不足以证明稳定加速。

## 解答

### 简单版本

| 解法 | 语言 | 方法 | 复杂度 | 结果 | 时间 | 内存 | 提交 |
|---|---|---|---|---|---|---|---|
| [1590_sorting_strings.cpp](1590_sorting_strings.cpp) | G++ 13.2 x64 | sorting, strings | O(N² log N) | AC | 0.015 s | 508 KB | 11308193 |
| [1590_sorting_strings.go](1590_sorting_strings.go) | Go 1.14 x64 | sorting, strings | O(N² log N) | AC | 0.031 s | 1228 KB | 11341580 |
| [1590_sorting_strings.java](1590_sorting_strings.java) | Java 1.8 | sorting, strings | O(N² log N) | AC | 0.187 s | 28464 KB | 11308195 |
| [1590_sorting_strings.py](1590_sorting_strings.py) | Python 3.12 x64 | sorting, strings | O(N² log N) | AC | 0.109 s | 14664 KB | 11308191 |
| [1590_sorting_strings.rs](1590_sorting_strings.rs) | Rust 1.75 x64 | sorting, strings | O(N² log N) | AC | 0.031 s | 304 KB | 11341581 |
| [1590_strings.cpp](1590_strings.cpp) | G++ 13.2 x64 | strings | O(N) | AC | 0.015 s | 1428 KB | 11287986 |
| [1590_strings.go](1590_strings.go) | Go 1.14 x64 | strings | O(N) | AC | 0.015 s | 2328 KB | 11287991 |

### 优化版本

| 解法 | 语言 | 方法 | 复杂度 | 结果 | 时间 | 内存 | 提交 |
|---|---|---|---|---|---|---|---|
| [1590_strings_optimized.java](1590_strings_optimized.java) | Java 1.8 | strings | O(N) | AC | 0.093 s | 2412 KB | 11287997 |
| [1590_strings_optimized.py](1590_strings_optimized.py) | Python 3.12 x64 | strings | O(N) | AC | 0.093 s | 1120 KB | 11326686 |
| [1590_strings_optimized.rs](1590_strings_optimized.rs) | Rust 1.75 x64 | strings | O(N) | AC | 0.015 s | 504 KB | 11308189 |
