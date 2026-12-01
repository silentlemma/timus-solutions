# 1193. 口试要提前多久开始才能让所有人按时结束

[Timus 1193](https://acm.timus.ru/problem.aspx?space=1&num=1193) · 难度 181 · greedy

原题作者 Anatoly Uglov，出自 2002 年 3 月 2 日第五届中学生团体程序设计锦标赛。

[English](README.md) · [Русский](README.ru.md) · **中文** · [Español](README.es.md)

## 任务

`N ≤ 40` 名学生在口试开始时拿到题目。学生 `i` 准备 `T1` 分钟（各不相同），然后
回答 `T2` 分钟；同一时间只能有一人回答，按准备完成的先后顺序进行，准备好时若有人
正在回答就排队等候。每名学生必须在计划开始时间之后 `T3` 分钟内结束。求口试至少
要提前多少分钟开始，才能让所有人按时结束。

时间限制：0.5 秒。内存限制：64 MB。

## 输入

`N`（`1 ≤ N ≤ 40`），然后对每名学生给出 `T1 T2 T3`，满足 `0 ≤ T1 ≤ T3 ≤ 600`、
`1 ≤ T2 ≤ 240`。所有 `T1` 互不相同。

## 输出

分钟数；不需要提前时输出 0。

## 评测方式

仓库测试精确比较输出记号，记号之间的空白分隔不影响结果。

## 样例

### 样例 1

输入：

```
3
100 10 120
70 40 150
99 15 400
```

输出：

```
15
```

### 样例 2

输入：

```
2
100 10 110
80 15 100
```

输出：

```
0
```

## 解法

提前 `s` 分钟开始，会把一切都平移 `s`：排队顺序和每段等待都不变，只是相对于开始
时刻而言，截止时间都晚了 `s` 分钟。所以只需按 `T1` 的顺序模拟一次口试：每次回答
在学生准备好或上一位回答结束时开始，取两者中较晚者。答案就是最大的迟到量（结束
时间减去 `T3`），没人迟到则为 0。排序需要 `O(N log N)`。

比较排序基础版存 N 条记录，辅助空间 O(N)，包括可能的 O(N) 稳定排序工作区；Python/Rust 另保存 O(I) 输入字节。C++/Go/Java 排序基础版时间 O(N log N)。固定数组 C++ 预留 40 条记录及 O(log N) 排序栈。Java 插入排序时间 O(N²)，数组空间 O(N)，另有固定 4096 字节输入缓冲。优化 Rust 存 O(N) 记录，非稳定排序栈 O(log N)。直接寻址 Java 对 R = 601 个准备时间槽用 O(N + R) 时间、O(R) 空间及固定输出缓冲。I 为输入长度；每个时间界另加 O(I) 解析。

注意事项：

- 队列按准备完成的时间排序，而不是按输入顺序；
- 学生准备好时若没人在回答就立即开始，所以学生之间老师可能空闲；
- 提前量不能为负：如果所有人都早有余裕，答案是 0。

答案已在 300 场随机口试和所有测试上与另一份用二分查找提前量的独立解答比对。

## 优化解法

`1193_greedy_sorting.java`. 相同的就绪顺序考试模拟用直接寻址替代比较排序：T1 是 0..600 中互不相同的整数。T1 槽存 (T2<<10)|T3；T2≥1 使零可标空，T3≤600 容于十位。按时间扫描非空槽，更新 finish=max(finish,T1)+T2 及最大迟到。O(N+601) 时间、601 个整数槽及 256 字节输出缓冲。不同排序实现命名 greedy_sorting；保留易懂排序和旧优化版。

精确源码：Java 1.8 Accepted #11327835: 0.078 s / 356 KB。2026-11-20 保存的编译器组排名，时间然后内存：1/42; 1/42。严格收录采用低于 1024 KB 只看时间：前十或前 15%，同值共享名次，百分比向上取整。两项第一，无需星号。保留的旧版本有自己的配对指标 #11307308 (Java 1.8): 0.125 s / 376 KB，不混合测量或运行时。教学源码保持不变。

- `1193_greedy_sorting.java`: 0.078 s / 356 KB; 保留教学版 `1193_greedy.java` (Java 1.8): 0.14 s / 3776 KB.

优化的 C++ 解法把学生存在有 40 条记录的静态数组中（因为 `N ≤ 40`，这已足够），而
不是存在堆上分配的元组向量里；排序和模拟都不变：{1193_greedy_optimized.cpp}。

优化的 Java 解法按 4 KB 分块逐字节读数，而不是用 `Scanner`，并把学生存在三个
`int` 数组中，每读入一个就用插入法放到正确位置，而不是用 lambda 比较器对三元组数
组排序。学生最多 40 个，平方级的插入排序几乎不花时间：
{1193_greedy_optimized.java}。

### 实测改进

这些是表中精确 Accepted 成对数据的历史差异，不是独立的 30% 改进准入规则。保留基础源码；负降低比例表示开销增加。

- `1193_greedy_optimized.cpp`: 时间降低 +0.00%; 内存降低 +39.58%; 基础版本: `1193_greedy.cpp`.

- `1193_greedy_optimized.java`: 时间降低 +10.71%; 内存降低 +90.04%; 基础版本: `1193_greedy.java`.

`1193_greedy_optimized.rs`. 保留按互异准备时刻排序的安排及递推 busy=max(busy,ready)+talk。答案为最大的正 busy-deadline。对学生向量原地不稳定排序，无需稳定排序临时存储或完整解码输入。时间 O(N log N)，空间 O(N)。 Rust 版本通过 C 运行库读写，不保留解码后的输入 String，也不构造格式化的输出 String。保留简单版本及其 Accepted。

与 `1193_greedy.rs` 相比：时间 0.015 s → 0.046 s；内存 236 KB → 76 KB。

## 各语言说明

采用统一[排名标准](../../RATING_CRITERIA.md)及保存的源码绑定审计。两份 C++、两份 Rust、Go、Python 和直接寻址 Java 通过。基础 Java 与较早插入排序 Java 未过数值门槛，均保留；仅后者在优化表标记。低于 1024 KB 只计时间；1116 KB 的 Go 需两项，对精确版本两个对手通过。Rust 无精确版本对手，回退所有 Rust 版本，有一个对手；属于同语言普通排名，并非仅凭省内存准入。无独立第一名或 30% 改进要求。低于 0.015 s 的对手排除；自身更小时间仅比较时取下限，所有原始 Accepted 时间/内存对保留。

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
| [1193_greedy_optimized.java](1193_greedy_optimized.java) \* | Java 1.8 | greedy | O(N²) | AC | 0.125 s | 376 KB | 11307308 |
| [1193_greedy_sorting.java](1193_greedy_sorting.java) | Java 1.8 | greedy, sorting | O(N+601) time; 601 integer slots | AC | 0.078 s | 356 KB | 11327835 |
| [1193_greedy_optimized.rs](1193_greedy_optimized.rs) | Rust 1.75 x64 | greedy | O(N log N) | AC | 0.046 s | 76 KB | 11325093 |

\* 较早插入排序 Java 的 0.125 s 未过当前时间门槛；直接寻址 Java 的 0.078 s 通过，教学基础版不标星。
