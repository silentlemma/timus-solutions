# 1114. 把至多 A 个和 B 个两种颜色的相同小球放进 N 个盒子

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

比较一个精确整数词元。新Python在CPython 3.12和PyPy 3.10各执行全部5120个合法三元组及12个仓库输入；每种环境另以12个独立进程运行仓库输入。预期答案用逐盒分配DP独立核对，并对每种颜色所有允许已用数量求和，覆盖零球及超过有符号64位的最大答案。保留的Java源码另有绑定哈希的组合数与无符号乘积验证，遍历全部5120个三元组。

## 样例

### 样例 1

输入：

```
2 1 1
```

输出：

```
9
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

Java 用乘法递推计算两个组合数，每次除法均整除，除法前乘积适合 signed long。最终乘积可能超过有符号 64 位，因此用 Long.toUnsignedString 输出低 64 位。

优化 Go 同样精确计算 C(N+A,A) 与 C(N+B,B)，利用对称性分别只做 min(N,A)、min(N,B) 步。完整系数适合 32 位，中间乘积适合 uint64，最终答案小于 2^64。它去掉 Pascal 表及 fmt，以 ioutil.ReadAll、strings.Fields 读取 token，以 strconv 解析和转换无符号整数，以 os 输出。Accepted #11331235 为 0.031 秒 / 920 KB，保留的简单 Go #11331011 为 0.031 秒 / 1108 KB。内存低于 1024 KB，只比较时间，因此优化版本达标。

独立 Python 替代版保留精确乘法递推，只从 sys 导入标准流。当前 PyPy Accepted #11331155 为 0.156 秒 / 252 KB，未达时间目标，保留标记。未变的 CPython math.comb 基础版 #11279224 为 0.078 秒 / 372 KB，覆盖 Python。仅节省内存不构成准入。

设 I 为输入字节数。优化 Go/Python 完整读入，整数大小在题目内有界，时间 O(I+A+B)、空间 O(I)。Go 至多做 min(N,A)+min(N,B) 个系数步骤，另用固定十进制输出缓冲；Java 为 O(A+B) 步和有界存储。所有实质简单版本保留。

## 各语言说明

采用统一[标准](../../RATING_CRITERIA.md)：前十/前 15%，或精确编译器小样本参照并容许一个显示时钟 tick。低于 1024 KB 只看时间。Go #11331235 达到 0.031 秒界限，简单 Pascal 实现保留教学用途。

五个注释修订均有表中对应精确源码的新 Accepted，不把历史测量转移到其他源码。C++ 原始 0.001 秒保留为实际记录；比较策略将自己的时间下限设为 0.015 秒。

优化 Go 系数代码已与独立逐盒分配 DP 比较全部 5120 个合法三元组。Go 1.14.15 构建的实际 Windows 程序通过 12 个保存测试及三个空白/EOF 变体。先前 Python 独立检查仍适用于保留源码。五个语言族均由简单或独立优化文件的 Accepted 覆盖。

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
| [1114_combinatorics_optimized.go](1114_combinatorics_optimized.go) | Go 1.14 x64 | combinatorics | O(I+A+B) time; O(I) space | AC | 0.031 s | 920 KB | 11331235 |
| [1114_combinatorics_math.java](1114_combinatorics_math.java) | Java 1.8 | combinatorics, math | O(A+B) exact coefficient steps; bounded storage | AC | 0.093 s | 372 KB | 11308284 |
| [1114_combinatorics_optimized.py](1114_combinatorics_optimized.py) \* | PyPy 3.10 x64 | combinatorics | O(A+B) exact coefficient steps; bounded storage | AC | 0.156 s | 252 KB | 11331155 |

\* 已接受；尚未达到排名目标，此版本仍可继续优化。
