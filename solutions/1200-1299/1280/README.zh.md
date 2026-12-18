# 1280. 利用排列位置验证先后约束

[Timus 1280](https://acm.timus.ru/problem.aspx?space=1&num=1280) · 难度 140 · graphs

原题作者 Sergey Volchenkov、Vladimir Pinaev 和 Michael Kopachev，出自 2003 年 10 月 15–16 日在雷宾斯克举行的 ACM ICPC 2003–2004 俄罗斯中部赛区四分之一决赛。

[English](README.md) · [Русский](README.ru.md) · **中文** · [Español](README.es.md)

## 任务

有 1 ≤ N ≤ 1000 门课程和 0 ≤ M ≤ 100 000 条规则“s u”：课程 s 必须在课程 u 之
前学习。给定的全部 N 门课程的顺序是否与每条规则都一致？

时间限制：1 秒。内存限制：64 MB。

## 输入

N 和 M，M 条规则，然后是 N 门课程的顺序。课程编号为 1 到 N。每条规则的两端都在
`1..N` 内，给定顺序保证为这 `N` 个课程编号的排列。

## 输出

`YES` 或 `NO`。

## 检查

与 `tests.json` 一致，按空白分隔的记号比较：只允许一个区分大小写的 `YES` 或 `NO`，
表示是否满足所有先修规则。忽略周围空白，不接受额外记号。

## 样例

### 样例 1

输入：

```
4 4
1 3
2 3
3 4
1 4
2 1 3 4
```

输出：

```
YES
```

### 样例 2

输入：

```
4 4
1 3
2 3
3 4
1 4
4 2 3 1
```

输出：

```
NO
```

## 解法

保存 M 条先修规则，建立逆排列 `place[order[i]] = i`，记录每科在给定顺序的位置。规则 s→u 成立当且仅当 `place[s] < place[u]`；所有规则满足才输出 YES。条件充要，因为题目要求恰是这些先后关系。

设 I 为输入字节数、B 为有界缓冲容量。基础时间 O(I+N+M)。缓冲 C++、Go、Java 辅助空间 O(N+M+B)，全输入 Python、Rust 另保留 O(I) 文本、词元，合计 O(I+N+M)。有界词宽和普通格式下，时间 O(N+M)。

检查给定排列也能发现环：每个有向环都包含一条不严格向前的规则，否则沿环的严格位置不等式会相互矛盾。自环两个端点的位置相同，因此也会被拒绝，无需另做拓扑排序。

注意事项：

- 只要违反一条规则就应输出 `NO`；测试 02 的顺序违反了三条规则：1 → 3、3 → 4 和 1 → 4；
- 规则可能从一门课程指向它自己，没有任何顺序能满足（测试 04）；
- 规则可能重复（测试 07）；
- 没有规则时任何顺序都正确（测试 06）。

## 优化解法

优化的 C++ 解法从 4 KB 缓冲区中手工解析数字，而不是用 `scanf`，并把规则存成位矩
阵，每门课程一行 `std::bitset`，而不是两个可存 100 000 条规则的 `int` 数组。
`N ≤ 1000` 时矩阵约占 125 KB，重复的规则落在同一位上。随后检查所有 `N²` 对课程，
至多一百万个位：C++ 优化版。

优化的 Go 解法从 `bufio.Reader` 中逐字节解析数字，而不是用 `fmt.Fscan`，并把规则
的两端存放在两个 `uint16` 切片中，足以容纳不超过 1000 的课程编号，而不是大四倍的
`int` 切片：Go 优化版。

优化的 Java 解法从 4 KB 缓冲区中手工解析数字，而不是用 `StreamTokenizer`，并把规
则存成 `long` 数组中的位矩阵，共 `N` 行、每行 `⌈N / 64⌉` 个字，`N ≤ 1000` 时约
125 KB，而不是两个可存 100 000 条规则的 `int` 数组。随后检查所有 `N²` 对课程：
Java 优化版。

优化的 Python 解法按 8 KB 分块读入，逐块转换其中的词，而不是一次切分整个输入，并
把规则的两端存放在无符号 16 位数的 `array("H")` 中，足以容纳不超过 1000 的课程编
号，而不是元组列表：Python 优化版。

优化的 Rust 解法从 4 KB 缓冲区中手工解析数字，而不是把整个输入读进 `String`，并
把规则存成 `(u16, u16)` 对，足以容纳不超过 1000 的课程编号，而不是大四倍的
`(usize, usize)` 对：Rust 优化版。

优化 Go、Python 和 Rust 保留端点数组、位置及有界输入缓冲区，占 `O(N + M + B)`
空间、`O(I + N + M)` 时间。Python 仅保留 8 KB 分块中的记号及未完成的记号，
不保存整个输入。C++ 矩阵容量固定为 `W = 1000`：`(W+1)` 行，每行
`ceil((W+1)/64)` 个 64 位字，即使 `N` 很小也约占 125 KiB，另有 `O(W+B)`
的位置和缓冲区。Java 分配 `N·ceil(N/64)` 个 64 位字，另有 `O(N+B)` 的位置
和缓冲区。两种矩阵版本都检查所有课程对，时间为 `O(I + M + N²)`；重复规则共享一位。

### 实测改进

以下比较使用表格中选定提交的时间与内存对。
保存的审计按统一[排名标准](../../RATING_CRITERIA.md)接纳所有优化源文件：C++、Java 和
Rust 均低于 1024 KB，按普通排名只比较时间；Go 和 Python 按同一编译器的小样本
参考规则比较时间和内存。有意义的简单版本仍保留，包括未达到快速集合标准的基础
C++ 和 Python 提交。

- C++ 优化版: 时间降低 +86.24%; 内存降低 +76.23%; 基础版本: C++ 基础版.

- Go 优化版: 时间降低 +75.20%; 内存降低 +61.24%; 基础版本: Go 基础版.

- Java 优化版: 时间降低 +0.00%; 内存降低 +57.10%; 基础版本: Java 基础版.

- Python 优化版: 时间降低 +0.00%; 内存降低 +92.63%; 基础版本: Python 基础版.

- Rust 优化版: 时间降低 +0.00%; 内存降低 +84.16%; 基础版本: Rust 基础版.

## 各语言说明

- 所有语言都把位置存在数组里，并用它检查每条规则。

## 解答

### 简单版本

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1280_graphs.cpp](1280_graphs.cpp) | G++ 13.2 x64 | graphs | O(I + N + M) | AC | 0.109 s | 976 KB | 11284403 |
| [1280_graphs.go](1280_graphs.go) | Go 1.14 x64 | graphs | O(I + N + M) | AC | 0.125 s | 3416 KB | 11284414 |
| [1280_graphs.java](1280_graphs.java) | Java 1.8 | graphs | O(I + N + M) | AC | 0.140 s | 1324 KB | 11284421 |
| [1280_graphs.py](1280_graphs.py) | Python 3.12 x64 | graphs | O(I + N + M) | AC | 0.171 s | 24372 KB | 11284417 |
| [1280_graphs.rs](1280_graphs.rs) | Rust 1.75 x64 | graphs | O(I + N + M) | AC | 0.015 s | 3688 KB | 11284425 |

### 优化版本

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1280_graphs_optimized.cpp](1280_graphs_optimized.cpp) | G++ 13.2 x64 | graphs | O(I + N² + M) | AC | 0.015 s | 232 KB | 11304469 |
| [1280_graphs_optimized.go](1280_graphs_optimized.go) | Go 1.14 x64 | graphs | O(I + N + M) | AC | 0.031 s | 1324 KB | 11304470 |
| [1280_graphs_optimized.java](1280_graphs_optimized.java) | Java 1.8 | graphs | O(I + N² + M) | AC | 0.140 s | 568 KB | 11304471 |
| [1280_graphs_optimized.py](1280_graphs_optimized.py) | Python 3.12 x64 | graphs | O(I + N + M) | AC | 0.171 s | 1796 KB | 11304472 |
| [1280_graphs_optimized.rs](1280_graphs_optimized.rs) | Rust 1.75 x64 | graphs | O(I + N + M) | AC | 0.015 s | 584 KB | 11304473 |
