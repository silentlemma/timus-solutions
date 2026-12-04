# 1787. 服务后的队列

[Timus 1787](https://acm.timus.ru/problem.aspx?space=1&num=1787) · 难度 25 · simulation

原题作者 Bulat Zaynullin，出自 2010 年乌拉尔地区团体程序设计竞赛。

[English](README.md) · [Русский](README.ru.md) · **中文** · [Español](README.es.md)

## 任务

一个红绿灯每分钟放行 k 辆车转弯。路口一开始是空的，第 i 分钟有 aᵢ 辆新车到达。n 分钟后有多少辆车在等待？

时间限制：1.0 秒。内存限制：64 MB。

## 输入

第一行给出 k 和 n（1 ≤ k, n ≤ 100）。第二行给出 n 个以空格分隔的
到达数量 a₁、…、aₙ（0 ≤ aᵢ ≤ 100）。

## 输出

等待的车辆数。

## 评测方式

恰好一个标准写法的非负整数词元，表示第 n 分钟后的队列长度。比较忽略空白，其他数值/写法、分数、多余或缺失词元均失败。答案唯一，无数值容差。

## 样例

### 样例 1

输入：

```
4 5
1 8 2 0 10
```

输出：

```
6
```

### 样例 2

输入：

```
3 4
9 0 0 5
```

输出：

```
2
```

## 解法

从 q₀=0 开始。第 i 分钟共有 qᵢ₋₁+aᵢ 辆可通行，离开 min(k,qᵢ₋₁+aᵢ)，故 qᵢ=max(0,qᵢ₋₁+aᵢ−k)。这是精确的车辆守恒，归纳可证最终计数就是队列。未用容量消失，不能留到以后。必须读取每个 aᵢ，因此时间 O(n)，队列状态 O(1)。

输入存储不同：C++/Go/Java 基础版逐个读取，库状态有界。Python 基础版 read().split() 和星号解包保留全部词元及整数，cars[:n] 另有切片，占 O(n) 数据及 O(I) 物理输入；Rust 基础版保留完整 String，占 O(I)。优化 Python 虽以 map 替代整数列表，但 read().split() 仍立即生成全部字节词元，迭代器保留它们。整数转换惰性，词元存储却不是，仍需 O(n) 词元加 O(I)，并非总空间 O(1)。

aᵢ≤100、k≥1，故 0≤qᵢ≤99i≤9900，服务前 qᵢ₋₁+aᵢ≤9901。普通有符号 int 足够，输出最多四位数字及换行。自编样例队列为 0,4,2,0,6 和 6,3,0,2。首例总和减 nk 为1而非6；逆序来车剩1而非6。公开运行器对生成用例使用清单中的 C++ 参考程序，对固定用例比较保存的答案。显式 FIFO 队列和最大后缀和只是其他数学核对方法，不是已发布测试集中的额外判定程序。

## 优化解法

全部优化源码保持相同递推，五份基础源码保留。C++ 将 iostream 换成 scanf/printf。Java 用缓冲数字解析替代 Scanner，使用 256 字节输入缓冲、128 字节输出缓冲和 20 字节数位临时区。

Go 在256字节补充缓冲中用局部位置解析，词元可跨补充边界。 负值累积、可选符号及 EOF 处理保留合法非负输入，无反射或完整输入保留。 数字输出用24字节临时区和存储并完整写出，本题最多需五输出字节。 Go/Java 额外空间 O(1)，数字处理 O(n)，含物理空白则 O(I)。

## 各语言说明

所有版本使用相同的队列递推。C++ 和 Java 使用格式化或缓冲数字输入，紧凑 Go 支持跨缓冲块的记号。两份 Python 实现都会建立完整 split 记号列表，即使数字转换是惰性的。Rust 的一份易读实现兼作基础和快速版本。

## 解答

### 简单版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交编号 |
|----|----|----|-----|------|----|----|------|
| [1787_simulation.cpp](1787_simulation.cpp) | G++ 13.2 x64 | simulation | O(n) | AC | 0.015 s | 392 KB | 11303509 |
| [1787_simulation.go](1787_simulation.go) | Go 1.14 x64 | simulation | O(n) | AC | 0.031 s | 1076 KB | 11289817 |
| [1787_simulation.java](1787_simulation.java) | Java 1.8 | simulation | O(n) | AC | 0.125 s | 1680 KB | 11289820 |
| [1787_simulation.py](1787_simulation.py) | Python 3.12 x64 | simulation | O(n) | AC | 0.078 s | 420 KB | 11289819 |
| [1787_simulation.rs](1787_simulation.rs) | Rust 1.75 x64 | simulation | O(n) | AC | 0.046 s | 248 KB | 11303511 |

### 优化版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交编号 |
|----|----|----|-----|------|----|----|------|
| [1787_simulation_optimized.cpp](1787_simulation_optimized.cpp) | G++ 13.2 x64 | simulation | O(n) | AC | 0.015 s | 124 KB | 11303637 |
| [1787_simulation_optimized.java](1787_simulation_optimized.java) | Java 1.8 | simulation | O(N) time; O(1) auxiliary space | AC | 0.093 s | 352 KB | 11334942 |
| [1787_simulation_optimized.py](1787_simulation_optimized.py) \* | PyPy 3.10 x64 | simulation | O(n) | AC | 0.14 s | 256 KB | 11334954 |
| [1787_parsing_optimized.go](1787_parsing_optimized.go) | Go 1.14 x64 | parsing | O(n) | AC | 0.031 s | 792 KB | 11334927 |

\* Accepted；尚未达到 [RATING_CRITERIA.md](../../RATING_CRITERIA.md) 中的排名目标，可继续优化。
