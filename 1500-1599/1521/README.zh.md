# 1521. 军事演习 2

[Timus 1521](https://acm.timus.ru/problem.aspx?space=1&num=1521) · 难度 121 · fenwick

原题作者 Ilya Grebnov、Nikita Rybak 与 Dmitry Kovalioff，出自 Timus Top Coders: Third Challenge。

[English](README.md) · [Русский](README.ru.md) · **中文** · [Español](README.es.md)

## 任务

编号 1 到 N 的 N 名士兵（1 ≤ N ≤ 100000）围成一圈行进。每一轮有一名士兵离开：先是第
K 名（1 ≤ K ≤ N），之后每次是上一个离开者前方第 K 位的士兵，只数仍在行进的人。按离
开的顺序输出士兵编号。

时间限制：1 秒。内存限制：64 MB。

## 输入

N 和 K。

## 输出

按离开顺序排列的士兵编号。

## 评测方式

仓库测试仅去除末尾空白后比较完整输出。将全部 N 个编号按唯一删除顺序输出一行，用一个空格分隔。前导空格、内部空白变化与额外词元有意义。

## 样例

### 样例 1

输入:

```
8 5
```

输出:

```
5 2 8 7 1 4 6 3
```

## 解法

把仍在行进的士兵沿圈依次编为 0, 1, …。若上一个离开者在其中排第 r，那么下一个排第
(r + K − 1) mod（剩余人数），因为离开者的位置由紧跟其后的士兵补上。树状数组中每个仍在行
进的士兵记 1；按 2 的幂下降可在 `O(log N)` 内找到给定排名的士兵，删除则是单点修改。
总计 `O(N log N)`。

注意事项：

- 从普通列表中删除每轮要 `O(N)`，总计 `O(N²)`，对 100000 名士兵太慢（gen1）；
- K = 1 时士兵按顺序离开（测试 03、gen5）；
- K = N 时最后一名士兵先离开（测试 04、gen4）。

各版保留 O(N) 个树状数组计数，不使用平方复杂度的列表删除。设 L 为全部十进制输出长度，即 O(N log N) 字符，I 为输入长度。简单 C++、Java、Rust 保存 L 字符输出构造器；简单 Python 保存 N 个删除编号并创建 L 字符最终输出。额外空间 O(N + L)，另加实际保留的 O(I) 输入。简单 Go 已通过有界 bufio.Writer 输出，不保存整个顺序。原生优化版使用固定输出缓冲（C++ 另预留最大尺寸树）；优化 Python 最多保存 B = 1024 个字符串，即 O(B log N) 字符，加 O(N) 树。Rust、Python 保留 O(I) 输入，其他输入缓冲有界。Python 表格中未定义 S 改为明确批量大小 B。

## 优化解法

`1521_fenwick_optimized.py` 与当前教学 Python 一样使用列表。实际区别是直接以 i & -i 初始化计数，在一次二进制提升中同时选择和删除，以及每 B = 1024 个结果批量输出，不保存全部顺序。当前教学版也使用列表，不是被替换的紧凑数组。时间 O(N log N)，树 O(N) 项，输出 O(B log N) 字符。保留分两次遍历的简单版本。

精确源码 PyPy 3.10 Accepted #11326706 为 0.218 s / 6620 KB。保存的当前语言族比较为时间 9/54、内存 5/54，两项满足统一前十标准，现有行无星号是正确的。没有另设 Python 第一名要求。下列解释器历史测量仍与各自运行成对。

此前记录的优化提交 #11304372（Python 3.12 x64）为 0.609 s / 1344 KB。当前 PyPy 3.10 记录时间更低、内存更高。这是不同评测运行的成对测量，比较包含解释器选择及运行波动。

- `1521_fenwick_optimized.py`: 0.218 s / 6620 KB; 保留教学基础版 `1521_fenwick.py` (Python 3.12 x64): 0.64 s / 12028 KB.

优化的 C++ 解法直接填好树，每个节点写入其区间的长度，因为一开始每个士兵都在行
进；并且在查找过程中顺便删除士兵：下降时没有向前跨步的那些节点，恰好就是区间包含
所找士兵的节点，所以沿途把它们减一，不需要第二遍。树放在静态数组中，每个数用
`printf` 立即输出，而不是把输出收集到字符串里：{1521_fenwick_optimized.cpp}。

优化的 Go 解法直接填好树，每个节点写入其区间的长度，因为一开始每个士兵都在行进；
并且在查找过程中顺便删除士兵：下降时没有向前跨步的那些节点，恰好就是区间包含所找
士兵的节点，所以沿途把它们减一，不需要第二遍。计数用 `int32` 存储（它们不超过
N ≤ 100000，放得下）；N 和 K 逐字节读取，而不是用 `fmt.Scan`；数字用
`strconv.AppendInt` 格式化到一个重复使用的缓冲区中：
{1521_fenwick_optimized.go}。

优化的 Java 解法直接填好树，每个节点写入其区间的长度，因为一开始每个士兵都在行
进；并且在查找过程中顺便删除士兵：下降时没有向前跨步的那些节点，恰好就是区间包含
所找士兵的节点，所以沿途把它们减一，不需要第二遍。N 和 K 从 `System.in` 逐位读
取，而不是用 `BufferedReader` 和 `StringTokenizer`；数字通过 4 KB 的
`BufferedOutputStream` 写出，而不是把输出收集到 `StringBuilder` 中：
{1521_fenwick_optimized.java}。

优化的 Rust 解法直接填好树，每个节点写入其区间的长度，因为一开始每个士兵都在行
进；并且在查找过程中顺便删除士兵：下降时没有向前跨步的那些节点，恰好就是区间包含
所找士兵的节点，所以沿途把它们减一，不需要第二遍。计数用 `u32` 而不是 `usize` 存
储（它们不超过 N ≤ 100000，放得下）；数字通过 `BufWriter` 输出，而不是收集到
`String` 中：{1521_fenwick_optimized.rs}。

### 实测改进

以下是各次运行成对指标的历史比较，不是另一项准入规则。保留基础源码。负的降幅表示开销增加，单个计时刻度不足以证明计算加速。现行准入采用下述统一排名标准。

- `1521_fenwick_optimized.cpp`: 时间降低 -48.39%; 内存降低 +75.84%; 基础版本: `1521_fenwick.cpp`.

- `1521_fenwick_optimized.go`: 时间降低 +25.81%; 内存降低 +46.34%; 基础版本: `1521_fenwick.go`.

- `1521_fenwick_optimized.java`: 时间降低 +26.90%; 内存降低 +82.85%; 基础版本: `1521_fenwick.java`.

- `1521_fenwick_optimized.rs`: 时间降低 +0.00%; 内存降低 +74.68%; 基础版本: `1521_fenwick.rs`.

## 各语言说明

各语言采用同一排名递推，优化版都把删除融合进选择。Go 以 int32 替代原生 int，Rust 以 u32 替代 usize；Java 两版均用 int，优化版使用 4 KB BufferedOutputStream。两份 Python 都用列表，现优化版的区别是批量输出和融合下降，不是更换教学树的数据类型。

采用统一[排名标准](../../RATING_CRITERIA.md)：五个语言族均为前十或前 15%，内存低于 1024 KB 时仅比较时间。同一编译器有 1–10 个合格对手时，以第一/第二/第三参考及 15% 容差替代排名，时间至少允许一个显示刻度。对手低于 0.015 s 的运行在选择样本前排除；候选本身低于 0.015 s 则按 0.015 s 比较。并列共享名次。30% 改善或单独的语言第一名目标已不是准入路径。

## 解答

### 简单版本

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1521_fenwick.cpp](1521_fenwick.cpp) | G++ 13.2 x64 | fenwick | O(N log N) | AC | 0.031 s | 2136 KB | 11287371 |
| [1521_fenwick.go](1521_fenwick.go) | Go 1.14 x64 | fenwick | O(N log N) | AC | 0.062 s | 2460 KB | 11287372 |
| [1521_fenwick.java](1521_fenwick.java) | Java 1.8 | fenwick | O(N log N) | AC | 0.171 s | 5016 KB | 11287374 |
| [1521_fenwick.py](1521_fenwick.py) | Python 3.12 x64 | fenwick | O(N log N) | AC | 0.640 s | 12028 KB | 11287373 |
| [1521_fenwick.rs](1521_fenwick.rs) | Rust 1.75 x64 | fenwick | O(N log N) | AC | 0.031 s | 2512 KB | 11287375 |

### 优化版本

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1521_fenwick_optimized.cpp](1521_fenwick_optimized.cpp) | G++ 13.2 x64 | fenwick | O(N log N) | AC | 0.046 s | 516 KB | 11304369 |
| [1521_fenwick_optimized.go](1521_fenwick_optimized.go) | Go 1.14 x64 | fenwick | O(N log N) | AC | 0.046 s | 1320 KB | 11304370 |
| [1521_fenwick_optimized.java](1521_fenwick_optimized.java) | Java 1.8 | fenwick | O(N log N) | AC | 0.125 s | 860 KB | 11304371 |
| [1521_fenwick_optimized.py](1521_fenwick_optimized.py) | PyPy 3.10 x64 | fenwick | O(N log N) time; O(N) counts + O(B log N) output; B=1024 | AC | 0.218 s | 6620 KB | 11326706 |
| [1521_fenwick_optimized.rs](1521_fenwick_optimized.rs) | Rust 1.75 x64 | fenwick | O(N log N) | AC | 0.031 s | 636 KB | 11304373 |
