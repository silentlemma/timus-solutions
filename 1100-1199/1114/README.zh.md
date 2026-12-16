# 1114. 将球分入盒子

[Timus 1114](https://acm.timus.ru/problem.aspx?space=1&num=1114) · 难度 194 · combinatorics, math

原题出自保加利亚 IOI 国家队第一次选拔赛。

[English](README.md) · [Русский](README.ru.md) · **中文** · [Español](README.es.md)

## 任务

一排有 `N` 个盒子（`1 ≤ N ≤ 20`），有 `A` 个相同的红球和 `B` 个相同的蓝球（`0 ≤ A, B ≤ 15`）。每个盒子里可以放任意多个任意颜色的球，盒子可以空着，球也可以不用完。求不同放法的个数。

时间限制：0.6 秒。内存限制：64 MB。

## 输入

一行 `N A B`。

## 输出

放法的个数。

## 评测方式

按词元比较一个整数。测试包括没有球、只有一个盒子、两种颜色数量不等以及超过 64 位有符号整数上限的最大乘积。

## 样例

### 样例 1

输入：

```
3 2 1
```

输出：

```
40
```

## 解法

两种颜色独立。把最多 `A` 个红球放入 `N` 个不同盒子，可唯一扩展为
恰好 `A` 个球放入 `N + 1` 个盒子：未用球放入额外盒。反向只需删除额外盒。
隔板法计数为 `C(N + A,N)`，因此答案是
`C(N + A,N) × C(N + B,N)`。

易读 C++、Go、Java、Rust 基线建立 `TOP = 40` 的 Pascal 三角，再查两项，
时间、空间均 `O(TOP²)`；实际需要的索引至多 35。Python 直接调用两次
`math.comb`，不建表。输入界固定时均为相对合法输入规模的 `O(1)`。
五份原 Accepted 源码保留。

所需系数最多为 `C(35,15) = 3247943160 < 2^32`，不代表更大 Pascal 表的
每个单元都只有 32 位。最大答案 `10549134770590785600` 超过有符号 64 位，
但小于 `2^64`。C++、Go、Rust 用无符号 64 位乘积；Java 保留低 64 位，
用 `Long.toUnsignedString` 输出。Python 整数不限机器字长。

## 优化解法

设一种颜色的球有 m 个。Java 取 k=m、r=N，Go 利用对称性取 k=min(N,m)、r=N+m−k。从 1 开始，第 i 步乘以 r+i 再除以 i，得到 C(r+i,i)，因此每步都能整除。经过 k 步即得 C(N+m,m)。除法前的乘积至多为 15·C(35,15)，可用 64 位有符号整数表示。两种实现均需 O(A+B+1) 次算术运算和 O(1) 个工作字。

## 各语言说明

Go 读取全部 I 个字节再分割字段，输入空间为 O(I)。Java 直接从字节流解析三个 ASCII 整数并输出无符号十进制字符串，省去了 Scanner，但要手动解析。两个紧凑版本都不需要杨辉三角。Go 的实测时间相同，内存减少。其他三种语言的基础版已达标。 Java 的实测时间和内存都低于基础版。

## 解答

### 简单版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交 |
|---|---|---|---|---|---|---|---|
| [1114_combinatorics.cpp](1114_combinatorics.cpp) | G++ 13.2 x64 | combinatorics | O(TOP^2) | AC | 0.001 s | 124 KB | 11331140 |
| [1114_combinatorics.go](1114_combinatorics.go) | Go 1.14 x64 | combinatorics | O(TOP^2) | AC | 0.031 s | 1108 KB | 11331011 |
| [1114_combinatorics.java](1114_combinatorics.java) | Java 1.8 | combinatorics | O(TOP^2) | AC | 0.125 s | 1624 KB | 11331045 |
| [1114_combinatorics.py](1114_combinatorics.py) | Python 3.12 x64 | combinatorics | O(1) under fixed bounds | AC | 0.078 s | 372 KB | 11279224 |
| [1114_combinatorics.rs](1114_combinatorics.rs) | Rust 1.75 x64 | combinatorics | O(TOP^2) | AC | 0.015 s | 216 KB | 11331108 |

### 优化版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交 |
|---|---|---|---|---|---|---|---|
| [1114_combinatorics_optimized.go](1114_combinatorics_optimized.go) | Go 1.14 x64 | combinatorics | O(I+A+B) time; O(I) space | AC | 0.031 s | 912 KB | 11341569 |
| [1114_combinatorics_math_optimized.java](1114_combinatorics_math_optimized.java) | Java 1.8 | combinatorics, math | O(A+B) exact coefficient steps; bounded storage | AC | 0.093 s | 368 KB | 11341590 |
