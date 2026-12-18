# 1126. 每个由 M 个连续读数组成的窗口的最大值

[Timus 1126](https://acm.timus.ru/problem.aspx?space=1&num=1126) · 难度 92 · two_pointers

原题作者 Alexander Mironenko，出自 2001 年 10 月 21 日第六届乌拉尔国立大学大学生程序设计竞赛。

[English](README.md) · [Русский](README.ru.md) · **中文** · [Español](README.es.md)

## 任务

给定窗口宽度 `M`（`2 ≤ M ≤ 14000`）和以 `-1` 结尾的 `N` 个读数（`M ≤ N ≤ 25000`，每个在 0 到 100000 之间），依次输出读数
`1..M`、`2..M+1`……直到最后一个完整窗口的最大值。

时间限制：0.5 秒。内存限制：64 MB。

## 输入

第一行给出整数 M。后续行每行一个 0..100000 范围的整数读数。
最后的 -1 表示输入结束，不计入 N 个读数。

## 输出

`N − M + 1` 个窗口最大值，每行一个。

## 评测方式

输出按记号逐个比较；多余的空白字符无关紧要。

## 样例

### 样例 1

输入：

```
4
3
9
1
7
5
5
2
8
0
-1
```

输出：

```
9
9
7
7
8
8
```

## 解法

维护一个双端队列，存放下标，其对应的值从队头到队尾递减。新读数先从队尾移除所有值不大于它的下标——只要新读数还在窗口中，它们就不可能增大最大值；然后把它加到队尾。队头在离开窗口时出队。队头始终是当前窗口的最大值。每个下标最多进出各一次，所以整个扫描是
`O(N)`；对每个窗口重新计算则要 `O(N·M)`，最多约 1.56 亿步。

所有简单版都保留 N 个读数。活跃双端队列占 O(M)，但 Go/Java
用移动头的 O(N) 后备数组，过期前缀不会使容量降为 O(M)。
C++/Java/Python/Rust 累计 P 字节输出或答案及格式化结果，Go
流式写出。Python 先用临时输入记号构造整数列表，释放这些记号后才分配 values 切片；两者是独立的线性空间阶段；Rust 保留 I 字节输入 String。相应总量为 O(N+I+P)。
流式优化 C++/Java/Rust 和紧凑 Python 使用 O(M) 队列及有界
输入输出缓冲。优化 Go 仍存所有读数及 N 容量队列，占 O(N)。

注意事项：

- 读数以 `-1` 结束，而不是给出个数；
- 相等的读数可以从队尾全部移除，只留最新的那个，它最后离开窗口；
- `M = N` 时只有一个窗口。

本地测试比较输出记号，生成案例使用 C++ 单调队列参考程序。直接求各窗口切片
最大值可作为小型样例的独立简单校验；当前样例已按此方法核对。

## 优化解法

Python 优化版. 保留单调双端队列，每项改为单个整数 (value<<15)|index；N<=25000，15 位足够存下标。整数顺序先比较值再比较新旧，因此新出现的相等值替代旧值。移除过期队首和受支配队尾，用 >>15 取最大值。每项至多入队、出队一次，摊还 O(N) 时间、O(M) 项存储。4096 字节输入保留半截 token，512 个答案一批输出限制临时存储。main 内直接写出并 os._exit(0)，避免正常清理。保留易读的教学版：双端队列存下标，读数另存于列表。

优化 C++ 和 Java 立即处理每个读数，只保存 O(M) 个队列元素，不保存全部读数。C++ 用 getchar 读取；Java 解析字节缓冲区，用 M 单元环形数组保存队列，并通过有界字节缓冲区输出。

Rust 使用 4 KB 解析缓冲区和有界输出缓冲区，不保存整个输入输出文本。双端队列保留 O(M) 个元素，而基础版本保存全部读数和格式化输出。

以下版本使用统一的[排名标准](../../RATING_CRITERIA.md)，并具有精确源码的 Accepted 证据。此前的性能讨论记录历史提交及快照，不构成另一套现行准入规则。有意义的简单版本及此前不同的实现均保留。

Go 优化版 用自定义字节补充与
十进制转换替代 fmt.Fscan。两份 Go 程序原本都通过缓冲读取器增量读取原始输入，
也都把全部解析读数保存于 values，并预留至多 N 个队列下标。优化扫描器增加
自己的 8192 字节补充数组及具名的 128 字节内联记号容量，保持部分读取和 EOF 处理。

两份程序的缓冲输出及 strconv.Itoa 转换相同。单调队列算法和 O(N) 读数、队列存储
不变；替换扫描器并未把窗口算法改为流式处理。

当前优化 Go 修订仅命名原有 128 字节内联记号容量。窗口存储、解析数值、
简单版和实质注释均不变。

## 各语言说明

- 在简单解法中，Go 和 Java 用带移动队头的数组实现队列；C++、Rust 和 Python 使用
  库中的双端队列。

上述源码修订均已取得各自的 Accepted。解答表列出与最终源码对应的提交编号及同次运行的时间和内存；较早的观察对应此前的修订。所有有教学价值的简单实现均保留。

## 解答

### 简单版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交编号 |
|----|----|----|-----|------|----|----|------|
| [1126_two_pointers.cpp](1126_two_pointers.cpp) | G++ 13.2 x64 | two_pointers | O(N) | AC | 0.015 s | 776 KB | 11279323 |
| [1126_two_pointers.go](1126_two_pointers.go) | Go 1.14 x64 | two_pointers | O(N) | AC | 0.062 s | 2896 KB | 11279328 |
| [1126_two_pointers.java](1126_two_pointers.java) | Java 1.8 | two_pointers | O(N) | AC | 0.156 s | 2332 KB | 11279331 |
| [1126_two_pointers.py](1126_two_pointers.py) | Python 3.12 x64 | two_pointers | O(N) | AC | 0.14 s | 3448 KB | 11279329 |
| [1126_two_pointers.rs](1126_two_pointers.rs) | Rust 1.75 x64 | two_pointers | O(N) | AC | 0.046 s | 1192 KB | 11279332 |

### 优化版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交编号 |
|----|----|----|-----|------|----|----|------|
| [1126_two_pointers_optimized.cpp](1126_two_pointers_optimized.cpp) | G++ 13.2 x64 | two_pointers | O(N) | AC | 0.015 s | 224 KB | 11303561 |
| [1126_two_pointers_optimized.java](1126_two_pointers_optimized.java) | Java 1.8 | two_pointers | O(N) | AC | 0.125 s | 588 KB | 11336063 |
| [1126_two_pointers_optimized.py](1126_two_pointers_optimized.py) | Python 3.12 x64 | two_pointers | O(N) amortized; O(M) deque + bounded buffers | AC | 0.093 s | 1380 KB | 11335948 |
| [1126_two_pointers_optimized.rs](1126_two_pointers_optimized.rs) | Rust 1.75 x64 | two_pointers | O(N) | AC | 0.031 s | 332 KB | 11303711 |
| [1126_two_pointers_parsing_implementation_optimized.go](1126_two_pointers_parsing_implementation_optimized.go) | Go 1.14 x64 | two_pointers, parsing, implementation | O(N) | AC | 0.031 s | 2356 KB | 11330993 |
