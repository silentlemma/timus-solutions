# 1494. 单袋台球

[Timus 1494](https://acm.timus.ru/problem.aspx?space=1&num=1494) · 难度 90 · simulation

原题作者 Alex Samsonov，出自 2006 年 10 月 14 日第十三届斯维尔德洛夫斯克州中学生团体程序设计锦标赛。

[English](README.md) · [Русский](README.ru.md) · **中文** · [Español](README.es.md)

## 任务

球 1、2、…、N（1 ≤ N ≤ 100000）应当按这个顺序打进唯一的球袋。检查员不时从袋中取
出最后进袋的球，最后把所有球都取了出来。给定检查员取球的顺序，若球不可能按正确顺
序打进，输出 "Cheater"，否则输出 "Not a proof"。

时间限制：1 秒。内存限制：64 MB。

## 输入

N，然后是检查员取出的 N 个球的顺序。

## 输出

"Cheater" 或 "Not a proof"。

## 检查

仓库仅删除输出末尾的空白，再比较完整文本。开头空白、内部空白的改变及多余记号都会影响结果；这是精确文本比较，不是记号比较。

## 样例

### 样例 1

输入:

```
2
2
1
```

输出:

```
Not a proof
```

### 样例 2

输入:

```
3
3
1
2
```

输出:

```
Cheater
```

## 解法

球袋就是一个栈：球按 1、2、…、N 放入，检查员总是取最上面的球。模拟这个过程：按顺
序打进球，每打进一个，只要袋顶的球正是检查员列表中的下一个，就把它取出。等待不会
有帮助，因为不在顶上的球在它上面的球全部取走前一直被压着。若整个列表都能这样取出，
这个顺序就是可能的。`O(N)`。

简单版使用 O(N) 辅助算法存储，保存取出顺序及最多 N 球的栈。特别地，简单 Python 保留全量输入的分割记号、普通整数列表 `taken` 和动态列表 `pocket`，并非压缩无符号数组实现。Rust 也保留完整输入字符串及解析值。全量读取还在 O(N) 项之外保留 I 字节。每个球最多入栈、出栈一次，故时间为 O(N)。

注意事项：

- 压在后进的球下面的球不能先出来：3、4、1、2 是不可能的（测试 02、05）；
- 全部到最后才取出时顺序是倒过来的，每个都立即取出时顺序不变；两者都可能（gen4、
  gen5）；
- 在真实的一局中交换两个球，通常就足以使其变得不可能（gen3）。

## 优化解法

`1494_bitmask_simulation.py`. 用有序非空 32 位包表示待取球栈，不给每球一个整数槽。新最大值只插入跳过范围；旧球须等于最后包的最高置位后才能删除。索引与掩码合存，不逐步复制 N 位整数，也不扫描空字。N<=100000 时包适合 44 位；总时间 O(N)，O(ceil(N/32)) 包加 4096 字节 token 输入。确定性 bitmask_simulation 不同于保留的显式栈。当前指标来自 PyPy，旧栈的 CPython Accepted 保持独立配对。

精确源码：PyPy 3.10 x64 Accepted #11327514: 0.14 s / 3764 KB。2026-11-20 保存的编译器组排名，时间然后内存：20/164; 1/164。严格收录采用达到 1024 KB 时要求时间和内存：前十或前 15%，同值共享名次，百分比向上取整。两份 Python 实现均满足当前统一标准且没有星号，不适用另设的语言第一名目标。保留的旧版本有自己的配对指标 #11326685 (Python 3.12 x64): 0.14 s / 4160 KB，不混合测量或运行时。教学源码保持不变。

- `1494_bitmask_simulation.py`: 0.14 s / 3764 KB; 保留教学版 `1494_simulation.py` (Python 3.12 x64): 0.14 s / 15568 KB.

`1494_simulation_optimized.py` 从逐行记号生成器处理每个观察球，按序压入尚未出现、直到该编号的球，再要求栈顶正是该球。球袋使用预分配的 N 项 Python 列表，首次矛盾即结束。与 `1494_simulation.py` 不同，它不保存观察顺序再重放；简单版本同样使用普通 Python 列表。旧优化提交 #11303753 的压缩数组属于另一个历史版本。时间 O(N)，空间为 O(N) 栈项加当前输入行及其记号。

精确源代码 CPython 3.12 Accepted #11326685：0.14 s / 4160 KB。2026-11-20 保存的当前编译器比较：时间排名 20/164，内存排名 1/164。两项必需指标均通过严格前十或前 15%（百分比界限向上取整）。两份 Python 实现均满足当前统一标准且没有星号，不适用另设的语言第一名目标。

此前记录的优化提交 #11303753（Python 3.12 x64）为 0.171 s / 832 KB。当前 CPython 3.12 记录时间更低、内存更高。这是不同评测运行的成对测量，比较包含解释器选择及运行波动。

- `1494_simulation_optimized.py`: 0.14 s / 4160 KB; 保留教学基础版 `1494_simulation.py` (Python 3.12 x64): 0.14 s / 15568 KB.

优化的 C++、Go、Java、Rust 栈文件边读取边模拟，不保留全部取出顺序。C++ 使用 `getchar`；Go 使用 4 KiB 读取器、int32 栈及字面输出；Java 用 4 KiB 字节解析代替 StreamTokenizer；Rust 用 4 KiB 读取器代替全量输入存储。当前配对行是 C++ 0.093 秒 / 1540 KB → 0.031 秒 / 512 KB；Go 0.062 秒 / 7684 KB → 0.046 秒 / 1312 KB；Java 0.109 秒 / 1300 KB → 0.125 秒 / 844 KB；Rust 0.031 秒 / 2704 KB → 0.015 秒 / 604 KB。Java 的记录时间增加、内存减少，另外三个显示时间下降。这是配对评测记录，不是隔离变量的因果基准。

## 语言说明

当前精确源码审计确认简单 Java、Rust 及其优化版均达标。简单 C++、Go、Python 保留作教学版，其位置由达标优化文件覆盖。准入及标记遵循统一[标准](../../RATING_CRITERIA.md)，包括内存低于 1024 KB 时只看时间。两份优化 Python 文件分别使用栈和分包表示，实际 CPython/PyPy 提交分别记录。

## 解答

### 简单版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交编号 |
|----|----|----|-----|------|----|----|------|
| [1494_simulation.cpp](1494_simulation.cpp) | G++ 13.2 x64 | simulation | O(N) | AC | 0.093 s | 1540 KB | 11287211 |
| [1494_simulation.go](1494_simulation.go) | Go 1.14 x64 | simulation | O(N) | AC | 0.062 s | 7684 KB | 11303301 |
| [1494_simulation.java](1494_simulation.java) | Java 1.8 | simulation | O(N) | AC | 0.109 s | 1300 KB | 11303468 |
| [1494_simulation.py](1494_simulation.py) | Python 3.12 x64 | simulation | O(N) | AC | 0.140 s | 15568 KB | 11287213 |
| [1494_simulation.rs](1494_simulation.rs) | Rust 1.75 x64 | simulation | O(N) | AC | 0.031 s | 2704 KB | 11287216 |

### 优化版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交编号 |
|----|----|----|-----|------|----|----|------|
| [1494_simulation_optimized.cpp](1494_simulation_optimized.cpp) | G++ 13.2 x64 | simulation | O(N) | AC | 0.031 s | 512 KB | 11303751 |
| [1494_simulation_optimized.go](1494_simulation_optimized.go) | Go 1.14 x64 | simulation | O(N) | AC | 0.046 s | 1312 KB | 11303612 |
| [1494_simulation_optimized.java](1494_simulation_optimized.java) | Java 1.8 | simulation | O(N) | AC | 0.125 s | 844 KB | 11303752 |
| [1494_simulation_optimized.py](1494_simulation_optimized.py) | Python 3.12 x64 | simulation | O(N) time and space | AC | 0.14 s | 4160 KB | 11326685 |
| [1494_bitmask_simulation.py](1494_bitmask_simulation.py) | PyPy 3.10 x64 | bitmask, simulation | O(N) time; O(ceil(N/32)) packets + fixed buffer | AC | 0.14 s | 3764 KB | 11327514 |
| [1494_simulation_optimized.rs](1494_simulation_optimized.rs) | Rust 1.75 x64 | simulation | O(N) | AC | 0.015 s | 604 KB | 11303754 |
