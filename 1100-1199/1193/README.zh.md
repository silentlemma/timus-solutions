# 1193. 提前启动队列

[Timus 1193](https://acm.timus.ru/problem.aspx?space=1&num=1193) · 难度 181 · greedy

原题作者 Anatoly Uglov，出自 2002 年 3 月 2 日第五届中学生团体程序设计锦标赛。

[English](README.md) · [Русский](README.ru.md) · **中文** · [Español](README.es.md)

## 任务

所有任务同时开始准备。每项任务准备 T1 分钟后按就绪顺序排入同一队列，需要连续处理 T2 分钟。截止时刻为计划开始后 T3 分钟。求使全部任务按时完成所需的最小提前量。

时间限制：0.5 秒。内存限制：64 MB。

## 输入

第一行是整数 N（1 ≤ N ≤ 40）。接下来 N 行各含三个整数 T1 T2 T3，满足 0 ≤ T1 ≤ T3 ≤ 600，1 ≤ T2 ≤ 240。所有 T1 互异。

## 输出

分钟数；不需要提前时输出 0。

## 评测方式

仓库测试精确比较输出记号，记号之间的空白分隔不影响结果。

## 样例

### 样例 1

输入：

```
3
5 4 10
0 8 8
3 5 15
```

输出：

```
7
```

### 样例 2

输入：

```
2
4 3 7
1 2 4
```

输出：

```
0
```

## 解法

按 T1 排序，初始 finish = 0。每项任务在 max(finish,T1)+T2 完成，因为必须同时等到准备就绪和上一项结束。提前 s 分钟开始不会改变顺序和等待时间，所有完成时刻都提前 s。最小提前量是零与所有 finish−T3 的最大值。首例完成时刻为 8、13、17，最后一项需提前七分钟。排序耗时 O(N log(N+1))，记录占 O(N) 空间。

## 优化解法

C++ 使用容量为 40 的固定数组及 O(log(N+1)) 排序栈，时间相同时节省内存。Java 用不同的就绪时刻索引 601 个槽。低十位存截止时刻，高位为正的处理时长，故零表示空槽。按下标扫描得到队列顺序，时间 O(N+601)，空间 O(601)。

## 各语言说明

完成时刻不超过 600 + 40·240 = 10200。Python 和 Rust 还保留 O(I) 字节的输入。快速 Java 按字节读取并使用固定输出缓冲区。

Java 的实测耗时和内存均有改善。

## 解答

### 简单版本

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1193_greedy.cpp](1193_greedy.cpp) | G++ 13.2 x64 | greedy | O(N log N) | AC | 0.015 s | 192 KB | 11283459 |
| [1193_greedy.go](1193_greedy.go) | Go 1.14 x64 | greedy | O(N log N) | AC | 0.031 s | 1116 KB | 11283460 |
| [1193_greedy.java](1193_greedy.java) | Java 1.8 | greedy | O(N log N) | AC | 0.140 s | 3776 KB | 11283464 |
| [1193_greedy.py](1193_greedy.py) | Python 3.12 x64 | greedy | O(N log N) | AC | 0.078 s | 380 KB | 11283463 |
| [1193_greedy.rs](1193_greedy.rs) | Rust 1.75 x64 | greedy | O(N log N) | AC | 0.015 s | 236 KB | 11283465 |

### 优化版本

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1193_greedy_optimized.cpp](1193_greedy_optimized.cpp) | G++ 13.2 x64 | greedy | O(N log N) | AC | 0.015 s | 116 KB | 11307306 |
| [1193_greedy_sorting_optimized.java](1193_greedy_sorting_optimized.java) | Java 1.8 | greedy, sorting | O(N+601) time; 601 integer slots | AC | 0.078 s | 356 KB | 11341435 |
