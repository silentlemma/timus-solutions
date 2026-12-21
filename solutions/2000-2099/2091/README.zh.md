# 2091. 把培养方案分得最均匀的两门课

[Timus 2091](https://acm.timus.ru/problem.aspx?space=1&num=2091) · 难度 271 · bitmask, bruteforce

原题作者 Dmitry Ivankov，出自 2014 年乌拉尔联邦大学公开个人赛。

[English](README.md) · [Русский](README.ru.md) · **中文** · [Español](README.es.md)

## 任务

一个 n × m 的表说明 n 个培养方案各包含 m 门课中的哪些。选两门不同的课 A 和 B；它们把方案分成四组：两门都有、只有 A、只有 B、都没有。使最大的一组尽量小，输出其大小和两门课。任何最优的一对都可接受。时间限制 1 秒，内存限制 64 MB。

## 输入

n 和 m（4 ≤ n, m ≤ 100），然后是 n 行，每行 m 个 0 或 1。

## 输出

第一行输出最大组大小的最小可能值。第二行输出两个不同课程编号 A、B，均在 1..m，使用原始列从 1 开始的编号。任意最优对及任意顺序均可。

## 评测方式

检查器读取三个无符号十进制整数，将第一个与已知最优值比较。两个课程编号必须合法且不同，顺序不限。检查器重新计算这两门课形成的各组大小。

## 样例

### 样例 1

输入：

```
9 5
0 0 0 0 0
0 0 0 0 0
0 0 0 0 0
0 0 0 0 1
0 0 0 0 1
0 1 0 0 0
0 1 0 0 0
0 1 0 0 1
0 1 0 0 1
```

输出：

```
3
2 5
```

## 解法

课程对少于 5000 个，一对课程的分组只需扫一遍方案，组号为 2·[A] + [B]。枚举所有对的代价是 O(m² n)，五十万步。

自编例中课程2、5分组为两门都有={8,9}、仅2={6,7}、仅5={4,5}、都没有={1,2,3}。最大3等于ceil(9/4)，故最优。其他列均为常量；重复行仍算不同培养方案。

I为输入字节，n,m≤100。所有简单文件存nm个值：时间O(I+nm²)，空间O(nm)，Python/Rust另保留O(I)完整输入。快速原生版读入后至多检查4950对，每对两次64位交集/popcount：时间O(I+nm+m²)。Python掩码至多100位，在实际界内时间相同。快速C++/Go数值状态O(m)，另有固定I/O缓冲；Python/Rust另保留O(I)输入。Java额外分配O(n)桶头，所以工作空间O(m+n)，并非只有O(m)。每列下界ceil(max(c,n−c)/2)正确，因为列的每一侧最多再分成两组；下界升序使剪枝只排除不能改善当前最优的对。

## 优化解法

每门课保存一个培养方案集合的位掩码。两个集合的大小为 a、b，交集大小为 t，则四组的培养方案数为 t、a−t、b−t 和 n−a−b+t。每对课程只需统计按位与结果中的置位数，无需遍历所有培养方案。

与表中的基础版本相比，本次记录有以下差异。相差一个计时刻度不能证明稳定加速。

- **C++** — 时间相同，内存更少。
- **Go** — 耗时更短，内存更少。
- **Java** — 耗时更短，内存更少。
- **Python** — 耗时更短，内存更少。
- **Rust** — 时间相同，内存更少。

## 各语言说明

每个位掩码最多需要两个 64 位字，Python 使用一个整数。Java 还按上述下界对课程排序，在剩余数对无法改善答案时停止。

## 解答

### 简单版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交 |
|---|---|---|---|---|---|---|---|
| [2091_bruteforce.cpp](2091_bruteforce.cpp) | G++ 13.2 x64 | bruteforce | O(I+nm²) time; O(nm) space | AC | 0.015 s | 228 KB | 11308118 |
| [2091_bruteforce.go](2091_bruteforce.go) | Go 1.14 x64 | bruteforce | O(I+nm²) time; O(nm) space | AC | 0.031 s | 1200 KB | 11294643 |
| [2091_bruteforce.java](2091_bruteforce.java) | Java 1.8 | bruteforce | O(I+nm²) time; O(nm) space | AC | 0.125 s | 5664 KB | 11308125 |
| [2091_bruteforce.py](2091_bruteforce.py) | Python 3.12 x64 | bruteforce | O(I+nm²) time; O(I+nm) space | AC | 0.125 s | 676 KB | 11308827 |
| [2091_bruteforce.rs](2091_bruteforce.rs) | Rust 1.75 x64 | bruteforce | O(I+nm²) time; O(I+nm) space | AC | 0.015 s | 464 KB | 11308829 |

### 优化版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交 |
|---|---|---|---|---|---|---|---|
| [2091_bitmask_optimized.cpp](2091_bitmask_optimized.cpp) | G++ 13.2 x64 | bitmask | O(I+nm+m²) time; O(m) words for n≤100 | AC | 0.015 s | 112 KB | 11308002 |
| [2091_bitmask_optimized.go](2091_bitmask_optimized.go) | Go 1.14 x64 | bitmask | O(I+nm+m²) time; O(m) words for n≤100 | AC | 0.015 s | 304 KB | 11309740 |
| [2091_bitmask_optimized.java](2091_bitmask_optimized.java) | Java 1.8 | bitmask | O(I+nm+m²) time; O(m+n) space | AC | 0.078 s | 468 KB | 11327755 |
| [2091_bitmask_optimized.py](2091_bitmask_optimized.py) | Python 3.12 x64 | bitmask | O(I+nm+m²) time; O(I+m) space for n≤100 | AC | 0.078 s | 592 KB | 11308000 |
| [2091_bitmask_optimized.rs](2091_bitmask_optimized.rs) | Rust 1.75 x64 | bitmask | O(I+nm+m²) time; O(I+m) space for n≤100 | AC | 0.015 s | 220 KB | 11308009 |
