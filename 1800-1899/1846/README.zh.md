# 1846. GCD 2010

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

各语言都保留易读的每次加入一叶版本。重复值每次只删一份，普通集合不够。当前小历史用直接多重集折叠检查，大文件用独立离线生存区间 oracle，不复用在线单点更新树。

## 优化解法

C++、Go、Rust 保存有符号 ±x 操作，对绝对值排序去重，每个不同值一叶及计数。计数正时叶为 x，否则零；额外相同副本只改计数。二分找 ID。GCD 结合且交换，因此 2D 迭代树无需把不同值数 D 补为二次幂。排序查找替代基础哈希叶栈。C++ 用可补充 4096 字节 fread 缓冲，Go 用 bufio，±x 适合 32 位。Rust 解析后释放输入 String，用 i32 操作/u32 树与计数、BufWriter 流式输出。

Java 也先读全操作，用 65536 字节手动解析代替 StreamTokenizer。但仍每次加入一叶，top/below 原始数组作链栈，替换装箱 HashMap/ArrayDeque。排序值副本保留重复；同一未改数组的 binarySearch 对同值总选一致索引。它不是其余紧凑版的重数计数算法。

两个现有 Python 都一次读全输入且用列表树。教学版 split 空白记号、每次加入一叶及值栈、保存全部数值答案后一次输出。紧凑版按操作行切分、字典分配值 ID、每值一叶及计数、按 1024 个字符串输出并刷新最后不足一批的部分；树与计数也用列表。这对文件不存在 array("I") 或流式基础版；旧 CPython 尝试不能描述当前差异。两份 Accepted 均为 PyPy 3.10。

所选对：C++ 0.203 s/8612 KB→0.078 s/2104 KB；Go 0.078 s/14000 KB→0.093 s/3420 KB；Java 0.234 s/20164 KB→0.125 s/10048 KB；Python 0.250 s/37060 KB→0.265 s/22284 KB；Rust 0.046 s/12328 KB→0.078 s/3148 KB。Go、Python、Rust 显示时间更差但内存少。这是历史测量对，不是独立按改进百分比收录的准则，保留简单源代码。

## 各语言说明

值与 GCD≤10⁹，计数≤q≤100000，树容量 O(q)，±x 不到有符号最小值。小可补充缓冲不限制输入总长度；基础 Go 扫描器只读短符号/数字 token，Java StreamTokenizer 在此范围内精确表示整数。Java、基础 Rust 收集 O(q) 输出，紧凑 Rust/Go/C++ 流式。两个 Python 保留 O(I) split 输入；紧凑 Rust 虽在处理前释放 String，解析峰值仍 O(q+I)。

紧凑 C++/Go/Rust 预处理 O(q log(q+1))，再二分及树更新，无哈希假设。紧凑 Java 记 S(q) 为 Arrays.sort(int[]) 成本，总计 O(S(q)+q log(q+1) log(X+1))。[Java 8 文档](https://docs.oracle.com/javase/8/docs/api/java/util/Arrays.html#sort-int:A-) 说明 Dual-Pivot Quicksort 在许多数据集为 O(q log q)，不是通用最坏保证。紧凑 Python 仍有字典，界为期望。每个端口结构空间 O(q)，另计完整输入峰值。

统一[排名准则](../../RATING_CRITERIA.md)。C++ 当前对手 174，紧凑时间/内存 6/175、2/175 通过；Java 当前 61，紧凑 1/62、4/62 通过，教学内存 31/62 未达快速目标但保留。

Go 精确对手二个，第二参考 9784752 的 0.390 s/15896 KB 给上限 0.4485 s、18280.40 KB。PyPy 六个，第三 11145845 的 0.312 s/39356 KB 给 0.35880 s、45259.40 KB。Rust 六个，第三 11163530 的 0.140 s/14764 KB 给 0.1610 s、16978.60 KB。各族两版均通过对应参考的两项；这些运行都超过 1024 KB，需比较内存。保留全部字节、表格指标和 Accepted ID。

## 解答

### 简单版本

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1846_segment_tree.cpp](1846_segment_tree.cpp) | G++ 13.2 x64 | segment_tree | Expected O(q log(q+1) log(X+1)); O(q) space | AC | 0.203 s | 8612 KB | 11304079 |
| [1846_segment_tree.go](1846_segment_tree.go) | Go 1.14 x64 | segment_tree | Expected O(q log(q+1) log(X+1)); O(q) space | AC | 0.078 s | 14000 KB | 11290662 |
| [1846_segment_tree.java](1846_segment_tree.java) | Java 1.8 | segment_tree | Expected O(q log(q+1) log(X+1)); O(q) space | AC | 0.234 s | 20164 KB | 11305869 |
| [1846_segment_tree.py](1846_segment_tree.py) | PyPy 3.10 x64 | segment_tree | Expected O(q log(q+1) log(X+1)); O(q+I) space | AC | 0.250 s | 37060 KB | 11290667 |
| [1846_segment_tree.rs](1846_segment_tree.rs) | Rust 1.75 x64 | segment_tree | Expected O(q log(q+1) log(X+1)); O(q+I) space | AC | 0.046 s | 12328 KB | 11290670 |

### 优化版本

| Solution | Language | Approach | Complexity | Verdict | Time | Memory | Submission |
|---|---|---|---|---|---|---|---|
| [1846_segment_tree_optimized.cpp](1846_segment_tree_optimized.cpp) | G++ 13.2 x64 | segment_tree | O(q log(q+1) log(X+1)); O(q) space | AC | 0.078 s | 2104 KB | 11305870 |
| [1846_segment_tree_optimized.go](1846_segment_tree_optimized.go) | Go 1.14 x64 | segment_tree | O(q log(q+1) log(X+1)); O(q) space | AC | 0.093 s | 3420 KB | 11305877 |
| [1846_segment_tree_optimized.java](1846_segment_tree_optimized.java) | Java 1.8 | segment_tree | O(S(q)+q log(q+1) log(X+1)); O(q) space | AC | 0.125 s | 10048 KB | 11307314 |
| [1846_segment_tree_optimized.py](1846_segment_tree_optimized.py) | PyPy 3.10 x64 | segment_tree | Expected O(q log(q+1) log(X+1)); O(q+I) space | AC | 0.265 s | 22284 KB | 11307371 |
| [1846_segment_tree_optimized.rs](1846_segment_tree_optimized.rs) | Rust 1.75 x64 | segment_tree | O(q log(q+1) log(X+1)); O(q+I) space | AC | 0.078 s | 3148 KB | 11305885 |
