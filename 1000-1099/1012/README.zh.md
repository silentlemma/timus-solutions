# 1012. 统计没有两个相邻零的 K 进制数（高精度版）

[Timus 1012](https://acm.timus.ru/problem.aspx?space=1&num=1012) · 难度 181 · dp

原题是[第 1009 题](../1009/README.zh.md)的加强版。

[English](README.md) · [Русский](README.ru.md) · **中文** · [Español](README.es.md)

## 任务

统计 `K` 进制下的 `N` 位数（首位不为零）中，数字里没有两个连续零的个数。`2 ≤ K ≤ 10`，`N ≥ 2`，
`N + K ≤ 1800`。

时间限制：0.5 秒。内存限制：16 MB。

## 输入

十进制整数 `N` 和 `K`，各占一行。

## 输出

以十进制输出完整的个数，不取模。

## 评测方式

按记号逐一比较输出，多余的空白字符不影响结果。

## 样例

### 样例 1

输入：

```
4
2
```

输出：

```
5
```

### 样例 2

输入：

```
3
10
```

输出：

```
891
```

## 题解

递推与[第 1009 题](../1009/README.zh.md)相同：按最后一位统计合法前缀，`zero` 以 `0` 结尾，`other`
以非零数字结尾：

- `zero' = other`；
- `other' = (zero + other) · (K - 1)`；

初值 `zero = 0`、`other = K - 1`，`N` 位之后答案为 `zero + other`。

变化的是规模：答案最多约 1 800 位十进制数字，因此需要高精度运算。只用到两种运算——
两个大数相加、大整数乘小整数——都与长度成线性。把大数存成以 `10^9` 为基的“数位”数组，低位在前：一位乘以
`K - 1` 再加进位不超过 64 位。共 `N` 步，每步 `O(L)`，`L` 为答案的段数：约 `1800 · 200` 次运算。

只保留当前两个值，内存为 `O(L)`；保存全部 `N` 个大数的表也放得下，但没有必要。

注意事项：

- 64 位整数大约在 20 位数字后溢出：简单版本的解法在这里是错的；
- 输出以 `10^9` 为基的各段时，除最高段外每段都要补前导零到 9 位。

## 优化解法

C++、Java 和 Rust 使用两个长度为 201、基数为 10⁹ 的数组，一次遍历完成加法和小整数乘法。先读两个旧值再覆盖。设 B = 10⁹，输入进位至多 17，则中间值至多为 2(B−1)·9 + 17 = 18B−1，64 位足够，下一进位也至多为 17。所有前缀计数均小于 Kᴺ ≤ 10ᴺ，且 N < 1800，故 200 块就够。定长数组避免每步分配内存。C++ 和 Rust 耗时相同而内存更少，Java 两项均改善。

## 各语言说明

Go 用 math/big，Python 用内置整数，基础 Java 用 BigInteger。基础 C++ 和 Rust 动态扩展分块向量。因 L = O(N)，O(N·L) 包含 L 块的运算及至多二次的十进制转换。动态算术占 O(L) 空间，固定数组预留全部容量。保存 I 字节输入时另加 O(I)。

## 题解代码

### 简单版本

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1012_dp.cpp](1012_dp.cpp) | G++ 13.2 x64 | dp | O(N·L), L = length of the answer | AC | 0.015 s | 268 KB | 11278066 |
| [1012_dp.go](1012_dp.go) | Go 1.14 x64 | dp | O(N·L), L = length of the answer | AC | 0.015 s | 2056 KB | 11278067 |
| [1012_dp.java](1012_dp.java) | Java 1.8 | dp | O(N·L), L = length of the answer | AC | 0.125 s | 3860 KB | 11278076 |
| [1012_dp.py](1012_dp.py) | Python 3.12 x64 | dp | O(N·L), L = length of the answer | AC | 0.062 s | 340 KB | 11278071 |
| [1012_dp.rs](1012_dp.rs) | Rust 1.75 x64 | dp | O(N·L), L = length of the answer | AC | 0.015 s | 520 KB | 11278084 |

### 优化版本

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1012_dp_optimized.cpp](1012_dp_optimized.cpp) | G++ 13.2 x64 | dp | O(N·L), L = length of the answer | AC | 0.015 s | 112 KB | 11307305 |
| [1012_dp_optimized.java](1012_dp_optimized.java) | Java 1.8 | dp | O(N·L), L = length of the answer | AC | 0.093 s | 424 KB | 11307307 |
| [1012_dp_optimized.rs](1012_dp_optimized.rs) | Rust 1.75 x64 | dp | O(N·L), L = length of the answer | AC | 0.015 s | 216 KB | 11307310 |
