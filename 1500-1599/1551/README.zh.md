# 1551. 保证同一地区选手互不对阵的最多轮数

[Timus 1551](https://acm.timus.ru/problem.aspx?space=1&num=1551) · 难度 257 · math, sorting

原题作者 Sergey Pupyrev，出自 2007 年 4 月 21 日在叶卡捷琳堡举行的第十一届乌拉尔大学生团体程序设计锦标赛。

[English](README.md) · [Русский](README.ru.md) · **中文** · [Español](README.es.md)

## 任务

一场淘汰赛有 2ᴺ 名相扑选手（1 ≤ N ≤ 10），共 N 轮；每名选手代表一个县。组织者可以选择初始
对阵表。求最大的 K，使得存在某个对阵表，无论比赛结果如何，至少有 K 轮中不会有同县选手相遇。

时间限制：1 秒。内存限制：64 MB。

## 输入

N，然后 2ᴺ 行，每行是选手名和所属县。
两个字段都由 1–30 个拉丁字母组成。

## 输出

K。

## 评测方式

本地检查器统一换行符并忽略输出末尾的空白。开头的空格和多余的词元会影响结果。

## 样例

### 样例 1

输入:

```
3
Ada Cedar
Bert Maple
Cora Oak
Dane Pine
Ella Cedar
Finn Maple
Gina Oak
Hale Pine
```

输出:

```
2
```

## 解法

第 r 轮把规模为 2^(r−1) 的块两两配对，由于块中任何选手都可能胜出，第 r 轮安全当且仅当每个规
模为 2^r 的块的两半没有共同的县。

取人数最多的县，设有 c 名选手，并让该县选手在对阵其他县时总是获胜。该县选手只有互相对阵时才会
被淘汰，每个不安全的轮次最多将其人数减少一半。因此，从 c 人减少到一人至少需要 ⌈log₂ c⌉ 个
不安全的轮次，所以 K ≤ N − ⌈log₂ c⌉。

这个上界可以达到：对最大的 c 取 k = ⌈log₂ c⌉，把选手按县排序后轮流分进顶部 k 层的 2ᵏ 个块。
每个县至多 2ᵏ 人，所以他们落在不同的块里；每个块内的人都来自不同的县，所以前 N − k 轮都安全。
因此答案为 N − ⌈log₂ c⌉。统计各县人数并取最大值，将 k 从零开始递增，直到 2ᵏ ≥ c，输出 N − k。

当 N ≤ 3 时，可以枚举所有初始对阵表来独立验证公式，只是都道府县名称不同的对阵表视为相同。对每张表，枚举每轮所有可能的胜者组合，取安全轮数的最小值。对每个都道府县人数多重集，在相应的所有对阵表中取这个最小值的最大值。选手人数为 2、4 和 8 时，分别有 2、5 和 22 种这样的人数多重集。

注意事项：

- 只有一个县时没有安全的轮次（测试 02、04）；
- c = 4 只需两轮不安全，c = 5 需要三轮（测试 06、07）；
- 县名按原样比较，Tokyo 和 tokyo 不同（测试 08）。
- 选手名不影响计数；但两个字段仍须由 1–30 个拉丁字母组成，不能带数字后缀（测试 04–07）。

设M = 2^N，不同地区数U，字段最大长度L ≤ 30。C++有序map计数时间O(ML log(U+1))；Go、Java、Python和Rust哈希计数期望O(ML)，另加读取I字节输入的O(I)。频率存储O(UL)。Python和简单Rust还保留完整输入及词元引用，额外O(I+M)。Python 排序存储 O(ML) 的键数据和 O(M) 个字符串引用，每次比较至多检查 L 个字符。Rust 直接存储 M 个补齐到 W = 30 字节的键。即使 L 较小，比较时也可能检查全部 W 个字节。两种排序都进行 O(M log M) 次比较。 标量上取整对数计算仅用O(1)状态。证明构造使用2^k个大小2^(N-k)的块，而非k个块。

## 优化解法

答案仍只依赖最大都道府县频数 c：`N−ceil(log2 c)`。紧凑 C++/Java 读取时丢弃选手姓名并立即更新最大频数；C++ 保留有序 map，Java 使用 hash map 及有界字节输入。Python 只保留都道府县字符串，排序后求最长相同段。每个名称恰为一个连续块，块长就是频数。这样省去 Counter 导入、选手姓名词元及独立哈希表项。Python 用 `O(M log M)` 排序（`M=2^N`）替代期望线性时间的哈希计数。比较完整且区分大小写的字符串，不用可能碰撞的指纹。`bit_length(c−1)` 精确给出向上取整对数。包括直接 Counter 在内的简单版本全部保留。

## 各语言说明

Rust 对定宽的地区键进行原地排序。输入只含拉丁字母，因此末尾补零可以区分长度不同、前缀相同的名称。由于 M ≤ 1024，连续段长度可存入 u16。排序需要 O(M log M·W) 时间，向量占 O(MW) 空间。

C++ 用时相同而内存更少，Java、Python 和 Rust 的用时和内存都减少了。在 Python 中，排序相对哈希的实测优势取决于输入数据和具体实现。

## 解答

### 简单版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交 |
|---|---|---|---|---|---|---|---|
| [1551_math.cpp](1551_math.cpp) | G++ 13.2 x64 | math | O(M log M) | AC | 0.015 s | 528 KB | 11333877 |
| [1551_math.go](1551_math.go) | Go 1.14 x64 | math | O(M) expected frequency work, M=2^N | AC | 0.031 s | 1268 KB | 11333215 |
| [1551_math.java](1551_math.java) | Java 1.8 | math | O(M) expected frequency work, M=2^N | AC | 0.14 s | 3284 KB | 11333878 |
| [1551_math.py](1551_math.py) | Python 3.12 x64 | math | O(M) expected frequency work, M=2^N | AC | 0.093 s | 808 KB | 11333492 |
| [1551_math.rs](1551_math.rs) | Rust 1.75 x64 | math | O(M) expected frequency work, M=2^N | AC | 0.031 s | 564 KB | 11333953 |

### 优化版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交 |
|---|---|---|---|---|---|---|---|
| [1551_math_optimized.cpp](1551_math_optimized.cpp) | G++ 13.2 x64 | math | O(M log M) | AC | 0.015 s | 308 KB | 11309254 |
| [1551_math_optimized.java](1551_math_optimized.java) | Java 1.8 | math | O(M) expected frequency work, M=2^N | AC | 0.093 s | 548 KB | 11342373 |
| [1551_math_sorting_optimized.py](1551_math_sorting_optimized.py) | Python 3.12 x64 | math, sorting | O(M log M) time; O(M) strings | AC | 0.062 s | 532 KB | 11342382 |
| [1551_math_sorting_optimized.rs](1551_math_sorting_optimized.rs) | Rust 1.75 x64 | math, sorting | O(M log M·W) time; O(MW) space | AC | 0.015 s | 100 KB | 11342378 |
