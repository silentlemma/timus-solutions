# 1494. 用栈核验取出顺序

[Timus 1494](https://acm.timus.ru/problem.aspx?space=1&num=1494) · 难度 90 · simulation

原题作者 Alex Samsonov，出自 2006 年 10 月 14 日第十三届斯维尔德洛夫斯克州中学生团体程序设计锦标赛。

[English](README.md) · [Русский](README.ru.md) · **中文** · [Español](README.es.md)

## 任务

球 1、2、…、N（1 ≤ N ≤ 100000）应当按这个顺序打进唯一的球袋。检查员不时从袋中取
出最后进袋的球，最后把所有球都取了出来。给定检查员取球的顺序，若球不可能按正确顺
序打进，输出 "Cheater"，否则输出 "Not a proof"。

时间限制：1 秒。内存限制：64 MB。

## 输入

第一行给出 N。接下来 N 行每行一个球的编号，按检查员取球的顺序排列。

## 输出

"Cheater" 或 "Not a proof"。

## 检查

仓库仅删除输出末尾的空白，再比较完整文本。开头空白、内部空白的改变及多余记号都会影响结果；这是精确文本比较，不是记号比较。

## 样例

### 样例 1

输入:

```
4
2
1
4
3
```

输出:

```
Not a proof
```

### 样例 2

输入:

```
4
3
1
4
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

易读的顺序重放与栈基础版使用 O(N) 辅助算法存储，保存取出顺序及最多 N 球的栈。特别地，简单 Python 保留全量输入的分割记号、普通整数列表 `taken` 和动态列表 `pocket`，并非压缩无符号数组实现。Rust 也保留完整输入字符串及解析值。全量读取还在 O(N) 项之外保留 I 字节。每个球最多入栈、出栈一次，故时间为 O(N)。

注意事项：

- 压在后进的球下面的球不能先出来：3、4、1、2 是不可能的（测试 02、05）；
- 全部到最后才取出时顺序是倒过来的，每个都立即取出时顺序不变；两者都可能（gen4、
  gen5）；
- 在真实的一局中交换两个球，通常就足以使其变得不可能（gen3）。

## 优化解法

保留的流式栈替代实现不保存完整观察顺序：C++使用getchar，Go使用固定读取缓冲和int32栈，Rust使用固定字节块。每球最多入栈和出栈一次，时间及栈空间为O(N)。显式栈Python替代版同样立即处理观察值，保留当前输入行/词元和预分配栈。易读基础版仍保存并重放观察序列。

独立的 Python 分包版本保存有序的非空32位字。新最大值加入跳过的连续球；旧球必须是末字的最高置位，删位后丢弃空字。每个元素合并字下标和掩码，在 N≤100000 时最多44位，不会逐次复制 N 位整数，也不扫描空字。总时间 O(N)，O(ceil(N/32)) 个包，加固定4096字节读取缓冲区。状态由输入运行时计算，没有预生成答案表。

显式栈 CPython 和分包 PyPy 是不同实现，各有对应提交。分包算法作为独立基础替代版保留；符合标准的显式栈 CPython 版本提供 Python 优化覆盖。不同解释器的测量不能隔离算法加速。

## 语言说明

易读基础实现已为 Java 提供满足标准且源代码已验证的语言族覆盖，因此这些语言族不需要额外快速文件。表格保留每个剩余实现自己的Accepted及成对测量。

## 解答

### 简单版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交编号 |
|---|---|---|---|---|---|---|---|
| [1494_simulation.cpp](1494_simulation.cpp) | G++ 13.2 x64 | simulation | O(N) | AC | 0.093 s | 1540 KB | 11287211 |
| [1494_simulation.go](1494_simulation.go) | Go 1.14 x64 | simulation | O(N) | AC | 0.062 s | 7684 KB | 11303301 |
| [1494_simulation.java](1494_simulation.java) | Java 1.8 | simulation | O(N) | AC | 0.109 s | 1300 KB | 11303468 |
| [1494_simulation.py](1494_simulation.py) | Python 3.12 x64 | simulation | O(N) | AC | 0.140 s | 15568 KB | 11287213 |
| [1494_simulation.rs](1494_simulation.rs) | Rust 1.75 x64 | simulation | O(N) | AC | 0.031 s | 2704 KB | 11287216 |
| [1494_bitmask_simulation.py](1494_bitmask_simulation.py) | PyPy 3.10 x64 | bitmask, simulation | O(N) time; O(ceil(N/32)) packets + fixed buffer | AC | 0.171 s | 3748 KB | 11336064 |

### 优化版本

| 代码 | 语言 | 方法 | 复杂度 | 评测结果 | 时间 | 内存 | 提交编号 |
|---|---|---|---|---|---|---|---|
| [1494_simulation_optimized.cpp](1494_simulation_optimized.cpp) | G++ 13.2 x64 | simulation | O(N) | AC | 0.031 s | 512 KB | 11303751 |
| [1494_simulation_optimized.go](1494_simulation_optimized.go) | Go 1.14 x64 | simulation | O(N) | AC | 0.031 s | 1304 KB | 11336006 |
| [1494_simulation_optimized.py](1494_simulation_optimized.py) | Python 3.12 x64 | simulation | O(N) time and space | AC | 0.14 s | 4160 KB | 11326685 |
| [1494_simulation_optimized.rs](1494_simulation_optimized.rs) | Rust 1.75 x64 | simulation | O(N) | AC | 0.015 s | 604 KB | 11303754 |
