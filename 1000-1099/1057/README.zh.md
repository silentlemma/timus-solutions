# 1057. 区间内 K 个不同的 B 的幂之和

[Timus 1057](https://acm.timus.ru/problem.aspx?space=1&num=1057) · 难度 718 · combinatorics

原题出自雷宾斯克国立航空学院。

[English](README.md) · [Русский](README.ru.md) · **中文** · [Español](README.es.md)

## 任务

统计区间 `[X, Y]`（`1 ≤ X ≤ Y ≤ 2^31 − 1`）内恰好是 `K` 个不同的 `B` 的整数次幂之和的整数个数（`1 ≤ K ≤ 20`，
`2 ≤ B ≤ 10`）。

时间限制：1 秒。内存限制：64 MB。

## 输入

`X` 和 `Y`，然后是 `K`，再然后是 `B`。

## 输出

个数。

## 评测方式

按记号逐一比较输出，多余的空白字符不影响结果。

## 样例

### 样例 1

输入：

```
15 20
2
2
```

输出：

```
3
```

### 样例 2

输入：

```
1 100
1
10
```

输出：

```
3
```

## 题解

`B` 的不同负次幂之和小于 1，所以整数和只用非负指数。这样的数恰好是 `B` 进制下各位都是 0 或 1、且有 `K` 个 1
的数。用函数 `f(n)` 统计 `[0, n]` 内这样的数；答案为 `f(Y) − f(X − 1)`。

计算 `f(n)` 时，把 `n` 写成 `B` 进制（最多 31 位）：

1. 若有位大于 1，取其中最高位，那么任何在这一位之上与 `n` 相同的 0/1 串，无论后面是什么都小于 `n`，所以可以把这一位及其后
   所有位都换成 1，而不改变计数；
2. 现在所有位都是 0 或 1：从高位往下走，记录已取的 1 的个数；在某个为 1 的位上若改选 0，则较低的 `i` 位可以
   任意，贡献 `C(i, K − ones)` 个数；选 1 则继续；
3. 最后，若得到的上界恰有 `K` 个 1，也计入。

借助一张小的二项式系数表，复杂度 `O(log_B Y)`。

注意事项：

- `B` 进制的各位必须是 0 或 1；出现 2 或更大的数字就不是*不同*幂之和了；
- `X = 1` 时 `f(X − 1)` 即 `f(0) = 0`；
- `B = 10` 时 `2^31` 以下只有 10 个位置，所以 `K > 10` 时答案为 0。

## 各语言说明

- **C++**、**Go**、**Java**、**Rust**：到 32 的杨辉三角。**Python**：`math.comb`，当 `k > n` 时返回 0。

## 优化解法

Rust 扫描 B 进制数位，并用预先计算的杨辉三角统计剩余选择。 Rust 1.75 x64（提交 11323261）的运行时间从 0.015 秒变为 0.015 秒，内存从 236 KB 变为 44 KB。

优化 Rust 计算 count_at_most(Y) 和 count_at_most(X−1)。较大的端点 Y
限制两次数位扫描，所以算法工作量为 O(1+log_B Y)，包括单数位边界。
帕斯卡表按题目限制固定并在编译时计算；输入解析另扫描读入字节。

PyPy 版按底数的幂从大到小扫描上界，需要时才计算二项式系数，无需保存各位数字。 提交 11323987 用时 0.125 秒、占用 268 KB，简单版则为 0.078 秒和 500 KB。

Python 从高位向低位扫描上界，按需计算二项式系数。遇到大于一的数字时结束扫描，因为剩余的零一组合都小于上界。

**简单版本的 Timus 提交记录**

G++ 13.2 x64 №11321895 · Java 1.8 №11321896 · Go 1.14 x64 №11322186 · Python 3.12 x64 №11322187 · Rust 1.75 x64 №11322188.

Go 从最高位扫到最低位，并随扫描更新剩余数位的二项式系数。 Go 1.14 x64（提交 11322843）的运行时间从 0.031 秒变为 0.015 秒，内存从 1072 KB 变为 276 KB。

Java 直接从输入流读取四个整数，按底数的幂从大到小扫描上界。需要时才计算二项式系数，额外空间为常数。 提交 11323981 用时 0.093 秒、占用 384 KB，简单版则为 0.109 秒和 1624 KB。

## 题解代码

### 简单版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交 |
|----|----|----|-----|------|----|----|---|
| [1057_combinatorics.cpp](1057_combinatorics.cpp) | G++ 13.2 x64 | combinatorics | O(log Y) | AC | 0.015 s | 188 KB | 11321895 |
| [1057_combinatorics.go](1057_combinatorics.go) | Go 1.14 x64 | combinatorics | O(log Y) | AC | 0.031 s | 1072 KB | 11322186 |
| [1057_combinatorics.java](1057_combinatorics.java) | Java 1.8 | combinatorics | O(log Y) | AC | 0.109 s | 1624 KB | 11321896 |
| [1057_combinatorics.py](1057_combinatorics.py) | Python 3.12 x64 | combinatorics | O(log Y) | AC | 0.078 s | 500 KB | 11322187 |
| [1057_combinatorics.rs](1057_combinatorics.rs) | Rust 1.75 x64 | combinatorics | O(log Y) | AC | 0.015 s | 236 KB | 11322188 |

### 优化版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交 |
|----|----|----|-----|------|----|----|---|
| [1057_combinatorics_optimized.rs](1057_combinatorics_optimized.rs) | Rust 1.75 x64 | combinatorics | O(1 + log_B Y) | AC | 0.015 s | 44 KB | 11323261 |
| [1057_combinatorics_optimized.py](1057_combinatorics_optimized.py) | PyPy 3.10 x64 | combinatorics | O((log Y)²) | AC | 0.125 s | 268 KB | 11323987 |
| [1057_combinatorics_optimized.go](1057_combinatorics_optimized.go) | Go 1.14 x64 | combinatorics | O(log Y) | AC | 0.015 s | 276 KB | 11322843 |
| [1057_combinatorics_optimized.java](1057_combinatorics_optimized.java) | Java 1.8 | combinatorics | O((log Y)²) | AC | 0.093 s | 384 KB | 11323981 |
