# 2070. 因数个数为质数的质数幂

[Timus 2070](https://acm.timus.ru/problem.aspx?space=1&num=2070) · 难度 235 · number_theory

原题作者 Alexey Danilyuk，出自 2015 年乌拉尔地区团体程序设计竞赛。

[English](README.md) · [Русский](README.ru.md) · **中文** · [Español](README.es.md)

## 任务

一个人认为整数是质数时有趣，另一个人认为整数的正因数个数是质数时有趣。若两人看法一致（都认为有趣或都认为无趣），这个数就令人满意。统计 [L; R] 中令人满意的整数个数。时间限制 2 秒，内存限制 64 MB。

## 输入

唯一一行包含两个整数 L 和 R（2 ≤ L ≤ R ≤ 10¹²）。

## 输出

[L; R] 中令人满意的整数个数。

## 评测方式

本地检查器统一换行符并忽略输出末尾的空白。开头的空格和多余的词元会影响结果。

## 样例

### 样例 1

输入：

```
8 18
```

输出：

```
9
```

### 样例 2

输入：

```
25 25
```

输出：

```
0
```

### 样例 3

输入：

```
60 150
```

输出：

```
88
```

## 解法

质数有 2 个因数，而 2 是质数，所以每个质数两人都认为有趣。合数只要因数个数不是质数就令人满意。对 x = p₁^a₁ · … · pₛ^aₛ，因数个数为 (a₁ + 1) · … · (aₛ + 1)，乘积是质数只可能在只有一个因子时。所以不满意的数恰好是质数的幂 p^k，其中 k ≥ 2 且 k + 1 为质数，答案是 R − L + 1 减去它们在 [L; R] 中的个数。

由于 k ≥ 2 时 p^k ≤ 10¹²，这样的 p 都不超过 10⁶。筛出 10⁶ 以内的质数，对每个满足 p² ≤ R 的质数 p，依次枚举 p²、p³、… 直到 R，统计不小于 L 且指数加一为质数的那些。大于 10⁴ 的质数只有平方一项，所以枚举很短；主要耗时在筛法，O(N log log N)，N = 10⁶。

前面的幂枚举描述基础 C++、Go、Java、Rust。基础 Python 一次计素数平方：筛数组切片 [isqrt(L-1)+1, isqrt(R)] 的长度减合数标记之和；再对不超过带余量立方根界的素数，从 p^3 开始枚举高次幂，仅保留指数加一为素数者。立方有四个因数，不计入排除数。切片副本和完整筛仍用 O(N) 字节，是同一补集证明的另一实现。

对有界整数采用单位代价算术。基础固定筛 N=10^6，时间 O(N log log N)。C++ 标记位压缩为 O(N) 位；Go、Java、Rust、Python 为 O(N) 字节，包括 Python 临时切片。令 I 为输入文本长度，两种 Rust 还保留 O(I) 文本，Python 输入行至多 I 字节；对应界包含这部分。

自编例1的8..18仅排除9=3^2、16=2^4，剩9。例2只有25=5^2，答案0。例3排除64=2^6、81=3^4、121=11^2，91个数减3得到88。

## 优化解法

将素数平方与其他合格偶次幂分开。用以不同整数商为状态的素数计数 DP，计算所需平方根以内的素数个数。只有更高次幂需要显式筛，其素数底数不超过四次根。按基础数论证明统计合格指数，用前缀计数相减得到区间答案。整数修正根值，避免浮点边界错误。

M=floor(sqrt(R))，F=1000 为高次幂固定筛上限，P 为不超过 F 的素数数目。当 n ≥ 2 时，prime_count(n) 使用两个长度为 floor(sqrt(n))+1 的数组，每个长度至多为 floor(sqrt(M))+1，两次调用顺序执行。DP 空间 O(sqrt(M)+F) 个单元；Rust 文本／Python 输入行计入后为 O(sqrt(M)+F+I)。完整保守时间 O(M^(3/4)+F log log F+P log R+I)。按 M^(1/4) 分割素数，前 O(M^(1/4)) 项各处理 O(sqrt(M)) 状态，剩余大状态工作由 sum M/p^2=O(M^(3/4)) 控制；小状态倒序更新保留前一层。平方用两次素数计数之差，高偶次幂从四次方开始乘 p^2。计数和指数很小，幂及区间答案用64位整数。

初始 g(v) = v − 1，统计 2 到 v。处理 p 前保留小于 p 的素数以及没有更小素因子的数，因此 g(p) > g(p−1) 表明 p 为素数。对 v ≥ p² 降序处理，从 g(v) 减去 g(⌊v/p⌋) − g(p−1)，即不小于 p 的剩余余因子个数，恰好删去最小素因子为 p 的合数。降序保证读到更新前的值。处理完 ⌊√n⌋ 后合数全部删去，g(n) = π(n)。n < 2 时返回零。

## 语言说明

Java 优化版对不超过 M 的奇数使用字节筛。直接统计素数平方，再对不超过 floor(√M) 的底数枚举更高偶次幂。修正整数根并在乘法前用除法检查边界。时间 O(M log log M + √M log R)，空间 O(M) 字节。

## 解答

### 简单版本

| 解法 | 语言 | 方法 | 复杂度 | 结果 | 时间 | 内存 | 提交 |
|---|---|---|---|---|---|---|---|
| [2070_number_theory.cpp](2070_number_theory.cpp) | G++ 13.2 x64 | number_theory | O(N log log N+I) time; O(N) bits | AC | 0.015 s | 284 KB | 11309222 |
| [2070_number_theory.go](2070_number_theory.go) | Go 1.14 x64 | number_theory | O(N log log N+I) time; O(N) bytes | AC | 0.031 s | 2136 KB | 11294446 |
| [2070_number_theory.java](2070_number_theory.java) | Java 1.8 | number_theory | O(N log log N+I) time; O(N) bytes | AC | 0.140 s | 2584 KB | 11309223 |
| [2070_number_theory.py](2070_number_theory.py) | Python 3.12 x64 | number_theory | O(N log log N+I) time; O(N+I) space | AC | 0.109 s | 2772 KB | 11309224 |
| [2070_number_theory.rs](2070_number_theory.rs) | Rust 1.75 x64 | number_theory | O(N log log N+I) time; O(N+I) space | AC | 0.046 s | 1200 KB | 11309225 |

### 优化版本

| 解法 | 语言 | 方法 | 复杂度 | 结果 | 时间 | 内存 | 提交 |
|---|---|---|---|---|---|---|---|
| [2070_number_theory_dp_optimized.cpp](2070_number_theory_dp_optimized.cpp) | G++ 13.2 x64 | number_theory, dp | O(M^(3/4)+F log log F+P log R+I) time; O(sqrt(M)+F) space | AC | 0.015 s | 172 KB | 11308159 |
| [2070_number_theory_dp_optimized.go](2070_number_theory_dp_optimized.go) | Go 1.14 x64 | number_theory, dp | O(M^(3/4)+F log log F+P log R+I) time; O(sqrt(M)+F) space | AC | 0.031 s | 1116 KB | 11308162 |
| [2070_number_theory_dp_optimized.py](2070_number_theory_dp_optimized.py) | Python 3.12 x64 | number_theory, dp | O(M^(3/4)+F log log F+P log R+I) time; O(sqrt(M)+F+I) space | AC | 0.093 s | 940 KB | 11308156 |
| [2070_number_theory_dp_optimized.rs](2070_number_theory_dp_optimized.rs) | Rust 1.75 x64 | number_theory, dp | O(M^(3/4)+F log log F+P log R+I) time; O(sqrt(M)+F+I) space | AC | 0.046 s | 228 KB | 11308166 |
| [2070_number_theory_optimized.java](2070_number_theory_optimized.java) | Java 1.8 | number_theory | O(M log log M+sqrt(M) log R) time; O(M) bytes | AC | 0.109 s | 892 KB | 11327837 |
