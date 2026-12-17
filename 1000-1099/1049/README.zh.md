# 1049. 乘积的约数个数的末位数字

[Timus 1049](https://acm.timus.ru/problem.aspx?space=1&num=1049) · 难度 249 · number_theory

原题作者 Stanislav Vasiliev，出自 2000 年 3 月 25 日乌拉尔国立大学大学生程序设计竞赛。

[English](README.md) · [Русский](README.ru.md) · **中文** · [Español](README.es.md)

## 任务

给定十个整数 `a1 … a10`，每个都在 1 到 10000 之间。求乘积 `a1 · … · a10` 的正约数个数的末位数字。

时间限制：2 秒。内存限制：64 MB。

## 输入

十个整数，每行一个。

## 输出

一个数字：约数个数的末位。

## 评测方式

检查器按顺序比较答案词元，忽略空白分隔符的差异。

## 样例

### 样例 1

输入：

```
12
18
5
1
1
1
1
1
1
1
```

输出：

```
2
```

### 样例 2

输入：

```
1
1
1
1
1
1
1
1
1
1
```

输出：

```
1
```

## 解法
若 `P = p1^e1 · p2^e2 · … · pk^ek`，`P` 的约数对每个指数独立地在 `0` 到 `ei` 之间选取，所以 `P` 恰有
`(e1 + 1)(e2 + 1)…(ek + 1)` 个约数。

乘积本身可能有 40 位，但根本用不到它：对每个数用试除法分解到其平方根（最多 100 步），把相同素数的指数相加，
再把各个 `(e + 1)` 模 10 相乘。`O(10 · √10000)`。

简单程序保存 O(D) 个素数/指数记录，D 是 C=10 个输入中不同素因子数，
并非 V=10000 项指数数组。六个最小素数之积为 30030，每个输入最多
贡献五种素因子，故 D≤5C。C++ 使用有序映射，其他基础版使用哈希表。
Python/Rust 另存 O(I) 输入，I 为输入长度；这些存储成本与试除工作分开。

注意事项：

- 必须先把十个数中的指数加起来，再加 `1`：`2 · 2` 有 3 个约数，而不是 `2 · 2` 个；
- 大于平方根的素因子在试除之后剩下来，也要计入；
- 末位可能是 0（48 = `2^4 · 3` 有 10 个约数）。

## 优化解法

Java 先从十个余数中除尽一个试因子，再使用其总指数。当下一试因子的平方超过最大余数时，大于一的余数都是素数，按相同值分组。只有指数已确定时，末位为零才能提前结束。C = 10，V = 10000，时间 O(C√V+C²)，空间 O(C)。

四个版本都先把同一质因子的指数合并，再把各指数加一后的值相乘并对十取模。Go 对每个数先试 2，再只试奇数。Rust 从 2 开始逐一尝试每个整数。试到合数时，它的较小质因子已经从余数中除尽，因此不会产生贡献。两种试除中，一旦候选数的平方超过余数，大于一的余数必为质数。

Go 用字节存储指数，并记录遇到的质数。最大指数为 10 × 13 = 130。最小的六个质数的乘积为 30030，因此一个输入至多含有五个不同的质因子。数组的空间和初始化时间为 O(V)，分解耗时 O(C√V)。

CPython 用最低置位提取二的幂，除尽三后尝试 6k±1。指数字典至多含 O(C log V) 项。

## 各语言说明

优化的 Rust 程序通过 C 运行库读入各个数，用字节数组累加质因子指数。十个数的分解中，任一质因子最多出现 130 次。程序遍历全部 V+1 个计数器，将每个计数加一后乘入答案并对十取模。时间为 O(C√V+V)，空间为 O(V)。实测 Rust 用时与基础版相同，内存更少。Go 和 Java 两项指标都降低了。CPython 更快，但内存用量更大。

## 解答

### 简单版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交 |
|---|---|---|---|---|---|---|---|
| [1049_number_theory.cpp](1049_number_theory.cpp) | G++ 13.2 x64 | number_theory | O(10 · √10000) | AC | 0.015 s | 184 KB | 11278665 |
| [1049_number_theory.go](1049_number_theory.go) | Go 1.14 x64 | number_theory | O(10 · √10000) | AC | 0.031 s | 1108 KB | 11278667 |
| [1049_number_theory.java](1049_number_theory.java) | Java 1.8 | number_theory | O(10 · √10000) | AC | 0.140 s | 3880 KB | 11278675 |
| [1049_number_theory.py](1049_number_theory.py) | Python 3.12 x64 | number_theory | O(10 · √10000) | AC | 0.078 s | 456 KB | 11278673 |
| [1049_number_theory.rs](1049_number_theory.rs) | Rust 1.75 x64 | number_theory | O(10 · √10000) | AC | 0.015 s | 416 KB | 11278679 |

### 优化版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交 |
|---|---|---|---|---|---|---|---|
| [1049_number_theory_optimized.go](1049_number_theory_optimized.go) | Go 1.14 x64 | number_theory | O(C sqrt(V)+V) time; O(V) space | AC | 0.015 s | 308 KB | 11328262 |
| [1049_number_theory_optimized.java](1049_number_theory_optimized.java) | Java 1.8 | number_theory | O(C sqrt(V)+C^2) time; O(C) space | AC | 0.078 s | 332 KB | 11342306 |
| [1049_number_theory_optimized.py](1049_number_theory_optimized.py) | Python 3.12 x64 | number_theory | O(C sqrt(V)) time; O(C log V) prime records | AC | 0.062 s | 556 KB | 11342247 |
| [1049_number_theory_optimized.rs](1049_number_theory_optimized.rs) | Rust 1.75 x64 | number_theory | O(10√M+M), M=10000 | AC | 0.015 s | 56 KB | 11342274 |
