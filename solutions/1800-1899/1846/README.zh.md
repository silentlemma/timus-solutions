# 1846. 维护动态多重集合的最大公约数

[Timus 1846](https://acm.timus.ru/problem.aspx?space=1&num=1846) · 难度 155 · segment_tree

原题作者 Alexey Samsonov，出自 2010 年 8 月彼得罗扎沃茨克夏季集训的 Ural SU Contest。

[English](README.md) · [Русский](README.ru.md) · **中文** · [Español](README.es.md)

## 任务

一个正整数多重集开始时为空。每次操作加入一个数，或删除集合中某个数的一个副本。每次操作后输出整个多重集的最大公约数；空多重集的最大公约数规定为 1。

时间限制：0.5 秒。内存限制：64 MB。

## 输入

q（1 ≤ q ≤ 10⁵），然后是 q 行 "+ x" 或 "- x"，其中 1 ≤ x ≤ 10⁹。只会删除存在的数。

## 输出

每次操作后的最大公约数，每行一个。

## 评测方式

仓库按顺序精确比较空白分隔记号，要求 q 个整数答案。多余、缺少或不同记号失败；6.0 与 6 不同。局部评测允许换行变化，要求格式仍为每操作一行一个答案。

## 样例

### 样例 1

输入：

```
8
+ 12
+ 18
+ 12
- 12
+ 25
- 25
- 12
- 18
```

输出：

```
12
6
6
6
1
6
18
1
```

## 解法

单独的 GCD 无法撤销删除。每次加入按操作编号占一片线段树叶，每个值维护占用叶栈。加入写 x，合法删除弹一个 x 的叶并写零。零表示缺席，因为 gcd(a,0)=a；删除可能增大整体 GCD，必须重算祖先。父节点是子节点 GCD，根正好表示当前多重集。值为正，根零仅表示空，输出 1。若重算父节点没变，更高节点也不会变，可提前停止。

设 X≤10⁹ 为最大值。每次更新 O(log(q+1)) 个祖先，每次 GCD O(log(X+1)) 个机器整数运算。假设哈希查询期望常数，期望总时间 O(q log(q+1) log(X+1))；恶意碰撞可增加 O(q²) 查询。这里用固定宽度机器字模型。提前停止改进部分输入，不取代最坏更新界。树、栈/映射和保存的输入/输出 O(q)，Python/Rust 全输入另有 I 字节的 O(I) 峰值。读取 O(I)，标准有界记号 I=O(q)。

自编例两份 12 与 18 共存。删一份仍为 6，加 25 变 1，删 25 恢复 6，删最后 12 升为 18，再删 18 为空输出 1。

各语言都保留易读的每次加入一叶版本。重复值每次只删一份，普通集合不够。独立 `tests/test_oracle.py` 用直接多重集合折叠与离线活动区间 oracle 核对已存答案和固定种子的短操作历史，并用离线 oracle 比较每个生成用例与易读 Python 程序。此为功能交叉检查，另行完整测试验证表格所列运行时。

第二种基础算法为每个不同数值保存一个叶节点及其重数。计数为正时叶值为 x，否则为零。重复副本不改变 gcd，故仅在重数于零与正数之间变化时更新树。根节点不变量不变，但不再需要插入叶索引的栈。这是有用的不同多重集合表示，不表示每种语言都更快。

Go 和 Rust 先读取全部带符号操作，对绝对值排序去重，再二分查找压缩 ID。D 个不同值使用 2D 项迭代树；gcd 的结合律与交换律允许不补至二次幂。排序查找不依赖哈希假设。Rust 解析后释放原输入 String，操作为 i32，计数与树为 u32。Python 用字典按首次出现分配 ID，预留 q 个计数与 2q 树项，按 1024 个答案分块输出，输入按行切分。三者均保留为有用的基础替代方案。排序 Go 的记录时间与按插入分配叶子的基础 Go 相同，但内存更少。Python 和 Rust 以更高的记录时间换取更低内存。这些配对测量只描述各次运行，不保证普遍加速。

## 优化解法

优化 C++ 使用上述按不同值及重数维护的方法、排序压缩和可重填的 4096 字节 fread 缓冲。记录时间与内存均低于易读插入叶版本。

Java 保留每次插入一个叶节点的方法，用 top/below 原始整数数组链栈替代装箱的 HashMap/ArrayDeque。先用 65536 字节解析器读全操作，对数值副本排序，并在不变数组上 binarySearch。同值每次得到一致索引，无需去重。输出仍全部保存在 StringBuilder。配对时间与内存均低于易读 Java。仅这两份 C++、Java 列为优化版。

## 各语言说明

数值与 gcd 均为正且不超过 10⁹；空树内部单位元为零。重数不超过 q≤100000，带符号 ±x 可放入 32 位且不触及最小负值。可重填读取器不限制总输入长。两份 Python 使用表格所列 PyPy，均保存 O(I) 输入，不存在流式基础版。压缩 Rust 解析后释放输入，但峰值仍含 O(I)。各版结构空间 O(q)，并计入实际保留的输入输出。

C++/Go/Rust 排序压缩 O(q log(q+1))；二分与树更新合计 O(q log(q+1) log(X+1)) 机器整数运算时间，无哈希假设。紧凑 Java 令 S(q) 为 Arrays.sort(int[]) 开销，总 O(S(q)+q log(q+1) log(X+1))；Java 8 双轴快排典型 O(q log q)，保守最坏上界 O(q²)。两份 Python 仍用字典，保留期望时间限定。

当前精确源码审计依统一[排名标准](../../RATING_CRITERIA.md)覆盖五族。易读 Go/Python/Rust 已达标，额外基础表示用于说明时间内存权衡。C++、Java 各有达标优化版，易读基础版保留。各配对内存均超过 1024 KB，因此比较两项指标。准确文件名、编译器及 Accepted 配对仅列于表格。

## 解答

### 简单版本

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1846_segment_tree.cpp](1846_segment_tree.cpp) | G++ 13.2 x64 | segment_tree | Expected O(q log(q+1) log(X+1)); O(q) space | AC | 0.203 s | 8612 KB | 11304079 |
| [1846_segment_tree.go](1846_segment_tree.go) | Go 1.14 x64 | segment_tree | Expected O(q log(q+1) log(X+1)); O(q) space | AC | 0.078 s | 14000 KB | 11290662 |
| [1846_sorting_segment_tree.go](1846_sorting_segment_tree.go) | Go 1.14 x64 | sorting, segment_tree | O(q log(q+1) log(X+1)); O(q) space | AC | 0.078 s | 3400 KB | 11341183 |
| [1846_segment_tree.java](1846_segment_tree.java) | Java 1.8 | segment_tree | Expected O(q log(q+1) log(X+1)); O(q) space | AC | 0.234 s | 20164 KB | 11305869 |
| [1846_segment_tree.py](1846_segment_tree.py) | PyPy 3.10 x64 | segment_tree | Expected O(q log(q+1) log(X+1)); O(q+I) space | AC | 0.250 s | 37060 KB | 11290667 |
| [1846_hashing_segment_tree.py](1846_hashing_segment_tree.py) | PyPy 3.10 x64 | hashing, segment_tree | Expected O(q log(q+1) log(X+1)); O(q+I) space | AC | 0.265 s | 22284 KB | 11307371 |
| [1846_segment_tree.rs](1846_segment_tree.rs) | Rust 1.75 x64 | segment_tree | Expected O(q log(q+1) log(X+1)); O(q+I) space | AC | 0.046 s | 12328 KB | 11290670 |
| [1846_sorting_segment_tree.rs](1846_sorting_segment_tree.rs) | Rust 1.75 x64 | sorting, segment_tree | O(q log(q+1) log(X+1)); O(q+I) space | AC | 0.078 s | 3148 KB | 11305885 |

### 优化版本

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1846_segment_tree_optimized.cpp](1846_segment_tree_optimized.cpp) | G++ 13.2 x64 | segment_tree | O(q log(q+1) log(X+1)); O(q) space | AC | 0.078 s | 2104 KB | 11305870 |
| [1846_segment_tree_optimized.java](1846_segment_tree_optimized.java) | Java 1.8 | segment_tree | O(S(q)+q log(q+1) log(X+1)); O(q) space | AC | 0.171 s | 10052 KB | 11341214 |
