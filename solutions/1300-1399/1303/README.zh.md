# 1303. 用最少的区间覆盖线段

[Timus 1303](https://acm.timus.ru/problem.aspx?space=1&num=1303) · 难度 174 · greedy

原题出自 1998 年 4 月 3–4 日在叶卡捷琳堡举行的第二届乌拉尔大学生团体程序设计锦标赛。

[English](README.md) · [Русский](README.ru.md) · **中文** · [Español](README.es.md)

## 任务

给定 1 到 99 999 条端点为整数的线段 [Li, Ri]（−50 000 ≤ Li < Ri ≤ 50 000），从中选出尽可能少的
线段，使它们一起覆盖 [0, M]，1 ≤ M ≤ 5000。输出数量以及按左端点递增排列的所选线段，或
`No solution`。

时间限制：1 秒。内存限制：64 MB。

## 输入

首行为整数 M。之后每行用一个空格分隔 L 和 R。N 条线段之后用 0 0 结束。

## 输出

首行输出最少条数，再按左端点递增顺序每行输出一对原始端点，用一个空格分隔，不输出结束标记。无解时仅输出 No solution。

## 评测方式

任何最小覆盖都会被接受。检查程序确认数量是最小值，每条输出的线段都在输入中出现（次数不超过输入中的
次数），左端点不递减，并且这些线段没有在 [0, M] 中留下未覆盖的点。不存在覆盖时，输出必须是
`No solution`。

## 样例

### 样例 1

输入：

```
6
-3 0
0 2
3 8
0 0
```

输出：

```
No solution
```

### 样例 2

输入：

```
9
-2 0
-1 4
0 3
3 9
4 7
0 0
```

输出：

```
2
-1 4
3 9
```

## 解法

经典的贪心。维护已覆盖部分 [0, c] 的右端 c，初始 c = 0。在 L ≤ c 的线段中取 R 最大的一条。如果
这个 R 都不超过 c，那么 c 右边紧挨着的点永远无法覆盖：`No solution`。否则选它，并令 c = R。
当 c ≥ M 时停止。

用能到达最远处的可用线段换掉最优链的下一条，覆盖前缀不会变短。可以跳过变得多余的线段。已经扫描的线段无法继续推进新边界。排序方案用时 O(N log N)，包括已选线段在内占 O(N) 空间。

## 优化解法

端点为整数，丢弃 R ≤ 0 或 L ≥ M 的线段，其余按 max(0,L) 分桶。同一桶内的线段同时可用，只需保留最大的 R 和对应的原始 L。每个新桶到达当前覆盖边界时只扫描一次。每次至少推进一个单位，故最多选择 min(N,M) 条。时间 O(N + M)，含结果的空间 O(M)。C++、Go、Java 缓冲读取字节，Python 和另一种 Rust 实现逐行读取。四个优化版本的两项实测指标均有改善。

## 各语言说明

排序版本保存 N 条线段。Python 和 Rust 还保存全部输入，Python 和 Java 在内存中构造输出。Rust 分桶方案节省内存，实测比排序慢一个计时单位。两种实现均列入基础表，以展示时间与空间的取舍。

## 解答

### 简单版本

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1303_greedy.cpp](1303_greedy.cpp) | G++ 13.2 x64 | greedy | O(N log N) | AC | 0.125 s | 1336 KB | 11341331 |
| [1303_greedy.go](1303_greedy.go) | Go 1.14 x64 | greedy | O(N log N) | AC | 0.062 s | 8836 KB | 11341333 |
| [1303_greedy.java](1303_greedy.java) | Java 1.8 | greedy | O(N log N) | AC | 0.171 s | 8264 KB | 11341337 |
| [1303_greedy.py](1303_greedy.py) | Python 3.12 x64 | greedy | O(N log N) | AC | 0.265 s | 24904 KB | 11341338 |
| [1303_greedy.rs](1303_greedy.rs) | Rust 1.75 x64 | greedy | O(N log N) | AC | 0.031 s | 3692 KB | 11341341 |
| [1303_greedy_implementation.rs](1303_greedy_implementation.rs) | Rust 1.75 x64 | greedy, implementation | O(N + M) | AC | 0.046 s | 248 KB | 11341346 |

### 优化版本

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1303_greedy_optimized.cpp](1303_greedy_optimized.cpp) | G++ 13.2 x64 | greedy | O(N + M) | AC | 0.015 s | 176 KB | 11341350 |
| [1303_greedy_optimized.go](1303_greedy_optimized.go) | Go 1.14 x64 | greedy | O(N + M) | AC | 0.015 s | 1332 KB | 11341352 |
| [1303_greedy_optimized.java](1303_greedy_optimized.java) | Java 1.8 | greedy | O(N + M) | AC | 0.125 s | 904 KB | 11341355 |
| [1303_greedy_optimized.py](1303_greedy_optimized.py) | Python 3.12 x64 | greedy | O(N + M) | AC | 0.171 s | 1364 KB | 11341356 |
