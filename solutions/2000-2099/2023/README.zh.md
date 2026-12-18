# 2023. 三个位置之间的步数

[Timus 2023](https://acm.timus.ru/problem.aspx?space=1&num=2023) · 难度 40 · implementation

原题作者 Alex Samsonov，出自 NEERC 2014 东部分区赛。

[English](README.md) · [Русский](README.ru.md) · **中文** · [Español](README.es.md)

## 任务

三个目的地在直线上依次位于相邻的 0、1、2 号位置。每个收件标签属于唯一的位置，完整对应表如下：

| 位置 | 收件标签 |
| --- | --- |
| 0 | Alice, Ariel, Aurora, Phil, Peter, Olaf, Phoebus, Ralph, Robin |
| 1 | Bambi, Belle, Bolt, Mulan, Mowgli, Mickey, Silver, Simba, Stitch |
| 2 | Dumbo, Genie, Jiminy, Kuzko, Kida, Kenai, Tarzan, Tiana, Winnie |

从位置 0 开始，按照给定顺序处理 `n` 个标签。走到相邻位置需要一步，在正确位置处理标签不需要步数。
求总步数。最后一个标签处理完就结束，不要求返回位置 0。标签可以重复。
限制为 `1 ≤ n ≤ 1000`、1 秒、64 MB。

## 输入

第一行是 `n`，随后 `n` 行各含表中的一个标签，拼写及大小写与表完全相同。行的顺序就是处理顺序。
标签只含字母，长度不超过七。

## 输出

输出一个整数，表示总步数，范围为 0 到 `2n`，包含端点。

## 评测方式

按记号逐个比较输出。

## 样例

```
6
Dumbo
Bambi
Alice
Winnie
Tiana
Mulan
```

```
7
```

## 解法

对每个标签在表中查出它的位置并走过去：从位置 p 走到位置 q 需要 |p − q| 步。从位置
0 开始，把这些距离相加。`O(n)`。

扫描时间 O(n)，距离累加器本身只需 O(1) 状态。固定 27 个标签的字典及长度至多七的名字均为常量大小。两个 C++、Go、两个 Java 和 采用普通入口的 Rust 流式基础版逐步处理输入，含有界输入缓冲的辅助空间为 O(1)。两个 Python 保留整个输入及切分词元；Rust 基础版 保留输入 String，采用 C 入口的 Rust 优化版保留字节 Vec。这四个实现的辅助空间为 O(n)，因为标签长度有界。逐字节扫描已保留输入并不会使其存储变成常量。

在样例中，位置依次为 0 → 2 → 1 → 0 → 2 → 2 → 1，步数为 2 + 1 + 1 + 2 + 0 + 1 = 7。

注意事项：

- 处理第一个标签之前站在位置 0；
- 处理完最后一个标签后不需要返回。

## 优化解法

优化 C++、Java 逐字节读取输入，不保存名字。每个标签只有首字母大写。A、P、O、R 表示位置 0，B、M、S 表示位置 1，其他首字母表示位置 2。n 的数字中没有大写字母，所以每个大写字母都是下一个标签的开头。

采用普通入口的 Rust 替代版在字节流中识别大写首字母，不保存名称和查找映射。两个 Rust 算法时间均为 O(n)。独立的 C 入口版本保留全部字节输入，其 O(n) 输入缓冲与流式版本不同。

以下版本使用统一的[排名标准](../../RATING_CRITERIA.md)，并具有精确源码的 Accepted 证据。此前的性能讨论记录历史提交及快照，不构成另一套现行准入规则。有意义的简单版本及此前不同的实现均保留。

Rust 替代版. C 入口直接调用求解函数，返回前刷新 Rust 输出；保留普通入口的原实现。

## 各语言说明

没有特别需要注意的地方。

Python 优化版使用相同的三组首字母，根据每个名字的首字节确定柜子。

表格角色遵循[实现规则](../../IMPLEMENTATION_POLICY.md)。基础表保留易读实现与有用的不同算法；达标基础版已覆盖对应语言。单独优化行先按记录时间、同时间再按更小内存选择。历史调优文件名不改变当前表格角色。

应用统一时间下限后的当前成对比较：C++: 比较时间相同且记录内存更低; Java: 记录时间和内存均更低; Python: 记录时间更短且内存相同; Rust（对比两个基础版本）: 记录时间和内存均更低。这些是整个进程的测量，与上述渐近空间界不同，不能证明因果关系或普遍可重复的加速。

## 解答

### 简单版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交编号 |
|---|---|---|---|---|---|---|---|
| [2023_implementation.cpp](2023_implementation.cpp) | G++ 13.2 x64 | implementation | O(n) | AC | 0.015 s | 400 KB | 11303356 |
| [2023_implementation.go](2023_implementation.go) | Go 1.14 x64 | implementation | O(n) | AC | 0.015 s | 1156 KB | 11303357 |
| [2023_implementation.java](2023_implementation.java) | Java 1.8 | implementation | O(n) | AC | 0.140 s | 1964 KB | 11303358 |
| [2023_implementation.py](2023_implementation.py) | Python 3.12 x64 | implementation | O(n) | AC | 0.078 s | 400 KB | 11303359 |
| [2023_implementation.rs](2023_implementation.rs) | Rust 1.75 x64 | implementation | O(n) | AC | 0.046 s | 424 KB | 11303360 |
| [2023_implementation_parsing.rs](2023_implementation_parsing.rs) | Rust 1.75 x64 | implementation | O(n) | AC | 0.031 s | 232 KB | 11303793 |

### 优化版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交编号 |
|---|---|---|---|---|---|---|---|
| [2023_implementation_optimized.cpp](2023_implementation_optimized.cpp) | G++ 13.2 x64 | implementation | O(n) | AC | 0.015 s | 100 KB | 11303660 |
| [2023_implementation_optimized.java](2023_implementation_optimized.java) | Java 1.8 | implementation | O(n) | AC | 0.078 s | 344 KB | 11303663 |
| [2023_implementation_optimized.py](2023_implementation_optimized.py) | Python 3.12 x64 | implementation | O(n) | AC | 0.062 s | 400 KB | 11335449 |
| [2023_implementation_parsing_optimized.rs](2023_implementation_parsing_optimized.rs) | Rust 1.75 x64 | implementation, parsing | O(n) | AC | 0.015 s | 176 KB | 11328981 |
