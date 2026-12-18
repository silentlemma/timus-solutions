# 1617. 按直径配齐车轮

[Timus 1617](https://acm.timus.ru/problem.aspx?space=1&num=1617) · 难度 65 · implementation

原题作者 Vladimir Yakovlev，出自 2008 年 3 月 29 日第十二届乌拉尔竞技编程锦标赛。

[English](README.md) · [Русский](README.ru.md) · **中文** · [Español](README.es.md)

## 任务

车库里有 n 个轮对（1 ≤ n ≤ 150），每个的直径是 600 到 700 毫米之间的整数。
一节电车车厢需要四个直径相同的轮对。最多能装备多少节车厢？

时间限制：0.5 秒。内存限制：64 MB。

## 输入

第一行是 n，随后 n 行各给出一个直径。

## 输出

车厢数。

## 评测方式

仓库测试精确比较输出记号，记号之间的空白分隔不影响结果。

## 样例

### 样例 1

输入：

```
12
600
700
600
650
700
600
650
700
600
700
650
650
```

输出：

```
3
```

## 解法

统计每种直径的轮对数。有 c 对的直径能装备 ⌊c / 4⌋ 节车厢，不同直径互不影响，
所以答案是对所有直径求和。`O(n)`。

易错点：

- 不同直径剩下的轮对不能拼在一起（测试 04）；
- 同一尺寸的八对能装备两节车厢，而不是一节（测试 03）。

## 优化解法

`Python 优化版`统计600..700的101个频次并求floor(frequency/4)之和。读取n后所有剩余二进制词元；有效输入恰有n个直径。词元列表保留输入，空间O(I+101)，I为文本长度，并非常数空间流式读取；算术O(n+101)。os.write先把短答案直接写入fd1，再os._exit(0)。这绕过Python缓冲stdout，因此没有Python输出缓冲需要刷新；随后独立评测进程跳过解释器清理。不改变分组算法，也不保证可移植速度收益。教学Counter版保留。

`Java 优化版`以每直径一个byte存模四余数，到四就计车并清零。输入间余数0..3，有符号byte安全，无需最终遍历求和。输出前已读完所有n个数，故可安全复用256字节输入数组而不覆盖仍需数据。通用整数写出器预留12字节，只反转新写数字，long绝对值也处理最小有符号int。实际答案仅0..37。分组占101字节，加固定I/O存储；算术O(n)，文本处理O(I)。

## 各语言说明

教学C++/Go/Java使用701个整数计数器，以直径0..700直接索引而非101个偏移槽。固定域数值空间O(701)，初始化/最终求和在n输入外另需O(701)。教学Python使用U≤min(n,101)键的Counter，保留所有输入词元及n词元临时切片，空间O(I+U)。教学Rust保留全文String和701个usize计数器，O(I+701)。Scanner、缓冲与运行时对象开销独立于分组状态。优化Python虽仅101频次仍保留split输入，O(I+101)；优化Java有101个byte余数及共享256字节I/O数组。最大答案floor(150/4)=37。

当前精确源码审计按统一[排名政策](../../RATING_CRITERIA.md)确认五个语言家族的覆盖。C++、Go、Rust 教学版已合格，独立优化 Java、Python 也有自己的精确源码 Accepted 并通过。保留有意义的教学版本。内存严格低于 1024 KB 时只比时间；同编译器有 1–10 个对手时使用规定参考：时间容差取 15% 与一个显示刻度中的较大值；若本次内存至少为 1024 KB，则内存允许高出 15%。排除低于 0.015 s 的对手，仅将自身更快时间提高到该值。数值准入不另设第一名或百分比提升要求。但按实现政策，单独优化行仍须在成对记录中用时更少，或归一化时间相同且内存严格更低。

表中的成对提交显示优化 Python 的记录时间更短，但内存更高。一次有利测量并不能证明普遍加速。

## 解答

### 简单版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交编号 |
|----|----|----|-----|------|----|----|------|
| [1617_implementation.cpp](1617_implementation.cpp) | G++ 13.2 x64 | implementation | O(n) | AC | 0.015 s | 128 KB | 11288341 |
| [1617_implementation.go](1617_implementation.go) | Go 1.14 x64 | implementation | O(n) | AC | 0.015 s | 1092 KB | 11288342 |
| [1617_implementation.java](1617_implementation.java) | Java 1.8 | implementation | O(n) | AC | 0.140 s | 1680 KB | 11288344 |
| [1617_implementation.py](1617_implementation.py) | Python 3.12 x64 | implementation | O(n) | AC | 0.093 s | 368 KB | 11288343 |
| [1617_implementation.rs](1617_implementation.rs) | Rust 1.75 x64 | implementation | O(n) | AC | 0.015 s | 240 KB | 11303771 |

### 优化版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交编号 |
|----|----|----|-----|------|----|----|------|
| [1617_implementation_optimized.java](1617_implementation_optimized.java) | Java 1.8 | implementation | O(N) time; 101 byte remainders | AC | 0.078 s | 336 KB | 11333996 |
| [1617_implementation_optimized.py](1617_implementation_optimized.py) | Python 3.12 x64 | implementation | O(N+101) time; O(I+101) storage | AC | 0.062 s | 724 KB | 11333475 |
