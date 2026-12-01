# 1247. 没有一段比它的长度加 N 更重

[Timus 1247](https://acm.timus.ru/problem.aspx?space=1&num=1247) · 难度 240 · bitmask, dp, prefix_sums

原题作者 Alexander Mironenko，出自 2003 年 3 月 1 日乌拉尔国立大学个人赛。

[English](README.md) · [Русский](README.ru.md) · **中文** · [Español](README.es.md)

## 任务

给定正整数 `S, N ≤ 30000` 及 `S` 个整数 `0 ≤ A_i ≤ 100`，并保证 `sum(A_i) = S + N`。判断是否每个非空连续区间均满足 `A_i + … + A_j ≤ (j − i + 1) + N`。时间限制：0.5 秒；内存限制：64 MB。

## 输入

先给出 `S N`，随后 `S` 行，每行一个序列元素。

## 输出

所有区间均满足时输出大写 `YES`，否则输出 `NO`。

## 评测方式

精确比较答案词元。每个新源码有完整目标环境检查、独立数学比较及哈希绑定的自身Accepted；保留简单版本的各自测量。

## 样例

### 样例 1

输入：

```
5 3
2
0
2
1
3
```

输出：

```
YES
```

### 样例 2

输入：

```
4 2
0
3
1
2
```

输出：

```
NO
```

## 解法

每项减一，定义 `p_0 = 0`、`p_i = sum(A_1 − 1, …, A_i − 1)`。
总和保证给出 `p_S = N`，区间条件为 `p_j − p_(i−1) ≤ N`。

必要性：前缀也是区间，故 `p_i ≤ N`；其后的后缀同样是区间，
故 `N − p_i ≤ N`，得到 `p_i ≥ 0`。充分性：全部前缀均在 `[0, N]` 时，
任何区间之差至多 `N − 0 = N`。因此流式检查 `0 ≤ p_i ≤ N` 即可。
超过 `N` 的前缀本身违规，负前缀使剩余后缀过重，均可立即输出 `NO`。
该等价关系依赖题目的总和保证，不能推广到没有此保证的任意输入。

五份 `prefix_sums` 是首选简单版本：时间 `O(S)`，仅保存当前前缀，算法状态 `O(1)`。
Rust 另保留输入文本缓冲。所有旧 Accepted 源码逐字节保留：通用 Kadane
维护当前位置结尾的最大和 `ending = max(0, ending) + A_i − 1`，
将全局最大值与 `N` 比较；时间也为 `O(S)`，且不需要总和保证。

旧Kadane版本的总空间不同：C++/Go/Java流式读取有界token，仅两个DP标量及I/O缓冲；Python保留全部输入、整数列表及切片O(I+S)，Rust保留字符串和整数向量O(I+S)，I为输入字节。首选前缀版为标量状态，但Rust仍存O(I)输入、Python保留当前行H。迭代器Python为O(H+B)，B为标准缓冲，不保存序列。两个快速本地解析器各固定4096字节输入。

## 优化解法

在sum(A_i)=S+N保证下，所有区间满足界限当且仅当每个调整前缀p_i=sum(A_1..A_i)-i位于[0,N]；总和本身不保证此前缀条件。例如S=4,N=2,A=[0,3,1,2]满足总和却有p_1=-1且后缀违规。保留旧DP及五个前缀基础版。快速C++用相同判断、4096字节缓冲及固定文本输出。快速Python组合accumulate、减位置、向下除N+1；p//(N+1)==0恰好对应0<=p<=N，也会拒绝负数。any遇首个非零商即停。O(S)时间，标量迭代器加行及I/O缓冲。与0.109 s/328 KB当前基础版比较，不与旧1312 KB DP混淆。

- `1247_prefix_sums_optimized.cpp`: 0.015 s / 64 KB; 基础 `1247_prefix_sums.cpp`: 0.031 s / 104 KB; 相对变化: 时间 -51.6%, 内存 -38.5%.
- `1247_prefix_sums_optimized.py`: 0.078 s / 416 KB; 基础 `1247_prefix_sums.py`: 0.109 s / 328 KB; 相对变化: 时间 -28.4%, 内存 +26.8%.

### 新的已通过版本

以下版本使用统一的[排名标准](../../RATING_CRITERIA.md)，并具有精确源码的 Accepted 证据。此前的性能讨论记录历史提交及快照，不构成另一套现行准入规则。有意义的简单版本及此前不同的实现均保留。

`1247_parsing_optimized.rs`保留前缀判定和4096字节原生输入缓冲。只经native_write_all输出固定b"YES\n"或b"NO\n"，无有符号/无符号数字输出函数。数值函数仅解析输入：在检查块内转换数字串，词元/块边界提交游标，负向累积支持最小有符号值，保留EOF及可选符号。基础源码保留。

Accepted #11329217 (Rust 1.75 x64): **0.015 s / 52 KB**. 历史对照: `1247_prefix_sums.rs` (Rust 1.75 x64) — 0.031 s / 468 KB (#11308248).

## 各语言说明

精确源码缓存及统一[标准](../../RATING_CRITERIA.md)：C++由0.015 s优化版覆盖，0.031 s教学版未过时间。两份Go需两项，对唯一精确编译器对手达标；两份Java仅看时间达标。Python前缀0.109 s超过0.093 s容差，DP 0.093 s/1312 KB通过两项，迭代器0.078 s/416 KB仅看时间达标。Rust前缀0.031 s和解析器0.015 s仅看时间达标，旧DP 0.062 s超过0.031 s。保留不标星教学版，无非C++必须第一、ID门槛或改进30%例外。空对手集合只意味着未知。下列五项保留2026年11月2/4日历史筛选快照，不是当前准入或覆盖依据：

- C++: 首选教学基础 `1247_prefix_sums.cpp`; 覆盖源码 `1247_prefix_sums_optimized.cpp`; 时间/内存名次 1/1, 其他作者记录 75/75.

- Go: 首选教学基础 `1247_prefix_sums.go`; 覆盖源码 `1247_prefix_sums.go`; 时间/内存名次 1/1, 其他作者记录 0/0.

- Java: 首选教学基础 `1247_prefix_sums.java`; 覆盖源码 `1247_prefix_sums.java`; 时间/内存名次 1/1, 其他作者记录 3/3.

- Python/PyPy: 首选教学基础 `1247_prefix_sums.py`; 覆盖源码 `1247_prefix_sums_optimized.py`; 时间/内存名次 1/1, 其他作者记录 17/17.

- Rust: 首选教学基础 `1247_prefix_sums.rs`; 覆盖源码 `1247_prefix_sums.rs`; 时间/内存名次 1/1, 其他作者记录 0/0.

## 解答

### 简单版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交 |
|---|---|---|---|---|---|---|---|
| [1247_prefix_sums.cpp](1247_prefix_sums.cpp) | G++ 13.2 x64 | prefix_sums | O(S) | AC | 0.031 s | 104 KB | 11308243 |
| [1247_prefix_sums.go](1247_prefix_sums.go) | Go 1.14 x64 | prefix_sums | O(S) | AC | 0.046 s | 1316 KB | 11308245 |
| [1247_prefix_sums.java](1247_prefix_sums.java) | Java 1.8 | prefix_sums | O(S) | AC | 0.109 s | 444 KB | 11308247 |
| [1247_prefix_sums.py](1247_prefix_sums.py) | Python 3.12 x64 | prefix_sums | O(S) | AC | 0.109 s | 328 KB | 11308241 |
| [1247_prefix_sums.rs](1247_prefix_sums.rs) | Rust 1.75 x64 | prefix_sums | O(S) | AC | 0.031 s | 468 KB | 11308248 |

### 其他 Accepted 实现

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交 |
|---|---|---|---|---|---|---|---|
| [1247_dp.cpp](1247_dp.cpp) | G++ 13.2 x64 | dp | O(S) | AC | 0.031 s | 124 KB | 11283945 |
| [1247_dp.go](1247_dp.go) | Go 1.14 x64 | dp | O(S) | AC | 0.031 s | 1348 KB | 11283948 |
| [1247_dp.java](1247_dp.java) | Java 1.8 | dp | O(S) | AC | 0.109 s | 528 KB | 11283951 |
| [1247_dp.py](1247_dp.py) | Python 3.12 x64 | dp | O(S) | AC | 0.093 s | 1312 KB | 11283950 |
| [1247_dp.rs](1247_dp.rs) | Rust 1.75 x64 | dp | O(S) | AC | 0.062 s | 840 KB | 11283953 |

### 优化版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交 |
|---|---|---|---|---|---|---|---|
| [1247_prefix_sums_optimized.cpp](1247_prefix_sums_optimized.cpp) | G++ 13.2 x64 | prefix_sums | O(S) time; O(1) working storage | AC | 0.015 s | 64 KB | 11309382 |
| [1247_prefix_sums_optimized.py](1247_prefix_sums_optimized.py) | Python 3.12 x64 | prefix_sums | O(S) time; O(1) working storage | AC | 0.078 s | 416 KB | 11309921 |
| [1247_parsing_optimized.rs](1247_parsing_optimized.rs) | Rust 1.75 x64 | parsing | O(S) | AC | 0.015 s | 52 KB | 11329217 |
