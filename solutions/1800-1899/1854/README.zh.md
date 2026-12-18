# 1854. 与帕提亚的谈判

[Timus 1854](https://acm.timus.ru/problem.aspx?space=1&num=1854) · 难度 424 · number_theory

原题作者 Grigoriy Nazarov，出自 2011 年 8 月彼得罗扎沃茨克夏季集训的 Ural SU Team.GOV Contest。

[English](README.md) · [Русский](README.ru.md) · **中文** · [Español](README.es.md)

## 任务

给定正奇数 n，求它的最大奇数因子，且该因子有奇数个正约数。时间限制：0.5 秒。内存限制：64 MB。

## 输入

一个奇数 n（1 ≤ n ≤ 10¹⁸ − 1）。

## 输出

最大的满足条件的神的数目。

## 评测方式

仓库精确比较一个整数记号。不同整数、小数格式、多余记号或缺失答案失败，允许周围空白变化。答案没有浮点容差。

## 样例

### 样例 1

输入：

```
42525
```

输出：

```
2025
```

## 解法

d 的约数按 k 与 d/k 配对，约数数量为奇数当且仅当一对重合，即 d 为完全平方。奇数 n 的因子全奇，答案是最大平方因子，即各素数幂 p^e 的 p^(2 floor(e/2)) 之积。

设 N 为原输入，m 为缩小余数。枚举奇数 p，当 p³≤m 时除尽它的幂，答案保留最大偶数次幂。较小素因子已去除后，合数候选不会再整除 m。循环结束 m 不可能含三个有重数素因子，否则最小者≤立方根且已被除去。余数是 1、素数、两不同素数之积或素数平方，仅非平凡平方贡献；精确平方检验也安全处理 m=1，无需分解到 sqrt(N)。

教学 C++/Go/Java/Rust 枚举 O(N^(1/3)) 候选，在 N<10¹⁸ 下算术状态常数；浮点平方根猜测用整数比较修正。读 I 字节 O(I)，标准输入最多十八位数字及换行，并非增长的集合。

教学 Python 还有无条件预处理：R=10⁶，建立 R+1 字节标志并筛倍数，O(R log log R) 时间、O(R) 空间，n=1 也如此。之后仍扫描奇候选，只在素数标志为真时试除，并未建立素数列表。总 O(R log log R+N^(1/3)) 时间、O(R) 空间，另加输入字节；精确 isqrt 不用浮点猜测。

自编例 42525=3⁵·5²·7，取偶数幂得 3⁴·5²=2025。大素数平方可能留到最后，必须识别；整数比较避免把靠近平方的非平方误判。

## 优化解法

Go、Rust 在初始及每次成功去掉素因子后检查余数平方；平方余数本身就是最大平方因子，可乘入并立即返回。两版仍枚举奇数，不用 Python 的轮。整数二分根上界 10⁹+1，若成功去除 t 个不同因子，则在 O(N^(1/3)) 候选之外有 O((t+1) log(N+1)) 工作，t≤log₃ N。算术空间常数。

紧凑 Python 先除尽 3，再只试 6k−1、6k+1，精确 isqrt 提供同样早退。不建百万筛表或答案表；给定最多 60 位整数范围内 O(N^(1/3)) 候选及常数算术状态。另保留易读筛法。

下一个奇数立方至多 1000001³<2⁶³，(10⁹+1)² 也适合有符号 64 位。累计因子是 N 的平方因子，乘最终平方余数不超过 N。Go 用标准句柄有界缓冲；Rust 用 C 入口/getchar/putchar 及二十字节输出，足够十八位答案和换行。

测量对：Go 0.031 s/1160 KB→0.031 s/280 KB；Rust 0.062 s/224 KB→0.031 s/48 KB；教学 CPython 3.12 0.171 s/1928 KB→紧凑 PyPy 3.10 0.125 s/1068 KB。Python 同时换源码和解释器，不能单独归因算法或运行时。保留简单版，C++、Java 已达标，不复制相同紧凑文件。

## 各语言说明

教学 C++/Go/Java/Rust 都用浮点根猜测加整数修正、奇候选。Python 基础版始终分配固定筛表，紧凑版是 6k±1/isqrt。紧凑 Go/Rust 二分根约三十次迭代，只在初始、成功因子后及末尾调用。输入输出缓冲常数，简单 Rust 保留单个 String。表中区分 N、输入长度、算术宽度和固定筛参数。

统一[排名标准](../../RATING_CRITERIA.md)，无独立第一名目标。C++ 当前对手 50，教学时间 1/51、112 KB，只查时间通过。Java 对手 14，教学时间 7/15、488 KB，通过前十；删除简单版多余标记，保留简单版不标为优化目标。

紧凑 PyPy 有十二个精确对手，用当前族普通排名：时间 2/23、内存 7/23 两项前十通过。1068 KB 需查内存，无星号正确。教学 CPython 有十个精确对手，规定第三参考 11125224 为 0.156 s/1200 KB，限 0.17940 s、1380 KB；教学 0.171 s/1928 KB 时间通过但内存失败，仍保留易懂文件，由 PyPy 覆盖该族。

Go、Rust 各版本均无合格外部提交，数值名次未知。保留紧凑版历史标记，以针对已接受 C++ 的独立人工算法审查定性覆盖，不是测得失败或虚构第一。全部源代码、Accepted ID、时间/内存对保留。

## 解答

### 简单版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交 |
|---|---|---|---|---|---|---|---|
| [1854_number_theory.cpp](1854_number_theory.cpp) | G++ 13.2 x64 | number_theory | O(N^(1/3)) trials; O(1) arithmetic state | AC | 0.015 s | 112 KB | 11327561 |
| [1854_number_theory.go](1854_number_theory.go) | Go 1.14 x64 | number_theory | O(N^(1/3)) trials; O(1) arithmetic state | AC | 0.031 s | 1160 KB | 11290776 |
| [1854_number_theory.java](1854_number_theory.java) | Java 1.8 | number_theory | O(N^(1/3)) trials; O(1) arithmetic state | AC | 0.125 s | 488 KB | 11327560 |
| [1854_number_theory.py](1854_number_theory.py) | Python 3.12 x64 | number_theory | O(R log log R + N^(1/3)) time; O(R) space | AC | 0.171 s | 1928 KB | 11327562 |
| [1854_number_theory.rs](1854_number_theory.rs) | Rust 1.75 x64 | number_theory | O(N^(1/3)) trials; O(1) arithmetic state | AC | 0.062 s | 224 KB | 11290781 |

### 优化版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交 |
|---|---|---|---|---|---|---|---|
| [1854_number_theory_optimized.go](1854_number_theory_optimized.go) \* | Go 1.14 x64 | number_theory | O(N^(1/3)+(t+1) log(N+1)) time; O(1) state | AC | 0.031 s | 280 KB | 11314959 |
| [1854_number_theory_optimized.py](1854_number_theory_optimized.py) | PyPy 3.10 x64 | number_theory | O(N^(1/3)) trials; O(1) arithmetic state | AC | 0.125 s | 1068 KB | 11327061 |
| [1854_number_theory_optimized.rs](1854_number_theory_optimized.rs) \* | Rust 1.75 x64 | number_theory | O(N^(1/3)+(t+1) log(N+1)) time; O(1) state | AC | 0.031 s | 48 KB | 11314970 |

\* Go/Rust 替代版已接受，但没有合格对手，数值名次未知。保留历史标记，独立绑定源码的算法审查提供定性覆盖。
