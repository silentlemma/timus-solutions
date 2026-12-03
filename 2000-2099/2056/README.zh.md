# 2056. 判断奖学金类别

[Timus 2056](https://acm.timus.ru/problem.aspx?space=1&num=2056) · difficulty 41 · implementation

民间题目，出自 2015 年乌拉尔体育编程锦标赛。

[English](README.md) · [Русский](README.ru.md) · **中文** · [Español](README.es.md)

**当前注释修订的 Accepted。** `2056_implementation_optimized.py` — #11335458, 0.078 s / 748 KB. 可执行算法未改变。每组时间与内存来自对应精确源码的同一次提交；下方此前的比较仅作历史记录。

**当前源码验证。** 下方当前解法表已将修改后的文件与源码验证通过的Accepted提交关联。此前关于待提交或历史表项的审查记录描述重新提交前的阶段；其中等待Accepted的说明已由本次验证取代。每行的时间和内存均来自该行列出的同一次提交。独立简单版本为便于理解而保留，不作为优化目标。

## 任务

学生参加了 n 门考试，每个成绩均为整数，取值为 3 至 5（含两端）。确定奖学金：有任何 3 分则为 `None`；否则全是 5 分为 `Named`；否则平均分不低于 4.5 为 `High`；其余情况为 `Common`。时间限制 1 秒，内存限制 64 MB。

## 输入

考试数 n（1 ≤ n ≤ 10），接下来 n 行各一个成绩。

## 输出

一个单词，区分大小写。

## 评测方式

按记号逐个比较输出。

## 样例

```
6
5
4
4
5
5
4
```

```
High
```

```
5
5
5
3
5
5
```

```
None
```

第一个自编样例有六个成绩，总和 27，平均恰为 4.5，故为 High；含四分，所以不是 Named。第二个有四个五分和一个三分，平均 4.6，但三分规则优先，结果为 None。

## 解法

读入成绩，同时记录总和 S 和最小值。然后按顺序应用规则：只要有 3 就是 `None`；全是
5 就是 `Named`；平均分至少 4.5 就是 `High`，用整数检查 2S ≥ 9n；其余情况为
`Common`。`O(n)`。

分类扫描时间 O(n)，聚合状态 O(1)。令 I 为输入文本大小，T 为最长词元或输入行长度。两个 Python 保留全部输入和切分词元，简单 Rust 保留输入 String，辅助存储为 O(I)。简单 C++、Go、Java 逐项处理成绩；除输入缓冲及至多 O(T) 的临时词元／行外，保留状态为常量。通常有界长度整数写法下 T 为常量，这些版本辅助空间 O(1)。自定义 Go 解析器只保留固定 256 字节补充缓冲及数值累加器，跨缓冲读取仍为 O(1) 空间。读取实际文本耗时 O(I)；O(n) 分类时间假设成绩词元长度有界。

注意事项：

- 有 3 时平均分再高也没用；
- 全是 5 是 `Named`，不是 `High`；
- 4.5 的门槛包含等号：一个 4 和一个 5 得到 `High`。

## 优化解法

`2056_implementation_optimized.py` 将成绩解析为整数，仅记录是否有 3 和 4 的数量 f。排除 3 后总分为 5n−f，因此平均分 ≥ 4.5 当且仅当 2f ≤ n；f=0 对应 Named。四个输出字符串保持不变。分类耗时 O(n)，数值状态 O(1)，但整体读取和分词保留 O(I) 字节输入。保留求和与最小值的教学版。当前 CPython 3.12 Accepted #11335458 为 0.078 秒 / 748 KB；基础版 #11293667 为 0.078 秒 / 472 KB，即观测时间相同、内存更高。此前 PyPy 的省内存结果属于历史运行和特定环境，不证明可移植或渐近加速。调用跳过 Python 正常清理的 os._exit(0) 前刷新 stdout。

**仅修改注释并重新提交之前的历史测量。** 与 `2056_implementation.py` 相比：时间 0.078 s → 0.125 s；内存 472 KB → 228 KB。

优化的 C++ 解法用 `scanf` 读入、用 `puts` 输出，而不是使用 `iostream` 和
`std::string`：116 KB，而不是 420 KB，时间不变。

`2056_parsing_optimized.go`. 使用有界字节缓冲解析十进制成绩，直接读取标准输入并完整写出答案。遇到成绩 3 即可确定 None，无须读取其余成绩。否则保留最小值、总和以及对 4.5 阈值的整数比较。最坏时间 O(n)，额外空间 O(1)，简单版本保持不变。

**Historical Go measurement.** Accepted #11329388 (Go 1.14 x64): **0.015 s / 260 KB**.

当前 Go 源码（包括写入循环注释）已由 Accepted #11333017 验证：0.015 秒 / 268 KB。较早的 #11329388（0.015 秒 / 260 KB）是独立历史测量；当前字节不再等待源码验证。

## 各语言说明

2026 年 11 月 18 日讨论采用保存快照，无提交编号或日期截断；具名成对 Accepted 观察保留历史含义。当前统一规则在计数、选择组之前排除快于 0.015 秒的对手，仅对自身更快时间取下限。相同合格结果并列。这是缓存比较，并非重新下载榜单。

当前 CPython #11335458 在保存的可比组中时间排名 18/297，按时间通过；748 KB 低于阈值，无需比较内存。此前 PyPy 的时间排名为 272/297、内存排名为 1/297，仅对应那次历史运行，并非当前 CPython 表格行。

当前准入和星号遵循统一的[排名标准](../../RATING_CRITERIA.md)：前十或前 15%，同编译器的小样本改用规定的参考提交比较。我们的内存低于 1024 KB 时仅比较时间。此前测量描述各自的历史提交。

## 解答

### 简单版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交编号 |
|----|----|----|-----|------|----|----|------|
| [2056_implementation.cpp](2056_implementation.cpp) | G++ 13.2 x64 | implementation | O(n) | AC | 0.015 s | 420 KB | 11293663 |
| [2056_implementation.go](2056_implementation.go) | Go 1.14 x64 | implementation | O(n) | AC | 0.046 s | 1096 KB | 11293666 |
| [2056_implementation.java](2056_implementation.java) | Java 1.8 | implementation | O(n) | AC | 0.093 s | 420 KB | 11303532 |
| [2056_implementation.py](2056_implementation.py) | Python 3.12 x64 | implementation | O(n) | AC | 0.078 s | 472 KB | 11293667 |
| [2056_implementation.rs](2056_implementation.rs) | Rust 1.75 x64 | implementation | O(n) | AC | 0.015 s | 224 KB | 11293678 |

### 优化版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交编号 |
|----|----|----|-----|------|----|----|------|
| [2056_implementation_optimized.cpp](2056_implementation_optimized.cpp) | G++ 13.2 x64 | implementation | O(n) | AC | 0.015 s | 116 KB | 11303966 |
| [2056_implementation_optimized.py](2056_implementation_optimized.py) | Python 3.12 x64 | implementation | O(n) time; O(I) space | AC | 0.078 s | 748 KB | 11335458 |
| [2056_parsing_optimized.go](2056_parsing_optimized.go) | Go 1.14 x64 | parsing | O(n) time; O(1) auxiliary space | AC | 0.015 s | 268 KB | 11333017 |