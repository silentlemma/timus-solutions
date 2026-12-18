# 1385. 能被前后两半整除的数有多少

[Timus 1385](https://acm.timus.ru/problem.aspx?space=1&num=1385) · 难度 247 · math

原题作者 Alexander Ipatov，出自 2005 年 8 月彼得罗扎沃茨克夏季集训。

[English](README.md) · [Русский](README.ru.md) · **中文** · [Español](README.es.md)

## 任务

一个没有前导零的 2N 位数，如果它既能被前 N 位组成的数整除，又能被后 N 位
组成的数整除，就称为有趣的数。求 2N 位有趣数的个数，1 ≤ N ≤ 10 000。

时间限制：1 秒。内存限制：64 MB。

## 输入

数 N。

## 输出

个数。

## 评测方式

检查器按顺序比较答案词元，忽略空白分隔符的差异。

## 样例

### 样例 1

输入:

```
2
```

输出:

```
155
```

当 N = 2 时，后半段可以是前半段的 1、2、4 或 5 倍。前半段对应的取值范围分别为 10–99、10–49、10–24 和 10–19。总数为 90 + 40 + 15 + 10 = 155。

## 解法

写作 `A*M+B`，其中 `M=10^N`、`M/10≤A<M`、`0≤B<M`。后半段允许前导零，
但作为除数必须非零。A 整除整体意味着 `B=k*A`，`1≤k≤9`。再由
`k*A | A*M+B` 得 `k | M`。每个合法 k 对应 `A=M/10..M/k−1`，共
`M/k−M/10` 种；不同 k 的方案不相交，直接相加。

教学 Go、Java、Python 用标准大整数直接算 M，枚举 k=1..9 并精确除法。存储
`O(N)` 个十进制位，算术和十进制转换的保守界为 `O(N²)`。Python 关闭默认整数
十进制转换位数限制，否则合法大 N 会失败。结果不能装入普通固定宽度整数。
旧公式源码全部保留；C++、Rust 标准库没有对应的大整数类型，采用已证明的闭式。

## 优化解法

N = 1、2、3 时求和得到 14、155、1575。自 N = 3 起，小于十的因数固定为 1、2、4、5、8。每多一位，各项都乘十。因此 N ≥ 3 时在 1575 后补 N − 3 个零。C++、Go、Java 和 Rust 优化版在 min(N, 3) 处计算前缀，用固定缓冲区输出后缀，时间 O(N)，额外空间 O(1)。前缀有 min(N, 3) + 1 位，Java 可从后向前填充。

## 各语言说明

Go、Java 和 Python 还提供大整数直接计算。Python 在直接计算时解除十进制转换位数限制，使用简短公式时则用 O(N) 空间构造结果字符串。Rust 缺少可比提交，已按算法审核。

实测 Java 和 Python 公式版与各自最快的基础版用时相同，内存更少。Java 复用输入数组输出。C++ 和 Rust 流式输出零后缀，在相同用时下节省内存。Go 两项都有改善。

## 解答

### 简单版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交 |
|---|---|---|---|---|---|---|---|
| [1385_math.cpp](1385_math.cpp) | G++ 13.2 x64 | math | O(N) output time; O(N) string space | AC | 0.015 s | 372 KB | 11285827 |
| [1385_math_number_theory.go](1385_math_number_theory.go) | Go 1.14 x64 | math, number_theory | O(N^2) conservative arithmetic/conversion; O(N) digits | AC | 0.031 s | 1428 KB | 11308776 |
| [1385_math_number_theory.java](1385_math_number_theory.java) | Java 1.8 | math, number_theory | O(N^2) conservative arithmetic/conversion; O(N) digits | AC | 0.078 s | 1388 KB | 11308767 |
| [1385_math_number_theory.py](1385_math_number_theory.py) | Python 3.12 x64 | math, number_theory | O(N^2) conservative arithmetic/conversion; O(N) digits | AC | 0.078 s | 608 KB | 11308764 |
| [1385_math.rs](1385_math.rs) | Rust 1.75 x64 | math | O(N) output time; O(N) string space | AC | 0.015 s | 224 KB | 11285843 |
| [1385_math.go](1385_math.go) | Go 1.14 x64 | math | O(N) output time; O(N) string space | AC | 0.031 s | 1116 KB | 11285831 |
| [1385_math.java](1385_math.java) | Java 1.8 | math | O(N) output time; O(N) string space | AC | 0.109 s | 1648 KB | 11285839 |

### 优化版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交 |
|---|---|---|---|---|---|---|---|
| [1385_math_optimized.py](1385_math_optimized.py) | Python 3.12 x64 | math | O(N) output time; O(N) string space | AC | 0.078 s | 392 KB | 11285836 |
| [1385_math_optimized.cpp](1385_math_optimized.cpp) | G++ 13.2 x64 | math | O(N) output time; O(1) auxiliary space | AC | 0.015 s | 120 KB | 11308752 |
| [1385_math_optimized.java](1385_math_optimized.java) | Java 1.8 | math | O(N) output time; O(1) auxiliary space | AC | 0.078 s | 340 KB | 11341963 |
| [1385_math_optimized.go](1385_math_optimized.go) | Go 1.14 x64 | math | O(N) time; O(1) space | AC | 0.015 s | 280 KB | 11328274 |
| [1385_math_optimized.rs](1385_math_optimized.rs) | Rust 1.75 x64 | math | O(N) | AC | 0.015 s | 52 KB | 11342360 |
