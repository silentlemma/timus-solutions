# 1931. 谁参加的比较次数最多

[Timus 1931](https://acm.timus.ru/problem.aspx?space=1&num=1931) · 难度 169 · simulation

Original problem from Open Ural FU Championship 2012 | by Olga Soboleva.

[English](README.md) · [Русский](README.ru.md) · **中文** · [Español](README.es.md)

## 任务

按固定顺序排列的人各有互不相同的正整数分数。最初 1 号为当前候选人。
依次将后面的人与当前候选比较，只有新人分数更小时才替换候选。
一次比较同时计入双方，即使这次比较更换了候选。输出参加比较次数
最多的成员编号；并列最大时任意一个均可。限制：1 秒，64 MB。

## 输入

首先 n，1≤n≤100000；随后 n 个互不相同整数 a1..an，
1≤ai≤1000000000。编号 1..n 为原输入次序。

## 输出

一个比较次数最大的成员编号。n=1 时输出 1，唯一成员比较次数为零。

## 评测方式

允许任意合法答案。checker.py 要求恰好一个 1..n 内整数，逐次模拟
比较并给每人维护单独计数，检查被选计数是否全局最大。保存的编号
只是其中之一，其他并列赢家同样接受。

## 样例

```
7
9 12 8 11 10 7 13
```

```
3
```

## 解法

维护当前候选的分数、编号和比较次数，以及已见最大次数及编号。
初始当前次数为零。每来一个新人，先增加旧候选的次数，若超过
最好记录则更新答案。之后才比较分数；若新人更小，替换候选并将
当前次数置为 1，因为新人已经参加了选中它的那次比较。否则，
未成为候选的新人成员终生只参加这一次比较。

当前候选始终是已处理前缀中的最小分数者，计数包含其全部参与，
包括适用的入选与落选比较。未入选新人不会超过已记录最大值：
它唯一的比较对应旧候选已增加到至少 1 的计数。新候选的初始
一次比较同理。此人后来的每次增加都发生在候选阶段，会被显式
检查。被替换者不再回来，次数固定。因此归纳可证记录答案达到
全局最大。初始答案 1 也覆盖没有任何比较的情形。

时间 O(n)，工作计数器空间 O(1)。这些程序以数组、向量或记号
缓冲输入，因此总空间 O(n)。

分数最小者不一定比较最多。旧候选落选的比较必须在替换之前计入。
新候选次数从 1 开始，不是 0。输出编号，不是次数。并列最大时
不同编号仍然正确，例如 [3,2,1,4] 的答案既可为 2，也可为 3。

## 优化解法

流式C++/Go/Python读取每个分数时使用相同候选不变量，不保存所有分数或完整输入词元。C++和Go用4KB补充缓冲；Python分块切词，仅携带未完成词元。I为输入大小，完整时间O(I+n)，含缓冲的有界工作空间O(1)。跨缓冲边界的数字不会丢失。

C++保持基础记录时间并减少内存；Go与Python的配对两项测量均更低。较慢流式Rust适配版不提供另一算法，已连同完整注释及准确提交私有保存，易读Rust已达标。五个易读版本均保留。达标基础Java不需要优化副本。

## 各语言说明

五个语言族均有源码匹配且满足共享[排名标准](../../RATING_CRITERIA.md)的覆盖，仅严格低于1024KB才忽略内存。每行时间与内存来自同一真实Accepted。无预生成序列。

分数适合有符号32位，每人参与不超过n−1≤99999次，只需比较分数。易读C++/Go/Java保存O(n)个值，Python/Rust保留O(I+n)输入存储，模拟本身仅用O(1)计数器。完整输入处理时间O(I+n)。Java StreamTokenizer精确表示所有合法整数。检查器采用每人独立计数，与提交代码的常量状态不变量独立。

自编样例中1号比较两次，3号四次（含最初胜出与最终失败），6号两次，唯一胜者为3。`tests/test_counts.py`用逐人计数检查最多七个排名的全部排列、所有小型保存答案，以及并列和错误输出的检查器判定。完整测试含最大人数及较大互异分数。

## 解答

### 简单版本

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1931_simulation.cpp](1931_simulation.cpp) | G++ 13.2 x64 | simulation | O(n) | AC | 0.015 s | 812 KB | 11291700 |
| [1931_simulation.go](1931_simulation.go) | Go 1.14 x64 | simulation | O(n) | AC | 0.093 s | 3468 KB | 11291704 |
| [1931_simulation.java](1931_simulation.java) | Java 1.8 | simulation | O(n) | AC | 0.093 s | 840 KB | 11307245 |
| [1931_simulation.py](1931_simulation.py) | Python 3.12 x64 | simulation | O(n) | AC | 0.125 s | 8392 KB | 11291708 |
| [1931_simulation.rs](1931_simulation.rs) | Rust 1.75 x64 | simulation | O(n) | AC | 0.015 s | 2136 KB | 11291717 |

### 优化版本

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1931_simulation_optimized.cpp](1931_simulation_optimized.cpp) | G++ 13.2 x64 | simulation | O(n) | AC | 0.015 s | 88 KB | 11341173 |
| [1931_simulation_optimized.go](1931_simulation_optimized.go) | Go 1.14 x64 | simulation | O(n) | AC | 0.015 s | 1000 KB | 11341175 |
| [1931_simulation_optimized.py](1931_simulation_optimized.py) | Python 3.12 x64 | simulation | O(n) | AC | 0.109 s | 452 KB | 11307249 |
